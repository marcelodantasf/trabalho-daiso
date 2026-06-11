"""Forecasting methods used by the Streamlit app.

The functions in this module avoid UI concerns so they can be tested directly.
They intentionally implement simple, explainable methods from the activity brief.
"""

from __future__ import annotations

from dataclasses import dataclass
from statistics import mean


@dataclass(frozen=True)
class ForecastResult:
    """Forecast values and a short formula-oriented explanation."""

    method: str
    values: list[float]
    explanation: str


def _ensure_positive_horizon(horizon: int) -> None:
    if horizon < 1:
        raise ValueError("O numero de semanas futuras deve ser maior que zero.")


def _ensure_demands(demands: list[float], minimum: int = 1) -> None:
    if len(demands) < minimum:
        raise ValueError(f"Informe pelo menos {minimum} valor(es) de demanda.")


def naive_forecast(demands: list[float], horizon: int) -> ForecastResult:
    """Repeat the last observed demand for every future week."""

    _ensure_demands(demands)
    _ensure_positive_horizon(horizon)
    last_value = float(demands[-1])
    return ForecastResult(
        method="Ingenuo",
        values=[last_value for _ in range(horizon)],
        explanation="Repete a ultima demanda observada como previsao futura.",
    )


def simple_moving_average(
    demands: list[float], horizon: int, window: int = 3
) -> ForecastResult:
    """Forecast by averaging the latest values in a rolling window.

    For multi-step forecasts, each predicted value is appended to the temporary
    series before calculating the next future week.
    """

    _ensure_demands(demands)
    _ensure_positive_horizon(horizon)
    if window < 1:
        raise ValueError("A janela da media movel deve ser maior que zero.")
    if len(demands) < window:
        raise ValueError("Ha poucos dados para a janela de media movel escolhida.")

    series = [float(value) for value in demands]
    forecast_values: list[float] = []
    for _ in range(horizon):
        next_value = mean(series[-window:])
        forecast_values.append(float(next_value))
        series.append(float(next_value))

    return ForecastResult(
        method="Media movel simples",
        values=forecast_values,
        explanation=f"Calcula a media dos ultimos {window} valores da serie.",
    )


def weighted_moving_average(
    demands: list[float], horizon: int, weights: list[float] | None = None
) -> ForecastResult:
    """Forecast with larger weight for recent demand values."""

    _ensure_demands(demands)
    _ensure_positive_horizon(horizon)
    normalized_weights = weights or [0.2, 0.3, 0.5]
    if any(weight < 0 for weight in normalized_weights):
        raise ValueError("Os pesos nao podem ser negativos.")
    total_weight = sum(normalized_weights)
    if total_weight <= 0:
        raise ValueError("A soma dos pesos deve ser maior que zero.")
    if len(demands) < len(normalized_weights):
        raise ValueError("Ha poucos dados para a quantidade de pesos escolhida.")

    normalized_weights = [weight / total_weight for weight in normalized_weights]
    series = [float(value) for value in demands]
    forecast_values: list[float] = []

    for _ in range(horizon):
        window_values = series[-len(normalized_weights) :]
        next_value = sum(
            demand * weight
            for demand, weight in zip(window_values, normalized_weights, strict=True)
        )
        forecast_values.append(float(next_value))
        series.append(float(next_value))

    return ForecastResult(
        method="Media movel ponderada",
        values=forecast_values,
        explanation="Calcula media ponderada dando mais importancia aos dados recentes.",
    )


def exponential_smoothing(
    demands: list[float], horizon: int, alpha: float = 0.3
) -> ForecastResult:
    """Simple exponential smoothing forecast."""

    _ensure_demands(demands)
    _ensure_positive_horizon(horizon)
    if not 0 < alpha <= 1:
        raise ValueError("O alfa deve ser maior que 0 e menor ou igual a 1.")

    forecast = float(demands[0])
    for demand in demands[1:]:
        forecast = alpha * float(demand) + (1 - alpha) * forecast

    return ForecastResult(
        method="Suavizacao exponencial simples",
        values=[float(forecast) for _ in range(horizon)],
        explanation=f"Combina demanda recente e previsao anterior usando alfa={alpha}.",
    )


def linear_regression(demands: list[float], horizon: int) -> ForecastResult:
    """Forecast by fitting a simple line using least squares."""

    _ensure_demands(demands, minimum=2)
    _ensure_positive_horizon(horizon)

    y_values = [float(value) for value in demands]
    x_values = [float(index) for index in range(1, len(y_values) + 1)]
    x_mean = mean(x_values)
    y_mean = mean(y_values)

    denominator = sum((x_value - x_mean) ** 2 for x_value in x_values)
    if denominator == 0:
        slope = 0.0
    else:
        numerator = sum(
            (x_value - x_mean) * (y_value - y_mean)
            for x_value, y_value in zip(x_values, y_values, strict=True)
        )
        slope = numerator / denominator

    intercept = y_mean - slope * x_mean
    forecast_values = [
        float(intercept + slope * future_week)
        for future_week in range(len(y_values) + 1, len(y_values) + horizon + 1)
    ]

    return ForecastResult(
        method="Regressao linear simples",
        values=forecast_values,
        explanation="Projeta a tendencia linear observada nas semanas historicas.",
    )


FORECAST_METHODS = {
    "ingenuo": naive_forecast,
    "media_movel_simples": simple_moving_average,
    "media_movel_ponderada": weighted_moving_average,
    "suavizacao_exponencial": exponential_smoothing,
    "regressao_linear": linear_regression,
}
