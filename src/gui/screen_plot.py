import matplotlib.pyplot as plt

from src.services.screen import generate_interference_pattern


def show_screen_plot() -> None:
    """Display the bright and dark fringes of the interference pattern."""

    positions, intensities = generate_interference_pattern(
        slit_separation=0.001,
        screen_distance=2,
        wavelength=700e-9,
        screen_width=0.01,
        sample_count=1000,
    )

    normalized_intensities = [
        intensity / 4 for intensity in intensities
    ]

    screen_image = [
        normalized_intensities.copy()
        for _ in range(200)
    ]

    plt.figure(figsize=(10, 4))

    plt.imshow(
        screen_image,
        cmap="gray",
        aspect="auto",
        vmin=0,
        vmax=1,
        extent=[
            positions[0] * 1000,
            positions[-1] * 1000,
            0,
            1,
        ],
    )

    plt.title("Double-Slit Detection Screen")
    plt.xlabel("Screen position (mm)")
    plt.yticks([])
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    show_screen_plot()