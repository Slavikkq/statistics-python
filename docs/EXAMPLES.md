# Usage Examples

## Descriptive statistics

```python
from statsteps import descriptive_stats

result = descriptive_stats([1, 2, 2, 4])
print(result.values["mean"])
print(result.render())
```

## Confidence interval

```python
from statsteps import mean_ci_t

result = mean_ci_t([10, 11, 12, 13, 14], confidence=0.95)
print(result.values["lower"], result.values["upper"])
```

## t-test

```python
from statsteps import one_sample_t_test

result = one_sample_t_test([1, 2, 3, 4, 5], mu0=3,
                           alternative="two-sided", alpha=0.05)
print(result.values["decision"])
```

## Relationship and regression

```python
from statsteps import covariance_correlation, linear_regression

cov = covariance_correlation([1, 2, 3], [2, 4, 6])
fit = linear_regression([1, 2, 3], [2, 4, 6])
print(cov.values["correlation"])
print(fit.values["intercept"], fit.values["slope"])
```
