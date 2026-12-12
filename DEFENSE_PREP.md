# Defense Preparation

## Python packages and package structure

A Python package is a directory with Python modules and usually
`__init__.py`. StatSteps uses `src/statsteps` and separates descriptive,
inference, relationship, regression, validation, formatting, and public API code.

## `__init__.py`

`__init__.py` marks a package for older Python tools and executes when the
package is imported. Here it re-exports the public classes and functions so users
can import `from statsteps import descriptive_stats`.

## Absolute and relative imports

An absolute import begins from the package or environment, for example
`from statsteps.core import Step`. A relative import begins from the current
package, for example `from .core import Step`.

## Installing packages

Use `python -m pip install -e .` for a local editable install. Build metadata
is in `pyproject.toml`. The test extras are installed with
`python -m pip install -e ".[test,example]"`.

## Open-source licenses

A license states permissions and obligations for reuse. This project proposes
MIT, which permits reuse with copyright and license notice but provides the
software without warranty. The choice must be confirmed before publication.

## Quartiles

StatSteps uses R type 7 linear interpolation: `h=(n-1)p`. Q1, median, and Q3
use p=0.25, 0.50, and 0.75.

## Sample variance

The sample variance divides squared deviations from the mean by `n-1`.
This differs from population variance, which divides by `n`.

## Confidence interval assumptions

A t confidence interval assumes independent observations and approximate
normality or adequate sample size. It uses `t*(df=n-1)` and
`x-bar ± t* s/sqrt(n)`.

## One-sample t-test

The test statistic is `(x-bar-mu0)/(s/sqrt(n))`, with `n-1` degrees of
freedom. The implementation supports two-sided, greater, and less alternatives.

## Covariance and Pearson correlation

Covariance is `sum((x-xbar)(y-ybar))/(n-1)`. Pearson correlation divides this
centered cross-product sum by the square root of the two sums of squares.
Correlation requires nonzero variance in both variables.

## Regression

OLS fits `y=b0+b1*x` by minimizing squared residuals. The slope is
`Sxy/Sxx`; the intercept is `ybar-b1*xbar`. R-squared is `1-SSE/SST`.

## Step generation

`Step` stores a title, explanation, formula, substitution, and result.
Each public method constructs explicit `Step` objects and returns them through
`CalculationResult.render()`.
