# Software Requirements Specification

## 1. Purpose

StatSteps shall provide a small Python library for educational mathematical
statistics. It shall expose numerical answers and an ordered, human-readable
trace for every calculation.

## 2. Functional requirements

FR-1: Calculate count, mean, median, all modes, minimum, maximum, range,
linearly interpolated quartiles, sample variance, and sample standard deviation.

FR-2: Calculate a two-sided t confidence interval for a population mean.

FR-3: Run a one-sample t-test with `"two-sided"`, `"greater"`, or `"less"` and
a significance level in `(0, 1)`.

FR-4: Calculate sample covariance and Pearson correlation for paired data.

FR-5: Fit a simple least-squares line `y = b0 + b1*x`, returning intercept,
slope, fitted values, residuals, SSE, SST, and R-squared.

FR-6: Every public result shall include a `values` mapping and an ordered
`steps` list. Each step shall contain title, explanation, formula, substitution,
and result fields where applicable.

## 3. Input and validation requirements

- Data shall be one-dimensional and finite.
- Empty and non-numeric samples shall raise clear `ValueError` or `TypeError`.
- Paired variables shall have equal lengths.
- Descriptive statistics and inference methods requiring variance shall need at
  least 2 observations.
- Confidence and significance levels shall be finite and strictly between 0 and
  1.
- Alternative names shall be one of `two-sided`, `greater`, or `less`.
- A constant sample has zero variance. A t-test, covariance, correlation,
  and regression shall reject that degenerate operation with a clear error.

## 4. Statistical assumptions and rules

- Quartiles use linear interpolation (R type 7): `h=(n-1)p`, with interpolation
  between the floor and ceiling positions.
- Variance and covariance are sample quantities divided by `n-1`.
- Pearson correlation assumes paired observations and no missing values.
- t intervals and tests assume independent observations and approximate
  population normality or a sufficiently large sample.
- `R-squared` is `1-SSE/SST`; because the current implementation has no
  intercept-only edge case and requires at least 2 distinct x values, it is
  returned only for positive SST.

## 5. Public API contract

`CalculationResult.render()` shall return text containing all recorded steps.
Public functions shall not suppress invalid-input exceptions.

## 6. Acceptance checks

- Known formulas for [1, 2, 2, 4] shall pass.
- The [1, 2, 3, 4, 5] t interval shall match an explicit t formula.
- Perfect positive correlation and perfect linear regression shall return 1.
- Invalid and degenerate inputs shall raise documented exceptions.
