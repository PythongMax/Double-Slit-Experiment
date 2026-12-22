import random

from src.maths_framework.probability import normalize_weights
from src.services.screen import generate_interference_pattern


def simulate_particles(
    slit_separation: float,
    screen_distance: float,
    wavelength: float,
    screen_width: float,
    sample_count: int,
    particle_count: int,
) -> list[float]:
    """Simulate photon detection positions on the screen."""

    if isinstance(particle_count, bool) or not isinstance(
        particle_count, int
    ):
        raise TypeError("Particle count must be an integer")

    if not 1 <= particle_count <= 100000:
        raise ValueError(
            "Particle count must be between 1 and 100000"
        )

    positions, intensities = generate_interference_pattern(
        slit_separation,
        screen_distance,
        wavelength,
        screen_width,
        sample_count,
    )

    probabilities = normalize_weights(intensities)

    detections = random.choices(
        positions,
        weights=probabilities,
        k=particle_count,
    )

    return detections