"""Simple least-squares linear regression."""

from typing import Iterable
import numpy as np

from .core import CalculationResult, validate_pair
from .core import Step
from .formatting import format_number


def linear_regression(x: Iterable[float], y: Iterable[float]) -> CalculationResult:
    """
    Fit y = intercept + slope*x by ordinary least squares.

    Requires at least 2 paired observations and a nonzero x variance.

    Returns
    -------
    CalculationResult
        Intercept, slope, fitted values, residuals, R-squared, and steps.

    Raises
    ------
    ValueError
        For mismatched samples, fewer than 2 pairs, or zero x variance.
    """
    x_values, y_values = validate_pair(x, y)
    n = x_values.size
    x_mean = float(np.mean(x_values))
    y_mean = float(np.mean(y_values))
    dx = x_values - x_mean
    dy = y_values - y_mean
    ssx = float(np.sum(dx ** 2))
    if ssx == 0:
        raise ValueError("Regression is undefined when x has zero variance.")
    sxy = float(np.sum(dx * dy))
    slope = sxy / ssx
    intercept = y_mean - slope * x_mean
    fitted = intercept + slope * x_values
    residuals = y_values - fitted
    sse = float(np.sum(residuals ** 2))
    sst = float(np.sum(dy ** 2))
    if sst == 0:
        raise ValueError("R-squared is undefined when y has zero variance.")
    r_squared = 1 - sse / sst

    steps = [
        Step("Sample means", "Calculated means of x and y.",
             "x-bar=sum(x)/n; y-bar=sum(y)/n",
             f"n={n}, x-bar={format_number(x_mean)}, y-bar={format_number(y_mean)}",
             f"x-bar={format_number(x_mean)}, y-bar={format_number(y_mean)}"),
        Step("Centered sums", "Calculated sums of squared x deviations and cross-products.",
             "Sxx=sum((x-x-bar)^2); Sxy=sum((x-x-bar)(y-y-bar))",
             f"Sxx={format_number(ssx)}, Sxy={format_number(sxy)}",
             f"Sxx={format_number(ssx)}, Sxy={format_number(sxy)}"),
        Step("Slope", "Divided the covariance numerator by x variation.",
             "b1=Sxy/Sxx", f"{format_number(sxy)}/{format_number(ssx)}",
             format_number(slope)),
        Step("Intercept", "Solved the fitted line through the point (x-bar, y-bar).",
             "b0=y-bar-b1*x-bar",
             f"{format_number(y_mean)}-{format_number(slope)}*{format_number(x_mean)}",
             format_number(intercept)),
        Step("Fitted equation", "Combined the least-squares intercept and slope.",
             "y-hat=b0+b1*x",
             f"y-hat={format_number(intercept)}+{format_number(slope)}*x",
             f"y-hat={format_number(intercept)}+{format_number(slope)}*x"),
        Step("Residuals", "Subtracted fitted values from observed y values.",
             "e_i=y_i-y-hat_i", f"SSE={format_number(sse)}",
             f"SSE={format_number(sse)}"),
        Step("Coefficient of determination", "Compared residual variation with total y variation.",
             "R^2=1-SSE/SST", f"SST={format_number(sst)}, SSE={format_number(sse)}",
             format_number(r_squared)),
    ]
    return CalculationResult({
        "n": n, "x_mean": x_mean, "y_mean": y_mean,
        "intercept": intercept, "slope": slope, "fitted_values": fitted.tolist(),
        "residuals": residuals.tolist(), "sse": sse, "sst": sst,
        "r_squared": r_squared,
    }, steps)
