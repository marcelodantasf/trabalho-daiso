import math

import pytest

from src.app.backend.forecast_methods import (
    linear_regression,
    naive_forecast,
    simple_moving_average,
    weighted_moving_average,
)
from src.app.backend.interpretation import interpret_demand
from src.app.backend.service import build_forecast_analysis, compare_methods
from src.app.backend.validation import ValidationError, parse_demands
from src.app.frontend.app import best_method_name, extract_demands_from_dataframe

import pandas as pd


def test_simple_moving_average_matches_manual_example():
    result = simple_moving_average([155, 160, 165], horizon=1, window=3)

    assert result.values == [160]


def test_linear_regression_projects_constant_growth():
    result = linear_regression([100, 110, 120, 130], horizon=3)

    assert result.values == pytest.approx([140, 150, 160])


def test_weighted_moving_average_matches_manual_example():
    result = weighted_moving_average([100, 110, 120], horizon=1, weights=[0.2, 0.3, 0.5])

    assert result.values == pytest.approx([113])


def test_naive_forecast_repeats_last_value():
    result = naive_forecast([120, 125, 165], horizon=4)

    assert result.values == [165, 165, 165, 165]


def test_parse_demands_accepts_commas_semicolons_and_line_breaks():
    result = parse_demands("100; 110\n120,130")

    assert result == [100, 110, 120, 130]


def test_parse_demands_rejects_negative_values():
    with pytest.raises(ValidationError):
        parse_demands("100, -50, 120")


def test_parse_demands_rejects_text_values():
    with pytest.raises(ValidationError):
        parse_demands("100, abc, 120")


def test_build_forecast_analysis_rejects_empty_product_name():
    with pytest.raises(ValidationError):
        build_forecast_analysis("", [100, 110, 120])


def test_build_forecast_analysis_rejects_too_few_demands():
    with pytest.raises(ValidationError):
        build_forecast_analysis("Produto", [100, 120])


def test_build_forecast_analysis_returns_tables_and_interpretation():
    analysis = build_forecast_analysis(
        product_name="Produto teste",
        raw_demands=[120, 125, 130, 128, 135, 140, 145, 150, 148, 155, 160, 165],
        horizon=4,
        method_key="media_movel_simples",
    )

    assert analysis.product_name == "Produto teste"
    assert len(analysis.historical_table) == 12
    assert len(analysis.forecast_table) == 4
    assert analysis.interpretation.trend == "crescente"
    assert analysis.historical_error_mae is not None


def test_compare_methods_returns_error_summary():
    comparison = compare_methods([100, 110, 120, 130, 140], horizon=2)

    assert {row["metodo"] for row in comparison} == {
        "Ingenuo",
        "Media movel simples",
        "Media movel ponderada",
        "Suavizacao exponencial simples",
        "Regressao linear simples",
    }
    assert all("erro_medio_absoluto" in row for row in comparison)


def test_best_method_name_returns_lowest_error():
    dataframe = pd.DataFrame(
        [
            {"metodo": "A", "erro_medio_absoluto": 4.0},
            {"metodo": "B", "erro_medio_absoluto": 2.0},
            {"metodo": "C", "erro_medio_absoluto": None},
        ]
    )

    assert best_method_name(dataframe) == "B"


def test_extract_demands_from_dataframe_prefers_demanda_column():
    dataframe = pd.DataFrame({"semana": [1, 2, 3], "demanda": [100, 110, 120]})

    assert extract_demands_from_dataframe(dataframe) == "100, 110, 120"


def test_extract_demands_from_dataframe_uses_last_numeric_column():
    dataframe = pd.DataFrame({"semana": [1, 2, 3], "valor": [100, 110, 120]})

    assert extract_demands_from_dataframe(dataframe) == "100, 110, 120"


def test_interpretation_detects_irregular_demand():
    interpretation = interpret_demand([50, 180, 60, 220, 70, 200], [120])

    assert interpretation.trend == "irregular"


def test_historical_error_is_numeric_when_available():
    analysis = build_forecast_analysis("Produto", [100, 100, 100, 100], method_key="ingenuo")

    assert analysis.historical_error_mae is not None
    assert math.isclose(analysis.historical_error_mae, 0)
