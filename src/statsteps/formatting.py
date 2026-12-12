"""Human-readable formatting helpers."""

from typing import Iterable


def format_number(value: float, decimals: int = 6) -> str:
    """Format a number without unnecessary floating-point noise."""
    if abs(value) >= 1e12 or (0 < abs(value) < 1e-6):
        return f"{value:.{decimals}e}"
    return f"{value:.{decimals}f}"


def format_list(values: Iterable[float], decimals: int = 4) -> str:
    """Format a sequence as bracketed comma-separated values."""
    return "[" + ", ".join(format_number(float(value), decimals) for value in values) + "]"
