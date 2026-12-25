import pytest

from src.maths_framework.probability import normalize_weights


@pytest.mark.parametrize(
    "weights, expected",
    [
        ([4, 0, 4, 0], [0.5, 0, 0.5, 0]),
        ([1, 1, 1, 1], [0.25, 0.25, 0.25, 0.25]),
        ([1, 3], [0.25, 0.75]),
        ([5], [1.0]),
        ([1e308, 1e308], [0.5, 0.5]),
    ],
)
def test_normalize_weights(weights, expected):
    result = normalize_weights(weights)

    assert result == pytest.approx(expected)
    assert sum(result) == pytest.approx(1.0)


@pytest.mark.parametrize(
    "weights, error",
    [
        (None, TypeError),
        ((1, 2), TypeError),
        ([], ValueError),
        ([-1, 2], ValueError),
        ([0, 0], ValueError),
        ([True, 2], TypeError),
        (["hello", 2], TypeError),
        ([float("inf"), 2], ValueError),
        ([float("nan"), 2], ValueError),
    ],
)
def test_normalize_weights_invalid(weights, error):
    with pytest.raises(error):
        normalize_weights(weights)