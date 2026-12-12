import pytest

from statsteps import descriptive_stats


def test_descriptive_known_values():
    result = descriptive_stats([1, 2, 2, 4])
    assert result.values["count"] == 4
    assert result.values["mean"] == pytest.approx(2.25)
    assert result.values["median"] == pytest.approx(2.0)
    assert result.values["modes"] == [2.0]
    assert result.values["q1"] == pytest.approx(1.75)
    assert result.values["q3"] == pytest.approx(2.5)
    assert result.values["variance"] == pytest.approx(1.5833333333333333)
    assert len(result.steps) == 10


@pytest.mark.parametrize("bad", [[], [1, float("nan")], [1, float("inf")]])
def test_invalid_descriptive_input(bad):
    with pytest.raises((ValueError, TypeError)):
        descriptive_stats(bad)
