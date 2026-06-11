"""Input parsing and validation for demand forecasting."""

from __future__ import annotations


class ValidationError(ValueError):
    """Raised when user input cannot be used safely."""


def parse_demands(raw_demands: str | list[int | float | str]) -> list[float]:
    """Convert text or a list into validated non-negative demand values."""

    if isinstance(raw_demands, str):
        tokens = raw_demands.replace(";", ",").replace("\n", ",").split(",")
    else:
        tokens = list(raw_demands)

    demands: list[float] = []
    for index, token in enumerate(tokens, start=1):
        value_text = str(token).strip()
        if not value_text:
            continue
        try:
            value = float(value_text.replace(",", "."))
        except ValueError as exc:
            raise ValidationError(
                f"A demanda na posicao {index} nao e numerica: {value_text}."
            ) from exc
        if value < 0:
            raise ValidationError(
                f"A demanda na posicao {index} nao pode ser negativa."
            )
        demands.append(value)

    if not demands:
        raise ValidationError("Informe pelo menos uma demanda historica.")
    return demands


def validate_forecast_input(
    product_name: str,
    demands: list[float],
    horizon: int,
    minimum_demands: int = 3,
) -> None:
    """Validate the common fields required by the backend."""

    if not product_name or not product_name.strip():
        raise ValidationError("Informe o nome do produto.")
    if len(demands) < minimum_demands:
        raise ValidationError(
            f"Informe pelo menos {minimum_demands} demandas historicas."
        )
    if horizon < 1:
        raise ValidationError("O numero de semanas a prever deve ser maior que zero.")
    if any(value < 0 for value in demands):
        raise ValidationError("As demandas historicas nao podem ser negativas.")
