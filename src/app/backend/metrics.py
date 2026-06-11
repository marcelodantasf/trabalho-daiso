"""Forecast error metrics."""

from __future__ import annotations


def mean_absolute_error(actual: list[float], predicted: list[float]) -> float:
    """Return the mean absolute error between actual and predicted values."""

    if len(actual) != len(predicted):
        raise ValueError("As listas de valores reais e previstos devem ter o mesmo tamanho.")
    if not actual:
        raise ValueError("Informe pelo menos um par de valores para calcular erro.")
    errors = [abs(float(real) - float(pred)) for real, pred in zip(actual, predicted, strict=True)]
    return sum(errors) / len(errors)


def rolling_one_step_predictions(
    demands: list[float],
    method_key: str,
    minimum_train_size: int = 3,
) -> list[float]:
    """Generate one-step-ahead predictions for historical error estimation."""

    from .forecast_methods import FORECAST_METHODS

    if method_key not in FORECAST_METHODS:
        raise ValueError(f"Metodo desconhecido: {method_key}.")
    if len(demands) <= minimum_train_size:
        return []

    predictions: list[float] = []
    method = FORECAST_METHODS[method_key]
    for end_index in range(minimum_train_size, len(demands)):
        train = demands[:end_index]
        if method_key == "media_movel_ponderada" and len(train) < 3:
            continue
        prediction = method(train, 1).values[0]
        predictions.append(prediction)
    return predictions


def historical_mae(
    demands: list[float],
    method_key: str,
    minimum_train_size: int = 3,
) -> float | None:
    """Estimate MAE with rolling one-step-ahead predictions."""

    predictions = rolling_one_step_predictions(demands, method_key, minimum_train_size)
    if not predictions:
        return None
    actual = demands[-len(predictions) :]
    return mean_absolute_error(actual, predictions)
