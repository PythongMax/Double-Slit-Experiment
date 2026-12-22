import random
import matplotlib.pyplot as plt

from src.services.particle import simulate_particles


def show_particle_plot() -> None:
    """Display simulated photon detections on the screen."""

    detections = simulate_particles(
        slit_separation=0.0005,
        screen_distance=1,
        wavelength=500e-9,
        screen_width=0.01,
        sample_count=1000,
        particle_count=5000,
    )

    x_positions = [
        position * 1000 for position in detections
    ]

    y_positions = [
        random.uniform(0, 1)
        for _ in detections
    ]

    plt.figure(figsize=(10, 5), facecolor="black")

    plt.scatter(
        x_positions,
        y_positions,
        s=1,
        color="white",
        alpha=0.7,
    )

    plt.gca().set_facecolor("black")
    plt.xlim(-5, 5)
    plt.ylim(0, 1)
    plt.axis("off")

    plt.title(
        "Photon Detection Pattern",
        color="white",
    )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    show_particle_plot()