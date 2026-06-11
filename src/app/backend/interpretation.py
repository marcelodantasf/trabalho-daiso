"""Managerial interpretation of demand behavior."""

from __future__ import annotations

from dataclasses import dataclass
from statistics import mean, pstdev


@dataclass(frozen=True)
class DemandInterpretation:
    """Trend label and recommendation text."""

    trend: str
    recommendation: str
    warning: str


def _relative_change(start: float, end: float) -> float:
    if start == 0:
        return 0.0 if end == 0 else 1.0
    return (end - start) / abs(start)


def interpret_demand(
    historical_demands: list[float],
    forecast_values: list[float],
) -> DemandInterpretation:
    """Classify the series and generate a production-oriented recommendation."""

    if not historical_demands:
        raise ValueError("Informe demandas historicas para interpretar a previsao.")
    combined_reference = forecast_values or historical_demands[-1:]

    demand_mean = mean(historical_demands)
    variation_ratio = 0.0
    if demand_mean > 0 and len(historical_demands) > 1:
        variation_ratio = pstdev(historical_demands) / demand_mean

    first_value = historical_demands[0]
    last_reference = combined_reference[-1]
    change = _relative_change(first_value, last_reference)

    if variation_ratio >= 0.35:
        trend = "irregular"
        recommendation = (
            "A demanda apresenta alta variacao. Antes de decidir a producao, "
            "analise fatores externos, sazonalidade, promocoes, eventos ou mudancas "
            "no comportamento dos clientes."
        )
    elif change >= 0.08:
        trend = "crescente"
        recommendation = (
            "A demanda apresenta tendencia de crescimento. Recomenda-se verificar "
            "se a capacidade produtiva e os insumos serao suficientes para atender "
            "as proximas semanas."
        )
    elif change <= -0.08:
        trend = "decrescente"
        recommendation = (
            "A demanda apresenta tendencia de queda. Recomenda-se cautela na producao "
            "para evitar excesso de estoque e aumento dos custos de armazenagem."
        )
    else:
        trend = "estavel"
        recommendation = (
            "A demanda apresenta comportamento relativamente estavel. A previsao pode "
            "ser usada como referencia para manter o planejamento de producao."
        )

    warning = (
        "A previsao e uma estimativa, nao uma certeza. Dados ruins, rupturas de mercado "
        "ou sazonalidade podem alterar o resultado futuro."
    )
    return DemandInterpretation(trend=trend, recommendation=recommendation, warning=warning)
