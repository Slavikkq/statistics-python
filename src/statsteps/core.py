"""Shared types and input validation."""

from dataclasses import dataclass, field
from typing import Iterable, List

import numpy as np


@dataclass(frozen=True)
class Step:
    """One transparent calculation step."""

    title: str
    explanation: str
    formula: str = ""
    substitution: str = ""
    result: str = ""

    def render(self) -> str:
        """Render this step in a human-readable text block."""
        lines = [f"{self.title}: {self.explanation}"]
        if self.formula:
            lines.append(f"  Formula: {self.formula}")
        if self.substitution:
            lines.append(f"  Substitution: {self.substitution}")
        if self.result:
            lines.append(f"  Result: {self.result}")
        return "\n".join(lines)


@dataclass(frozen=True)
class CalculationResult:
    """A numerical result together with its calculation trace."""

    values: dict
    steps: List[Step] = field(default_factory=list)
    units: str = ""

    def render(self) -> str:
        """Return a complete textual calculation."""
        answer = "\n\n".join(step.render() for step in self.steps)
        if not answer:
            answer = "No calculation steps supplied."
        return answer


def validate_values(values: Iterable[float], name: str = "data") -> np.ndarray:
    """Validate a one-dimensional finite numeric sample."""
    try:
        array = np.asarray(list(values) if not isinstance(values, np.ndarray) else values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise TypeError(f"{name} must contain numeric values.") from exc
    if array.ndim != 1:
        raise ValueError(f"{name} must be one-dimensional.")
    if array.size == 0:
        raise ValueError(f"{name} must not be empty.")
    if not np.all(np.isfinite(array)):
        raise ValueError(f"{name} must contain only finite values.")
    return array


def validate_pair(x: Iterable[float], y: Iterable[float]) -> tuple:
    """Validate paired, one-dimensional samples of equal length."""
    x_array = validate_values(x, "x")
    y_array = validate_values(y, "y")
    if x_array.shape != y_array.shape:
        raise ValueError("x and y must have the same number of observations.")
    if x_array.size < 2:
        raise ValueError("At least 2 paired observations are required.")
    return x_array, y_array
