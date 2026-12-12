"""Descriptive statistics."""

from typing import Iterable
import numpy as np

from .core import CalculationResult, Step, validate_values
from .formatting import format_list, format_number


def _quantile_linear(sorted_values: np.ndarray, probability: float) -> float:
    """Compute a quantile by linear interpolation (R type 7)."""
    position = (len(sorted_values) - 1) * probability
    lower = int(np.floor(position))
    upper = int(np.ceil(position))
    if lower == upper:
        return float(sorted_values[lower])
    fraction = position - lower
    return float(sorted_values[lower] + fraction * (sorted_values[upper] - sorted_values[lower]))


def descriptive_stats(values: Iterable[float]) -> CalculationResult:
    """
    Calculate descriptive statistics for a finite numeric sample.

    Quartiles use linear interpolation: h = (n - 1)p, with p in {0.25, 0.5, 0.75}.
    The sample variance divides by n - 1. At least two observations are required
    for variance and sample standard deviation.

    Parameters
    ----------
    values : Iterable[float]
        One-dimensional numeric observations.

    Returns
    -------
    CalculationResult
        Numerical values and ordered explanatory steps.

    Raises
    ------
    TypeError
        If values contain non-numeric items.
    ValueError
        If data are empty, multidimensional, non-finite, or too small.

    Examples
    --------
    >>> result = descriptive_stats([1, 2, 2, 4])
    >>> result.values["mean"]
    2.25
    """
    data = validate_values(values)
    if data.size < 2:
        raise ValueError("Descriptive variance requires at least 2 observations.")

    ordered = np.sort(data)
    mean = float(np.mean(data))
    median = float(np.median(data))
    counts = np.unique(data, return_counts=True)
    maximum_count = int(np.max(counts[1]))
    modes = counts[0][counts[1] == maximum_count].tolist()
    minimum = float(np.min(data))
    maximum = float(np.max(data))
    data_range = maximum - minimum
    q1 = _quantile_linear(ordered, 0.25)
    q2 = _quantile_linear(ordered, 0.50)
    q3 = _quantile_linear(ordered, 0.75)
    variance = float(np.sum((data - mean) ** 2) / (data.size - 1))
    std = float(np.sqrt(variance))

    steps = [
        Step("Input", "Accepted the sample and checked that every value is finite.",
             "x = (x1, x2, ..., xn)", format_list(data), f"n = {data.size}"),
        Step("Sorting", "Ordered observations for median, range, and quartiles.",
             "x_sorted = sort(x)", format_list(data), format_list(ordered)),
        Step("Mean", "Added observations and divided by the sample size.",
             "x-bar = sum(x_i) / n",
             f"{format_number(float(np.sum(data)))} / {data.size}",
             format_number(mean)),
        Step("Median", "Used the middle ordered value or midpoint of the two middle values.",
             "median = Q2", f"{format_number(q2)}", format_number(median)),
        Step("Modes", "Reported every value occurring with the greatest frequency.",
             "mode = values with maximum count", f"maximum frequency = {maximum_count}",
             format_list(modes)),
        Step("Minimum and maximum", "Read the smallest and largest ordered observations.",
             "min = x_(1); max = x_(n)",
             f"min = {format_number(minimum)}, max = {format_number(maximum)}",
             format_list([minimum, maximum])),
        Step("Range", "Subtracted the minimum from the maximum.",
             "R = max(x) - min(x)",
             f"{format_number(maximum)} - {format_number(minimum)}",
             format_number(data_range)),
        Step("Quartiles", "Used linear interpolation at positions (n-1)p.",
             "Qp = x_(j) + f(x_(j+1)-x_(j))", f"n = {data.size}",
             f"Q1 = {format_number(q1)}, Q2 = {format_number(q2)}, "
             f"Q3 = {format_number(q3)}"),
        Step("Sample variance", "Divided the sum of squared deviations by n-1.",
             "s^2 = sum((x_i-x-bar)^2)/(n-1)",
             f"sum((x_i-{format_number(mean)})^2)/({data.size}-1)",
             format_number(variance)),
        Step("Sample standard deviation", "Applied the square root to the sample variance.",
             "s = sqrt(s^2)", f"sqrt({format_number(variance)})", format_number(std)),
    ]
    values_dict = {
        "count": int(data.size), "mean": mean, "median": median, "modes": modes,
        "minimum": minimum, "maximum": maximum, "range": data_range,
        "q1": q1, "q2": q2, "q3": q3, "variance": variance, "standard_deviation": std,
    }
    return CalculationResult(values_dict, steps)
