"""Confidence intervals and one-sample t inference."""

from typing import Iterable
import numpy as np
from scipy import stats

from .core import CalculationResult, Step, validate_values
from .formatting import format_number


def mean_ci_t(values: Iterable[float], confidence: float = 0.95) -> CalculationResult:
    """
    Construct a two-sided confidence interval for the population mean.

    Requires independent observations and a reasonably normal population or
    a sufficiently large sample. For n < 2 no sample standard deviation exists.

    Parameters
    ----------
    values : Iterable[float]
        Finite numeric observations.
    confidence : float, optional
        Confidence level strictly between 0 and 1. Default is 0.95.

    Returns
    -------
    CalculationResult
        Lower/upper bounds and the calculation steps.

    Raises
    ------
    ValueError
        If confidence is outside (0, 1), data are empty, or n < 2.
    """
    data = validate_values(values)
    if not isinstance(confidence, (int, float)) or not np.isfinite(confidence):
        raise TypeError("confidence must be a numeric value.")
    confidence = float(confidence)
    if not 0 < confidence < 1:
        raise ValueError("confidence must be strictly between 0 and 1.")
    if data.size < 2:
        raise ValueError("A t confidence interval requires at least 2 observations.")

    n = data.size
    mean = float(np.mean(data))
    variance = float(np.sum((data - mean) ** 2) / (n - 1))
    std = float(np.sqrt(variance))
    standard_error = std / np.sqrt(n)
    critical = float(stats.t.ppf((1 + confidence) / 2, df=n - 1))
    margin = critical * standard_error
    lower = mean - margin
    upper = mean + margin

    steps = [
        Step("Sample size", "Counted finite observations.", "n", str(n), str(n)),
        Step("Sample mean", "Computed the arithmetic mean.", "x-bar = sum(x_i)/n",
             f"sum(x_i)/{n}", format_number(mean)),
        Step("Sample variance", "Used n-1 in the sample variance denominator.",
             "s^2 = sum((x_i-x-bar)^2)/(n-1)",
             f"{format_number(float(np.sum((data-mean)**2)))}/({n}-1)",
             format_number(variance)),
        Step("Sample standard deviation", "Took the positive square root of variance.",
             "s = sqrt(s^2)", f"sqrt({format_number(variance)})", format_number(std)),
        Step("Standard error", "Divided the sample standard deviation by sqrt(n).",
             "SE = s/sqrt(n)", f"{format_number(std)}/sqrt({n})", format_number(standard_error)),
        Step("Critical value", "Found the two-sided t quantile with n-1 degrees of freedom.",
             "t* = t_(1-(1-C)/2, df=n-1)",
             f"t({format_number((1+confidence)/2)}, df={n-1})", format_number(critical)),
        Step("Margin of error", "Multiplied the critical value by the standard error.",
             "E = t* * SE", f"{format_number(critical)} * {format_number(standard_error)}",
             format_number(margin)),
        Step("Confidence interval", "Subtracted and added the margin to the sample mean.",
             "CI = (x-bar-E, x-bar+E)",
             f"({format_number(mean)}-{format_number(margin)}, {format_number(mean)}+{format_number(margin)})",
             f"({format_number(lower)}, {format_number(upper)})"),
    ]
    return CalculationResult({
        "confidence": confidence, "n": n, "mean": mean, "standard_error": standard_error,
        "degrees_of_freedom": n - 1, "critical_value": critical,
        "margin_of_error": margin, "lower": lower, "upper": upper,
    }, steps)


def one_sample_t_test(values: Iterable[float], mu0: float, alternative: str = "two-sided",
                      alpha: float = 0.05) -> CalculationResult:
    """
    Perform a one-sample Student t-test.

    Parameters
    ----------
    values : Iterable[float]
        Finite numeric observations.
    mu0 : float
        Hypothesized population mean under H0.
    alternative : {"two-sided", "greater", "less"}
        Direction of the alternative hypothesis.
    alpha : float, optional
        Significance level in (0, 1). Default is 0.05.

    Returns
    -------
    CalculationResult
        Statistic, p-value, decision, and calculation steps.

    Raises
    ------
    ValueError
        For invalid alternatives, alpha, sample size, or a zero standard error.
    """
    data = validate_values(values)
    if not isinstance(mu0, (int, float)) or not np.isfinite(mu0):
        raise TypeError("mu0 must be a finite numeric value.")
    if alternative not in {"two-sided", "greater", "less"}:
        raise ValueError("alternative must be 'two-sided', 'greater', or 'less'.")
    if not isinstance(alpha, (int, float)) or not np.isfinite(alpha):
        raise TypeError("alpha must be a numeric value.")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be strictly between 0 and 1.")
    if data.size < 2:
        raise ValueError("A one-sample t-test requires at least 2 observations.")

    n = data.size
    mean = float(np.mean(data))
    variance = float(np.sum((data - mean) ** 2) / (n - 1))
    std = float(np.sqrt(variance))
    if std == 0:
        raise ValueError("The t statistic is undefined when sample standard deviation is zero.")
    standard_error = std / np.sqrt(n)
    statistic = (mean - float(mu0)) / standard_error
    df = n - 1
    if alternative == "two-sided":
        p_value = float(2 * stats.t.sf(abs(statistic), df=df))
        h1 = f"H1: mu != {format_number(mu0)}"
    elif alternative == "greater":
        p_value = float(stats.t.sf(statistic, df=df))
        h1 = f"H1: mu > {format_number(mu0)}"
    else:
        p_value = float(stats.t.cdf(statistic, df=df))
        h1 = f"H1: mu < {format_number(mu0)}"
    reject = p_value < alpha
    decision = "Reject H0" if reject else "Fail to reject H0"

    steps = [
        Step("Hypotheses", "Set the null and alternative hypotheses.",
             f"H0: mu = {format_number(mu0)}", h1,
             f"H1 direction: {alternative}"),
        Step("Sample mean and size", "Calculated n and the sample mean.",
             "x-bar = sum(x_i)/n", f"n={n}", f"x-bar={format_number(mean)}"),
        Step("Sample standard deviation", "Used n-1 for sample variance.",
             "s = sqrt(sum((x_i-x-bar)^2)/(n-1))",
             f"s^2 = sum(...)/({n}-1)", format_number(std)),
        Step("Standard error", "Standardized the sample mean.",
             "SE = s/sqrt(n)", f"{format_number(std)}/sqrt({n})",
             format_number(standard_error)),
        Step("t statistic", "Compared the difference from mu0 with the standard error.",
             "t = (x-bar-mu0)/SE",
             f"({format_number(mean)}-{format_number(mu0)})/{format_number(standard_error)}",
             format_number(statistic)),
        Step("Degrees of freedom", "Used n-1 degrees of freedom.",
             "df = n-1", str(n), str(df)),
        Step("p-value", "Calculated tail probability according to the alternative.",
             "tail probability under t(df)", f"alternative={alternative}", format_number(p_value)),
        Step("Decision", "Compared p-value with the significance level.",
             "Reject H0 if p < alpha",
             f"{format_number(p_value)} < {format_number(alpha)}", decision),
    ]
    return CalculationResult({
        "n": n, "mean": mean, "standard_deviation": std, "mu0": float(mu0),
        "alternative": alternative, "alpha": alpha, "statistic": float(statistic),
        "degrees_of_freedom": df, "p_value": p_value, "reject_null": reject,
        "decision": decision,
    }, steps)
