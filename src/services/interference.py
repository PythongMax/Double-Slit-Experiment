import math

from src.maths_framework.complex_number import ComplexNumber

def _validate_number(value:object, name:str) -> None:
    """Validate that a value is a finite real number.

    Args:
        value: The value to validate.
        name: The name of the parameter being validated.

    Raises:
        TypeError: If the value is not an integer or float,
            or if it is a Boolean.
        ValueError: If the value is infinite or NaN.
    """
    if isinstance(value,bool) or not isinstance(value,(int,float)):
        raise TypeError(f"{name} must be a number")
    
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{name} must be finite")

def calculate_wave(amplitude: float, phase: float) -> ComplexNumber:
    """Calculate the complex amplitude of a wave.
    
        Args:
            amplitude: Non-negative amplitude of the wave.
            phase: Phase of the wave in radians.
    
        Returns:
            ComplexNumber: The complex representation of the wave.
    
        Raises:
            TypeError: If an argument is not a valid numerical type.
            ValueError: If an argument is not finite or the amplitude
                is negative.
        """
    
    _validate_number(amplitude, "Amplitude")
    _validate_number(phase, "Phase")
    
    if amplitude < 0:
        raise ValueError("Amplitude must be non-negative")
    
    real = amplitude * math.cos(phase)
    imaginary = amplitude * math.sin(phase)

    return ComplexNumber(real,imaginary)

def calculate_intensity(wave1:ComplexNumber,wave2:ComplexNumber) ->float:
    """Calculate the intensity using 2 waves.

    Args:
        wave1: Amplitude of the first wave
        wave2: Amplitude of the second wave
    Returns:
        float: The squared magnitude of the combined waves.

    Raises:
        TypeError: If either wave is not a ComplexNumber.
        ValueError: If the combined complex amplitude is not finite.
    """
    if not isinstance (wave1,ComplexNumber) or not isinstance(wave2,ComplexNumber): #De Morgan's Law
        raise TypeError("Both waves must be ComplexNumber objects")

    result = wave1.add(wave2)
    magnitude = result.magnitude()
    return magnitude**2

def calculate_interference(amplitude1:float,phase1:float,amplitude2:float,phase2:float) ->float:
    """Calculate interference intensity from two waves.

    Args:
        amplitude1: Non-negative amplitude of the first wave.
        phase1: Phase of the first wave in radians.
        amplitude2: Non-negative amplitude of the second wave.
        phase2: Phase of the second wave in radians.

    Returns:
        float: The resulting relative interference intensity.

    Raises:
        TypeError: If an argument is not a valid numerical type.
        ValueError: If an argument is not finite, an amplitude
            is negative, or the combined amplitude is not finite.
    """
    w1 = calculate_wave(amplitude1,phase1)
    w2 = calculate_wave(amplitude2,phase2)
    return calculate_intensity(w1,w2)


