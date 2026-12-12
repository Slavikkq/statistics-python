import pytest

from statsteps import covariance_correlation, linear_regression


def test_covariance_correlation():
    result = covariance_correlation([1, 2, 3], [2, 4, 6])
    assert result.values["covariance"] == pytest.approx(2.0)
    assert result.values["correlation"] == pytest.approx(1.0)


def test_linear_regression():
    result = linear_regression([1, 2, 3], [2, 4, 6])
    assert result.values["intercept"] == pytest.approx(0.0)
    assert result.values["slope"] == pytest.approx(2.0)
    assert result.values["r_squared"] == pytest.approx(1.0)
    assert result.values["fitted_values"] == pytest.approx([2.0, 4.0, 6.0])


def test_relationship_validation():
    with pytest.raises(ValueError):
        covariance_correlation([1, 1], [2, 3])
    with pytest.raises(ValueError):
        linear_regression([1, 1], [2, 3])
