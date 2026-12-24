import pytest

from src.maths_framework.validation import ( 
    validate_positive_number,
    validate_number,
    validate_sample_count,
)
@pytest.mark.parametrize(
    "value",
    [
        0,
        5,
        -5,
        2.5,
        -2.5,
        0.0005,
    ],
)
def test_validate_number_valid(value):
    assert validate_number(value, "Value") is None


@pytest.mark.parametrize(
    "value",
    [
        True,
        False,
        "hello",
        None,
        [],
    ],
)
def test_validate_number_invalid_type(value):
    with pytest.raises(TypeError, match="Value must be a number"):
        validate_number(value, "Value")


@pytest.mark.parametrize(
    "value",
    [
        float("inf"),
        float("-inf"),
        float("nan"),
    ],
)
def test_validate_number_non_finite(value):
    with pytest.raises(ValueError, match="Value must be finite"):
        validate_number(value, "Value")

@pytest.mark.parametrize(
    "value",
    [
        5,
        2.5,
        0.0005,
    ],
)


def test_validate_positive_number_valid(value):
    assert validate_positive_number(value, "Value") is None


@pytest.mark.parametrize(
    "value",
    [
         0,
        -0.5,
        -3,
        -0.003,
    ],
)
def test_validate_positive_number_invalid(value):
    with pytest.raises(ValueError, match="Value must be positive"):
            validate_positive_number(value, "Value")

@pytest.mark.parametrize(
    "value",
    [2, 3, 1000],
)

def test_validate_sample_count_valid(value):
    assert validate_sample_count(value) is None

@pytest.mark.parametrize(
    "value",
    [1, 0, -5],
)
def test_validate_sample_count_invalid_value(value):
    with pytest.raises(ValueError, match="Sample count must be at least 2"):
        validate_sample_count(value)

@pytest.mark.parametrize(
    "value",
    [True, False, 2.5, 2.0, "100", None],
)

def test_validate_sample_count_invalid_type(value):
    with pytest.raises(TypeError,match="Sample count must be an integer"):
        validate_sample_count(value)

def test_validate_sample_count_above_limit():
    with pytest.raises(
        ValueError,
        match="Sample count must not exceed 10000",
    ):
        validate_sample_count(10001)