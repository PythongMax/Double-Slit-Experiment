import pytest

from src.services.particle import (
    sample_detections,
    simulate_particles,
)


@pytest.mark.parametrize("count", [1, 100, 5000, 100000])
def test_sample_detections_count(count):
    detections = sample_detections(
        [0.25],
        [1],
        count,
    )

    assert len(detections) == count
    assert all(position == 0.25 for position in detections)


def test_zero_probability():
    detections = sample_detections(
        [-1, 0, 1],
        [0, 4, 0],
        1000,
    )

    assert all(position == 0 for position in detections)


def test_valid_detection_positions():
    positions = [-0.001, 0, 0.001]

    detections = sample_detections(
        positions,
        [1, 4, 1],
        1000,
    )

    assert all(position in positions for position in detections)


@pytest.mark.parametrize(
    "count, error",
    [
        (0, ValueError),
        (-1, ValueError),
        (100001, ValueError),
        (True, TypeError),
        (2.5, TypeError),
        ("100", TypeError),
        (None, TypeError),
    ],
)
def test_invalid_particle_count(count, error):
    with pytest.raises(error):
        sample_detections([0, 1], [1, 1], count)


@pytest.mark.parametrize(
    "positions, intensities, error",
    [
        (None, [1], TypeError),
        ([0], None, TypeError),
        ([0, 1], [1], ValueError),
        ([], [], ValueError),
        ([0, 1], [0, 0], ValueError),
        (["hello"], [1], TypeError),
        ([float("nan")], [1], ValueError),
        ([0], [-1], ValueError),
    ],
)
def test_invalid_detection_inputs(
    positions, intensities, error
):
    with pytest.raises(error):
        sample_detections(positions, intensities, 100)


def test_simulate_particles():
    detections = simulate_particles(
        slit_separation=0.0005,
        screen_distance=1,
        wavelength=500e-9,
        screen_width=0.01,
        sample_count=1000,
        particle_count=5000,
    )

    assert len(detections) == 5000

    assert all(
        -0.005 <= position <= 0.005
        for position in detections
    )