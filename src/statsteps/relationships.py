"""Covariance and Pearson correlation."""

from typing import Iterable
import numpy as np

from .core import CalculationResult, validate_pair
from .core import Step
from .formatting import format_number


def covariance_correlation(x: Iterable[float], y: Iterable[float]) -> CalculationResult:
    """
    Calculate sample covariance and Pearson correlation coefficient.

    Both variables require at least 2 observations and nonzero sample variance.

    Returns
    -------
    CalculationResult
        Covariance, correlation, and explicit deviation-based steps.

    Raises
    ------
    ValueError
        For unequal paired lengths or zero variance.
    """
    x_values, y_values = validate_pair(x, y)
    n = x_values.size
    x_mean = float(np.mean(x_values))
    y_mean = float(np.mean(y_values))
    dx = x_values - x_mean
    dy = y_values - y_mean
    covariance_numerator = float(np.sum(dx * dy))
    covariance = covariance_numerator / (n - 1)
    ssx = float(np.sum(dx ** 2))
    ssy = float(np.sum(dy ** 2))
    if ssx == 0 or ssy == 0:
        raise ValueError("Pearson correlation is undefined when a variable has zero variance.")
    correlation = covariance_numerator / np.sqrt(ssx * ssy)

    steps = [
        Step("Paired observations", "Validated matching observations and sample size.",
             "n = number of pairs", str(n), str(n)),
        Step("Means", "Calculated each variable's arithmetic mean.",
             "x-bar=sum(x)/n; y-bar=sum(y)/n",
             f"x-bar={format_number(x_mean)}, y-bar={format_number(y_mean)}",
             f"x-bar={format_number(x_mean)}, y-bar={format_number(y_mean)}"),
        Step("Deviations", "Subtracted means from each observation.",
             "dx_i=x_i-x-bar; dy_i=y_i-y-bar",
             f"sum(dx^2)={format_number(ssx)}, sum(dy^2)={format_number(ssy)}",
             "Deviation vectors used in next formulas"),
        Step("Covariance numerator", "Summed the products of paired deviations.",
             "Sxy=sum((x_i-x-bar)(y_i-y-bar))",
             f"sum(dx*dy)={format_number(covariance_numerator)}",
             format_number(covariance_numerator)),
        Step("Sample covariance", "Divided the covariance numerator by n-1.",
             "s_xy=Sxy/(n-1)",
             f"{format_number(covariance_numerator)}/({n}-1)",
             format_number(covariance)),
        Step("Pearson correlation", "Normalized covariance using the two sums of squares.",
             "r=Sxy/sqrt(Sxx*Syy)",
             f"{format_number(covariance_numerator)}/sqrt({format_number(ssx)}*{format_number(ssy)})",
             format_number(correlation)),
    ]
    return CalculationResult({
        "n": n, "x_mean": x_mean, "y_mean": y_mean,
        "covariance": covariance, "correlation": float(correlation),
    }, steps)
