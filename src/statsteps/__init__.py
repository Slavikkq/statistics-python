"""Transparent educational statistics calculations."""

from .core import CalculationResult, Step
from .descriptive import descriptive_stats
from .inference import mean_ci_t, one_sample_t_test
from .relationships import covariance_correlation
from .regression import linear_regression

__all__ = [
    "CalculationResult",
    "Step",
    "descriptive_stats",
    "mean_ci_t",
    "one_sample_t_test",
    "covariance_correlation",
    "linear_regression",
]
__version__ = "0.1.0"
