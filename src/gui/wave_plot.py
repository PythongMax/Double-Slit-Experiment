import matplotlib.pyplot as plt

from src.services.screen import generate_interference_pattern


def show_wave_plot() -> None:
    """Display the double-slit interference intensity pattern."""

    positions, intensities = generate_interference_pattern(
        slit_separation=0.0005,
        screen_distance=1,
        wavelength=500e-9,
        screen_width=0.01,
        sample_count=1000,
    )

    positions_mm = [position * 1000 for position in positions]

    plt.figure(figsize=(10, 5))

    plt.plot(positions_mm, intensities, color="royalblue")

    plt.title("Double-Slit Interference Pattern")
    plt.xlabel("Screen position (mm)")
    plt.ylabel("Relative intensity")
    plt.ylim(0, 4.2)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    show_wave_plot()