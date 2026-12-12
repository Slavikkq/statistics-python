# API Reference

## `statsteps.descriptive_stats(values)`

Returns count, mean, median, all modes, minimum, maximum, range, quartiles,
sample variance, and sample standard deviation.

Minimum: 2 observations. Raises `TypeError` for non-numeric values and
`ValueError` for empty, multidimensional, non-finite, or insufficient data.

## `statsteps.mean_ci_t(values, confidence=0.95)`

Returns lower and upper bounds for a two-sided t confidence interval.
Confidence must be numeric and strictly between 0 and 1.

Assumptions: independent observations and approximate normality or sufficient
sample size.

## `statsteps.one_sample_t_test(values, mu0, alternative="two-sided", alpha=0.05)`

Returns t statistic, degrees of freedom, p-value, significance decision, and
steps. Alternatives are `two-sided`, `greater`, and `less`.

It raises `ValueError` if alpha is invalid, n is below 2, or sample standard
deviation is zero.

## `statsteps.covariance_correlation(x, y)`

Returns sample covariance and Pearson correlation. `x` and `y` require matching
finite one-dimensional sequences and at least 2 pairs. Zero variance in either
variable is rejected.

## `statsteps.linear_regression(x, y)`

Returns intercept, slope, fitted values, residuals, SSE, SST, and R-squared for
`y=b0+b1*x`. It requires matching pairs and nonzero x variance.

## `CalculationResult`

Fields:

- `values`: numerical values in a dictionary.
- `steps`: ordered `Step` objects.
- `units`: optional unit label.
- `render()`: text representation of the calculation trace.

## `Step`

Fields:

- `title`
- `explanation`
- `formula`
- `substitution`
- `result`
- `render()`
