"""Backend logic for the weekly demand forecaster."""

from .forecast_methods import (
    ForecastResult,
    exponential_smoothing,
    linear_regression,
    naive_forecast,
    simple_moving_average,
    weighted_moving_average,
)
from .interpretation import interpret_demand
from .metrics import mean_absolute_error
from .service import ForecastAnalysis, build_forecast_analysis
from .validation import ValidationError, parse_demands, validate_forecast_input

__all__ = [
    "ForecastAnalysis",
    "ForecastResult",
    "ValidationError",
    "build_forecast_analysis",
    "exponential_smoothing",
    "interpret_demand",
    "linear_regression",
    "mean_absolute_error",
    "naive_forecast",
    "parse_demands",
    "simple_moving_average",
    "validate_forecast_input",
    "weighted_moving_average",
]
