import math
import pytest

from src.services.screen import (
    calculate_path_difference,
    calculate_phase_difference,
    calculate_screen_intensity,
    generate_screen_positions,
    generate_interference_pattern,
)
@pytest.mark.parametrize(
    "slit_separation, screen_distance, screen_position, expected",
    [
        (0.002, 1, 0, 0),
        (0.002, 1, 0.01, 0.00002),
        (0.002, 1, -0.01, -0.00002),
        (0.0005, 1, 0, 0),
    ],
)
def test_calculate_path_difference(
    slit_separation, screen_distance, screen_position, expected
):
    result = calculate_path_difference(
        slit_separation,
        screen_distance,
        screen_position,
    )

    assert result == pytest.approx(expected, rel=1e-4)

@pytest.mark.parametrize(
    "path_difference, wavelength, expected",
    [
        (0,500e-9,0),
        (125e-9,500e-9,math.pi/2),
        (250e-9	,500e-9	,math.pi),
        (500e-9,	500e-9, 2 * math.pi),
        (-250e-9,	500e-9,	-math.pi),
    ],
)
def test_calculate_phase_difference(
    path_difference, wavelength, expected ):

    result = calculate_phase_difference(
        path_difference,
        wavelength,
    )
    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "slit_separation, screen_distance, screen_position, wavelength, expected",
    [
        (0.0005, 1, 0, 500e-9, 4),
        (0.0005, 1, 0.0005, 500e-9, 0),
        (0.0005, 1, 0.001, 500e-9, 4),
        (0.0005, 1, -0.0005, 500e-9, 0),
        (0.0005, 1, -0.001, 500e-9, 4),
    ],
)
def test_calculate_screen_intensity(
    slit_separation,
    screen_distance,
    screen_position,
    wavelength,
    expected,
):
    result = calculate_screen_intensity(
        slit_separation,
        screen_distance,
        screen_position,
        wavelength,
        )

    assert result == pytest.approx(expected, abs=1e-8)

@pytest.mark.parametrize(
    "screen_width, sample_count, expected",
    [
        (10, 5, [-5, -2.5, 0, 2.5, 5]),
        (4, 3, [-2, 0, 2]),
        (2, 2, [-1, 1]),
        (6, 4, [-3, -1, 1, 3]),
        (0.004, 5, [-0.002, -0.001, 0, 0.001, 0.002]),
    ],
)
def test_generate_screen_positions(
    screen_width, sample_count, expected
):
    result = generate_screen_positions(
        screen_width,
        sample_count,
    )

    assert result == pytest.approx(expected)

def test_generate_interference_pattern():
    positions, intensities = generate_interference_pattern(
        0.0005,
        1,
        500e-9,
        0.004,
        9,
    )

    expected_positions = [
        -0.002,
        -0.0015,
        -0.001,
        -0.0005,
        0,
        0.0005,
        0.001,
        0.0015,
        0.002,
    ]

    expected_intensities = [
        4, 0, 4, 0, 4, 0, 4, 0, 4
    ]

    assert positions == pytest.approx(expected_positions)
    assert intensities == pytest.approx(
        expected_intensities, abs=1e-8
    )


def test_interference_pattern_symmetry():
    positions, intensities = generate_interference_pattern(
        0.0005,
        1,
        500e-9,
        0.004,
        101,
    )

    assert intensities == pytest.approx(
        intensities[::-1], abs=1e-8
    )


def test_interference_pattern_length():
    positions, intensities = generate_interference_pattern(
        0.0005,
        1,
        500e-9,
        0.004,
        100,
    )

    assert len(positions) == 100
    assert len(intensities) == 100


def test_interference_pattern_intensity_range():
    positions, intensities = generate_interference_pattern(
        0.0005,
        1,
        500e-9,
        0.004,
        101,
    )

    for intensity in intensities:
        assert 0 <= intensity <= 4 + 1e-8


@pytest.mark.parametrize(
    "slit_separation, screen_distance, screen_position, error",
    [
        (0, 1, 0, ValueError),
        (-1, 1, 0, ValueError),
        (0.0005, 0, 0, ValueError),
        (0.0005, -1, 0, ValueError),
        ("hello", 1, 0, TypeError),
        (0.0005, None, 0, TypeError),
        (0.0005, 1, "hello", TypeError),
        (float("inf"), 1, 0, ValueError),
        (0.0005, float("inf"), 0, ValueError),
        (0.0005, 1, float("nan"), ValueError),
    ],
)
def test_calculate_path_difference_invalid(
    slit_separation,
    screen_distance,
    screen_position,
    error,
):
    with pytest.raises(error):
        calculate_path_difference(
            slit_separation,
            screen_distance,
            screen_position,
        )



@pytest.mark.parametrize(
    "path_difference, wavelength, error",
    [
        (0, 0, ValueError),
        (0, -500e-9, ValueError),
        ("hello", 500e-9, TypeError),
        (0, "hello", TypeError),
        (float("nan"), 500e-9, ValueError),
        (0, float("inf"), ValueError),
    ],
)
def test_calculate_phase_difference_invalid(
    path_difference, wavelength, error
):
    with pytest.raises(error):
        calculate_phase_difference(
            path_difference,
            wavelength,
        )
@pytest.mark.parametrize(
    "slit_separation, screen_distance, screen_position, wavelength, error",
    [
        (0, 1, 0, 500e-9, ValueError),
        (0.0005, 0, 0, 500e-9, ValueError),
        (0.0005, 1, 0, 0, ValueError),
        (0.0005, 1, None, 500e-9, TypeError),
        (0.0005, 1, 0, "hello", TypeError),
    ],
)

def test_calculate_screen_intensity_invalid(
    slit_separation,
    screen_distance,
    screen_position,
    wavelength,
    error,
):
    with pytest.raises(error):
        calculate_screen_intensity(
            slit_separation,
            screen_distance,
            screen_position,
            wavelength,
        )

@pytest.mark.parametrize(
    "screen_width, sample_count, error",
    [
        (0, 5, ValueError),
        (-1, 5, ValueError),
        (10, 0, ValueError),
        (10, 1, ValueError),
        (10, -5, ValueError),
        (10, 2.5, TypeError),
        (10, True, TypeError),
        ("hello", 5, TypeError),
        (float("inf"), 5, ValueError),
        (10, None, TypeError),
    ],
)
def test_generate_screen_positions_invalid(
    screen_width, sample_count, error
):
    with pytest.raises(error):
        generate_screen_positions(
            screen_width,
            sample_count,
        )

@pytest.mark.parametrize(
    "slit_separation, screen_distance, wavelength, screen_width, sample_count, error",
    [
        (0, 1, 500e-9, 0.004, 9, ValueError),
        (0.0005, 0, 500e-9, 0.004, 9, ValueError),
        (0.0005, 1, 0, 0.004, 9, ValueError),
        (0.0005, 1, 500e-9, 0, 9, ValueError),
        (0.0005, 1, 500e-9, 0.004, 1, ValueError),
        (0.0005, 1, 500e-9, 0.004, True, TypeError),
    ],
)
def test_generate_interference_pattern_invalid(
    slit_separation,
    screen_distance,
    wavelength,
    screen_width,
    sample_count,
    error,
):
    with pytest.raises(error):
        generate_interference_pattern(
            slit_separation,
            screen_distance,
            wavelength,
            screen_width,
            sample_count,
        )