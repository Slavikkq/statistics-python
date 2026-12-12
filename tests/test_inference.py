import pytest
from scipy import stats

from statsteps import mean_ci_t, one_sample_t_test


def test_mean_ci_matches_known_t_formula():
    data = [1, 2, 3, 4, 5]
    result = mean_ci_t(data, 0.95)
    mean = 3.0
    se = (10 / 4) ** 0.5 / 5 ** 0.5
    critical = stats.t.ppf(0.975, 4)
    assert result.values["mean"] == pytest.approx(mean)
    assert result.values["lower"] == pytest.approx(mean - critical * se)
    assert result.values["upper"] == pytest.approx(mean + critical * se)
    assert len(result.steps) == 8


def test_one_sample_t_test_known_alternative():
    data = [1, 2, 3, 4, 5]
    result = one_sample_t_test(data, mu0=0, alternative="greater", alpha=0.05)
    assert result.values["statistic"] == pytest.approx(4.242640687119285)
    assert result.values["p_value"] < 0.05
    assert result.values["reject_null"] is True


def test_invalid_alpha_and_alternative():
    with pytest.raises(ValueError):
        mean_ci_t([1, 2], confidence=1)
    with pytest.raises(ValueError):
        one_sample_t_test([1, 2], mu0=1, alternative="other")
