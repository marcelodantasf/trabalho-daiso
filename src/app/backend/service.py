"""Use-case orchestration for the Streamlit frontend."""

from __future__ import annotations

from dataclasses import dataclass

from .forecast_methods import FORECAST_METHODS, ForecastResult
from .interpretation import DemandInterpretation, interpret_demand
from .metrics import historical_mae
from .validation import parse_demands, validate_forecast_input


@dataclass(frozen=True)
class ForecastAnalysis:
    """Complete result expected by the frontend."""

    product_name: str
    historical_table: list[dict[str, float | int]]
    forecast_table: list[dict[str, float | int | str]]
    forecast: ForecastResult
    interpretation: DemandInterpretation
    historical_error_mae: float | None


def build_historical_table(demands: list[float]) -> list[dict[str, float | int]]:
    return [
        {"semana": index, "demanda": float(demand)}
        for index, demand in enumerate(demands, start=1)
    ]


def build_forecast_table(
    demands: list[float], forecast: ForecastResult
) -> list[dict[str, float | int | str]]:
    first_future_week = len(demands) + 1
    return [
        {
            "semana": first_future_week + index,
            "demanda_prevista": float(value),
            "metodo": forecast.method,
        }
        for index, value in enumerate(forecast.values)
    ]


def build_forecast_analysis(
    product_name: str,
    raw_demands: str | list[int | float | str],
    horizon: int = 4,
    method_key: str = "media_movel_simples",
) -> ForecastAnalysis:
    """Validate inputs, run the selected method and return display-ready data."""

    demands = parse_demands(raw_demands)
    validate_forecast_input(product_name, demands, horizon)
    if method_key not in FORECAST_METHODS:
        raise ValueError(f"Metodo de previsao desconhecido: {method_key}.")

    forecast = FORECAST_METHODS[method_key](demands, horizon)
    interpretation = interpret_demand(demands, forecast.values)
    error = historical_mae(demands, method_key)

    return ForecastAnalysis(
        product_name=product_name.strip(),
        historical_table=build_historical_table(demands),
        forecast_table=build_forecast_table(demands, forecast),
        forecast=forecast,
        interpretation=interpretation,
        historical_error_mae=error,
    )


def compare_methods(
    raw_demands: str | list[int | float | str],
    horizon: int = 4,
    method_keys: list[str] | None = None,
) -> list[dict[str, float | str | None]]:
    """Return forecast and error summary for multiple methods."""

    demands = parse_demands(raw_demands)
    selected_methods = method_keys or list(FORECAST_METHODS)
    comparison: list[dict[str, float | str | None]] = []

    for method_key in selected_methods:
        if method_key not in FORECAST_METHODS:
            raise ValueError(f"Metodo de previsao desconhecido: {method_key}.")
        forecast = FORECAST_METHODS[method_key](demands, horizon)
        comparison.append(
            {
                "metodo": forecast.method,
                "primeira_previsao": forecast.values[0],
                "erro_medio_absoluto": historical_mae(demands, method_key),
            }
        )
    return comparison
