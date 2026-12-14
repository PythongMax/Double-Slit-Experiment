import math

import pytest

from src.maths_framework.complex_number import ComplexNumber
from src.services.interference import (
    calculate_wave,
    calculate_intensity,
    calculate_interference,
)

@pytest.mark.parametrize(
    "amplitude, phase, expected_real, expected_imaginary",
    [
        (1, 0, 1, 0),
        (1, math.pi / 2, 0, 1),
        (1, math.pi, -1, 0),
        (2, 0, 2, 0),
        (0, math.pi, 0, 0),
        (1, -math.pi / 2, 0, -1),
    ],
)

def test_calculate_wave(amplitude, phase, expected_real, expected_imaginary):
    result = calculate_wave(amplitude,phase)

    assert result.real == pytest.approx(expected_real)
    assert result.imaginary == pytest.approx(expected_imaginary)

@pytest.mark.parametrize(
    "wave1, wave2, expected",
    [
        (ComplexNumber(1, 0), ComplexNumber(1, 0), 4),
        (ComplexNumber(0, 0), ComplexNumber(0, 0), 0),
        (ComplexNumber(0, 1), ComplexNumber(0, 1), 4),
        (ComplexNumber(1, 0), ComplexNumber(0, 1), 2),
        (ComplexNumber(1, 0), ComplexNumber(-1, 0), 0),
        (ComplexNumber(2, 0), ComplexNumber(1, 0), 9),
    ],
)
def test_calculate_intensity(wave1, wave2, expected):
    result = calculate_intensity(wave1,wave2)

    assert result == pytest.approx(expected)

@pytest.mark.parametrize(
    "amplitude1, phase1, amplitude2, phase2, expected",
    [
        (1, 0, 1, 0, 4),
        (1, 0, 1, math.pi,0),
        (1, 0, 1, math.pi/2, 2),
        (2, 0, 2, 0, 16),
        (2, 0, 1, math.pi, 1),
    ],
)
def test_calculate_interference(
    amplitude1, phase1, amplitude2, phase2, expected
):
    result = calculate_interference(amplitude1, phase1, amplitude2, phase2)

    assert result == pytest.approx(expected)

@pytest.mark.parametrize(
    "amplitude, phase, message",
    [
        ("hello", 0, "Amplitude must be a number"),
        (True, 0, "Amplitude must be a number"),
        (1, "hello", "Phase must be a number"),
        (1, False, "Phase must be a number"),
    ],
)
def test_calculate_wave_invalid_type(amplitude, phase, message):
    with pytest.raises(TypeError, match=message):
        calculate_wave(amplitude, phase)

@pytest.mark.parametrize(
    "amplitude, phase, message",
    [
        (float("inf"), 0, "Amplitude must be finite"),
        (float("nan"), 0, "Amplitude must be finite"),
        (0, float("inf"), "Phase must be finite"),
        (0, float("nan"), "Phase must be finite"),
        (-1, 0, "Amplitude must be non-negative")
    ],
)
def test_calculate_wave_invalid_value(amplitude, phase, message):
    with pytest.raises(ValueError, match=message):
        calculate_wave(amplitude, phase)

@pytest.mark.parametrize(
    "wave1, wave2, message",
    [
        (ComplexNumber(1, 0), 5, "Both waves must be ComplexNumber objects"),
        ("hello", ComplexNumber(0, 1), "Both waves must be ComplexNumber objects"),
        (None, None, "Both waves must be ComplexNumber objects"),
        (ComplexNumber(0, 1), True, "Both waves must be ComplexNumber objects"),
        
    ],
)
def test_calculate_intesity_invalid_type(wave1, wave2, message):
    with pytest.raises(TypeError, match=message):
        calculate_intensity(wave1, wave2)
