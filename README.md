# StatSteps: Building a Python Package for Step-by-Step Mathematical Statistics

StatSteps is an educational Python package that performs compact descriptive,
confidence interval, hypothesis test, association, and regression calculations
while exposing every meaningful intermediate calculation.

## Installation

The package requires Python 3.9 or newer.

```powershell
python -m pip install -e .
python -m pip install -e ".[test,example]"
python -m pytest
python examples\example.py
```

## Quick example

```python
from statsteps import descriptive_stats, mean_ci_t

sample = descriptive_stats([1, 2, 2, 4])
print(sample.values)
print(sample.render())

interval = mean_ci_t([1, 2, 3, 4, 5], confidence=0.95)
print(interval.values["lower"], interval.values["upper"])
print(interval.render())
```

## Public API

- `descriptive_stats(values)`: count, mean, median, all modes, minimum,
  maximum, range, linearly interpolated quartiles, sample variance, and sample
  standard deviation.
- `mean_ci_t(values, confidence=0.95)`: two-sided Student t confidence interval
  for a mean.
- `one_sample_t_test(values, mu0, alternative="two-sided", alpha=0.05)`:
  one-sample t-test for `mu != mu0`, `mu > mu0`, or `mu < mu0`.
- `covariance_correlation(x, y)`: sample covariance and Pearson correlation.
- `linear_regression(x, y)`: least-squares intercept, slope, fitted values,
  residuals, and R-squared.

Every public method returns `CalculationResult(values, steps)`.
`Step` fields are `title`, `explanation`, `formula`, `substitution`, and
`result`. `CalculationResult.render()` prints a readable trace.

## Dependencies

- **NumPy**: numeric arrays and explicit descriptive formulas.
- **SciPy**: Student t quantiles and tail probabilities.
- **pandas**: optional example CSV loading.
- **pytest**: optional test runner.

Pandas is used only by the example and is therefore optional.

## Example data

`examples/anscombe.csv` contains Dataset I from the Anscombe Quartet. These
numbers are commonly available in public statistical references. The dataset
illustrates that summary statistics alone can conceal important shape. It is
used as an educational example, not as evidence for a scientific population.
