import math
from src.maths_framework.validation import(
    validate_number,
    validate_positive_number,
    validate_sample_count,
)
from src.services.interference import calculate_interference

def calculate_path_difference(
    slit_separation: float,
    screen_distance: float,
    screen_position: float,
) -> float:
    """Calculate the path difference between two waves reaching the screen.

Args:
    slit_separation: Distance between the two slits in metres.
    screen_distance: Distance from the slits to the screen in metres.
    screen_position: Position relative to the screen centre in metres.

Returns:
    float: Signed path difference in metres.

Raises:
    TypeError: If an argument is not a valid numerical type.
    ValueError: If an argument is not finite or a required
        positive parameter is zero or negative.
"""

    validate_positive_number(slit_separation,"Slit_Separation")
    validate_positive_number(screen_distance, "Screen_Distance")
    validate_number(screen_position, "Screen_position")

    r1 = math.sqrt(screen_distance**2 + (screen_position - (slit_separation / 2))**2 ) 
    r2 = math.sqrt(screen_distance**2 + (screen_position + (slit_separation / 2))**2 ) 
    path_difference = 2 * screen_position * slit_separation / (r1 + r2)
    return path_difference


def calculate_phase_difference(
    path_difference: float,
    wavelength: float,
) -> float:
    """Calculate the phase difference between two waves.

Args:
    path_difference: Signed path difference in metres.
    wavelength: Wavelength of the light in metres.

Returns:
    float: Phase difference in radians.

Raises:
    TypeError: If an argument is not a valid numerical type.
    ValueError: If an argument is not finite or the wavelength
        is zero or negative.
"""
    validate_number(path_difference, "Path_Difference")
    validate_positive_number(wavelength, "Wavelength")
    phase_difference = (2* math.pi* path_difference)/ wavelength
    return phase_difference

def calculate_screen_intensity(
    slit_separation: float,
    screen_distance: float,
    screen_position: float,
    wavelength: float,
) -> float:
    """Calculate the relative light intensity at a screen position.

Args:
    slit_separation: Distance between the slits in metres.
    screen_distance: Distance to the screen in metres.
    screen_position: Position relative to the screen centre in metres.
    wavelength: Wavelength of light in metres.

Returns:
    float: Relative intensity, theoretically between 0 and 4.

Raises:
    TypeError: If an argument has an invalid type.
    ValueError: If a physical parameter is invalid.
"""

    path_difference = calculate_path_difference(slit_separation, screen_distance, screen_position,)
    phase_difference = calculate_phase_difference(path_difference,wavelength)
    intensity = calculate_interference(1, 0, 1, phase_difference)
    return intensity

def generate_screen_positions(screen_width: float, sample_count: int,) -> list[float]:
    """Generate equally spaced positions across the detection screen.

Args:
    screen_width: Total width of the screen in metres.
    sample_count: Number of positions to generate.

Returns:
    list[float]: Screen positions including both endpoints.

Raises:
    TypeError: If an argument has an invalid type.
    ValueError: If the screen width or sample count is invalid.
"""
    validate_positive_number(screen_width,"Screen_Width")
    validate_sample_count(sample_count)

    positions = []
    step = screen_width / (sample_count - 1)

    for i in range(sample_count):
        position = -(screen_width/2) + i*step
        positions.append(position)

    return positions

def generate_interference_pattern(
    slit_separation: float,
    screen_distance: float,
    wavelength: float,
    screen_width: float,
    sample_count: int,
) -> tuple[list[float], list[float]]:
    """Generate the interference intensity distribution.

Args:
    slit_separation: Distance between the slits in metres.
    screen_distance: Distance to the screen in metres.
    wavelength: Wavelength of light in metres.
    screen_width: Width of the screen in metres.
    sample_count: Number of sampled screen positions.

Returns:
    tuple[list[float], list[float]]:
        Screen positions and their corresponding intensities.

Raises:
    TypeError: If an argument has an invalid type.
    ValueError: If an experimental parameter is invalid.
"""

    positions = generate_screen_positions(
        screen_width, sample_count
    )

    intensities = []

    for position in positions:
        intensity = calculate_screen_intensity(
            slit_separation,
            screen_distance,
            position,
            wavelength
        )
        intensities.append(intensity)

    return positions, intensities

    


        