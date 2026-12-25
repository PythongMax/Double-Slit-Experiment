import random

import pytest

from src.services import particle
from src.services.screen import generate_interference_pattern


def test_simulation_pipeline(monkeypatch):
    positions, intensities = generate_interference_pattern(
        slit_separation=0.0005,
        screen_distance=1,
        wavelength=500e-9,
        screen_width=0.004,
        sample_count=9,
    )

    # Verify the interference pattern.
    assert len(positions) == 9

    assert intensities == pytest.approx(
        [4, 0, 4, 0, 4, 0, 4, 0, 4],
        abs=1e-8,
    )

    # Make the random sampling reproducible.
    monkeypatch.setattr(
        particle.random,
        "choices",
        random.Random(42).choices,
    )

    detections = particle.sample_detections(
        positions,
        intensities,
        5000,
    )

    assert len(detections) == 5000

    assert all(
        position in positions
        for position in detections
    )

    # Verify that photons predominantly reach bright fringes.
    bright_positions = positions[::2]

    bright_detections = sum(
        position in bright_positions
        for position in detections
    )

    assert bright_detections / len(detections) >= 0.99