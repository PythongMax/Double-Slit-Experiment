import random

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from src.services.particle import simulate_particles


def show_particle_animation() -> None:
    """Animate the accumulation of photon detections."""

    particle_count = 5000
    particles_per_frame = 50

    detections = simulate_particles(
        slit_separation=0.0005,
        screen_distance=1,
        wavelength=500e-9,
        screen_width=0.01,
        sample_count=1000,
        particle_count=particle_count,
    )

    points = [
        (position * 1000, random.uniform(0, 1))
        for position in detections
    ]

    fig, ax = plt.subplots(figsize=(10, 5))

    fig.patch.set_facecolor("black")
    ax.set_facecolor("black")

    ax.set_xlim(-5, 5)
    ax.set_ylim(0, 1)
    ax.axis("off")

    scatter = ax.scatter(
        [],
        [],
        s=2,
        color="white",
        alpha=0.7,
    )

    title = ax.set_title(
        "Photons detected: 0",
        color="white",
    )

    def update(frame: int):
        """Display the accumulated photon detections."""

        count = min(
            (frame + 1) * particles_per_frame,
            particle_count,
        )

        scatter.set_offsets(points[:count])

        title.set_text(
            f"Photons detected: {count}/{particle_count}"
        )

        return scatter, title

    animation = FuncAnimation(
        fig,
        update,
        frames=(
            particle_count + particles_per_frame - 1
        ) // particles_per_frame,
        interval=50,
        repeat=False,
        blit=False,
    )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    show_particle_animation()