import random

from src.maths_framework.probability import normalize_weights
from src.maths_framework.validation import validate_number
from src.services.screen import generate_interference_pattern


def sample_detections(
    positions: list[float],
    intensities: list[float],
    particle_count: int,
) -> list[float]:
    """Sample photons from an existing intensity distribution."""

    if isinstance(particle_count, bool) or not isinstance(
        particle_count, int
    ):
        raise TypeError("Particle count must be an integer")

    if not 1 <= particle_count <= 100000:
        raise ValueError(
            "Particle count must be between 1 and 100000"
        )

    if not isinstance(positions, list) or not isinstance(
        intensities, list
    ):
        raise TypeError("Positions and intensities must be lists")

    if len(positions) != len(intensities):
        raise ValueError(
            "Positions and intensities must have equal lengths"
        )

    for position in positions:
        validate_number(position, "Position")

    probabilities = normalize_weights(intensities)

    return random.choices(
        positions,
        weights=probabilities,
        k=particle_count,
    )


def simulate_particles(
    slit_separation: float,
    screen_distance: float,
    wavelength: float,
    screen_width: float,
    sample_count: int,
    particle_count: int,
) -> list[float]:
    """Simulate photon detections using physical parameters."""

    positions, intensities = generate_interference_pattern(
        slit_separation,
        screen_distance,
        wavelength,
        screen_width,
        sample_count,
    )

    return sample_detections(
        positions,
        intensities,
        particle_count,
    )