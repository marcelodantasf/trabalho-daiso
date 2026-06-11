from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.app.backend.service import (  # noqa: E402
    build_forecast_analysis,
    compare_methods,
)
from src.app.backend.validation import ValidationError, parse_demands  # noqa: E402


METHOD_OPTIONS = {
    "Média móvel simples": "media_movel_simples",
    "Média móvel ponderada": "media_movel_ponderada",
    "Suavização exponencial simples": "suavizacao_exponencial",
    "Regressão linear simples": "regressao_linear",
    "Ingênuo": "ingenuo",
}

DEFAULT_DEMANDS = "120, 125, 130, 128, 135, 140, 145, 150, 148, 155, 160, 165"
UPLOAD_TYPES = ["csv", "xlsx"]


def configure_page() -> None:
    st.set_page_config(
        page_title="Previsor de Demanda Semanal",
        page_icon="📈",
        layout="wide",
    )
    st.markdown(
        """
        <style>
        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }
        div[data-testid="stMetricValue"] {
            font-size: 1.7rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def extract_demands_from_dataframe(dataframe: pd.DataFrame) -> str:
    """Return demand values from a spreadsheet-like dataframe."""

    normalized_columns = {
        str(column).strip().lower(): column for column in dataframe.columns
    }
    demand_column = normalized_columns.get("demanda")
    if demand_column is None:
        numeric_columns = dataframe.select_dtypes(include="number").columns
        if len(numeric_columns) == 0:
            raise ValueError("O arquivo precisa ter uma coluna numérica de demanda.")
        demand_column = numeric_columns[-1]

    values = dataframe[demand_column].dropna().tolist()
    return ", ".join(str(value) for value in values)


def demands_from_upload(uploaded_file) -> str | None:
    if uploaded_file is None:
        return None

    filename = uploaded_file.name.lower()
    try:
        if filename.endswith(".xlsx"):
            dataframe = pd.read_excel(uploaded_file)
        else:
            dataframe = pd.read_csv(uploaded_file)
        return extract_demands_from_dataframe(dataframe)
    except ImportError:
        st.error("Para importar XLSX, instale a dependência openpyxl.")
    except Exception as exc:
        st.error(f"Não foi possível ler o arquivo: {exc}")
    return None


def build_chart(historical_df: pd.DataFrame, forecast_df: pd.DataFrame) -> go.Figure:
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=historical_df["semana"],
            y=historical_df["demanda"],
            mode="lines+markers",
            name="Histórico",
            line=dict(color="#2563eb", width=3),
            marker=dict(size=8),
        )
    )
    figure.add_trace(
        go.Scatter(
            x=forecast_df["semana"],
            y=forecast_df["demanda_prevista"],
            mode="lines+markers",
            name="Previsão",
            line=dict(color="#f97316", width=3, dash="dash"),
            marker=dict(size=8),
        )
    )
    figure.update_layout(
        height=430,
        margin=dict(l=10, r=10, t=20, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis_title="Semana",
        yaxis_title="Demanda",
        hovermode="x unified",
    )
    return figure


def format_number(value: float | None) -> str:
    if value is None:
        return "Não disponível"
    return f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def best_method_name(comparison_df: pd.DataFrame) -> str | None:
    valid_errors = comparison_df.dropna(subset=["erro_medio_absoluto"])
    if valid_errors.empty:
        return None
    best_index = valid_errors["erro_medio_absoluto"].astype(float).idxmin()
    return str(valid_errors.loc[best_index, "metodo"])


def show_results(
    product_name: str,
    raw_demands: str,
    horizon: int,
    method_key: str,
) -> None:
    try:
        analysis = build_forecast_analysis(
            product_name=product_name,
            raw_demands=raw_demands,
            horizon=horizon,
            method_key=method_key,
        )
    except (ValidationError, ValueError) as exc:
        st.error(str(exc))
        return

    historical_df = pd.DataFrame(analysis.historical_table)
    forecast_df = pd.DataFrame(analysis.forecast_table)
    try:
        comparison_df = pd.DataFrame(compare_methods(raw_demands, horizon=horizon))
    except ValueError as exc:
        st.warning(f"Não foi possível comparar todos os métodos: {exc}")
        comparison_df = pd.DataFrame()

    st.subheader(f"Resultado para {analysis.product_name}")
    best_method = best_method_name(comparison_df) if not comparison_df.empty else None
    metric_cols = st.columns(5)
    metric_cols[0].metric("Semanas históricas", len(historical_df))
    metric_cols[1].metric("Semanas previstas", len(forecast_df))
    metric_cols[2].metric("Tendência", analysis.interpretation.trend.capitalize())
    metric_cols[3].metric("Erro médio absoluto", format_number(analysis.historical_error_mae))
    metric_cols[4].metric("Melhor método", best_method or "Não disponível")

    st.plotly_chart(build_chart(historical_df, forecast_df), use_container_width=True)

    table_cols = st.columns(2)
    with table_cols[0]:
        st.markdown("#### Histórico")
        st.dataframe(
            historical_df.rename(columns={"semana": "Semana", "demanda": "Demanda"}),
            use_container_width=True,
            hide_index=True,
        )
    with table_cols[1]:
        st.markdown("#### Previsão")
        st.dataframe(
            forecast_df.rename(
                columns={
                    "semana": "Semana",
                    "demanda_prevista": "Demanda prevista",
                    "metodo": "Método",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )

    if not comparison_df.empty:
        st.markdown("#### Comparação entre métodos")
        comparison_df["melhor"] = comparison_df["metodo"].eq(best_method)
        display_comparison_df = comparison_df.rename(
            columns={
                "metodo": "Método",
                "primeira_previsao": "Primeira previsão",
                "erro_medio_absoluto": "Erro médio absoluto",
                "melhor": "Menor erro?",
            }
        )
        display_comparison_df["Erro médio absoluto"] = display_comparison_df[
            "Erro médio absoluto"
        ].map(lambda value: None if pd.isna(value) else round(float(value), 2))
        st.dataframe(display_comparison_df, use_container_width=True, hide_index=True)
        if best_method:
            st.success(f"Método com menor erro histórico: {best_method}.")
        st.caption(
            "O menor erro histórico ajuda a comparar métodos, mas não garante a melhor previsão futura."
        )

    st.markdown("#### Recomendação gerencial")
    st.info(analysis.interpretation.recommendation)
    st.warning(analysis.interpretation.warning)


def main() -> None:
    configure_page()

    st.title("Previsor de Demanda Semanal")
    st.write(
        "Informe o histórico de demanda de um produto para estimar as próximas semanas "
        "e apoiar decisões de produção."
    )

    with st.sidebar:
        st.header("Entradas")
        product_name = st.text_input("Nome do produto", value="Produto exemplo")
        horizon = st.number_input(
            "Número de semanas a prever",
            min_value=1,
            max_value=12,
            value=4,
            step=1,
        )
        selected_method_label = st.selectbox(
            "Método de previsão",
            options=list(METHOD_OPTIONS.keys()),
            index=0,
        )
        uploaded_file = st.file_uploader(
            "Importar CSV ou XLSX com coluna demanda",
            type=UPLOAD_TYPES,
        )

    uploaded_demands = demands_from_upload(uploaded_file)
    raw_demands = st.text_area(
        "Demandas históricas semanais",
        value=uploaded_demands or DEFAULT_DEMANDS,
        height=140,
        help="Separe os valores por vírgula, ponto e vírgula ou quebra de linha.",
    )

    preview_cols = st.columns([2, 1])
    with preview_cols[0]:
        try:
            parsed_demands = parse_demands(raw_demands)
            preview_df = pd.DataFrame(
                {
                    "Semana": range(1, len(parsed_demands) + 1),
                    "Demanda": parsed_demands,
                }
            )
            st.markdown("#### Prévia dos dados de entrada")
            st.dataframe(preview_df, use_container_width=True, hide_index=True)
        except ValidationError as exc:
            st.error(str(exc))
    with preview_cols[1]:
        st.markdown("#### Método selecionado")
        st.write(selected_method_label)
        st.write("Previsão padrão da atividade: 4 semanas futuras.")

    if st.button("Gerar previsão", type="primary", use_container_width=True):
        show_results(
            product_name=product_name,
            raw_demands=raw_demands,
            horizon=int(horizon),
            method_key=METHOD_OPTIONS[selected_method_label],
        )


if __name__ == "__main__":
    main()
