import random

from PySide6.QtWidgets import QMessageBox

from src.gui.plot_canvas import PlotCanvas
from src.services.screen import generate_interference_pattern
from src.services.particle import simulate_particles

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTabWidget,
    QFormLayout,
    QSpinBox,
    QDoubleSpinBox,
)


class MainWindow(QMainWindow):
    """Main window of the double-slit experiment simulator."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle(
            "Double-Slit Experiment Simulator"
        )

        self.resize(1200, 750)

        self._setup_ui()

    def _setup_ui(self) -> None:
        """Create the main application layout."""

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        controls = QWidget()
        controls.setFixedWidth(280)

        controls_layout = QVBoxLayout(controls)

        controls_layout.addWidget(
            QLabel("Simulation Parameters")
        )

        form_layout = QFormLayout()

        # Wavelength
        self.wavelength_input = QSpinBox()
        self.wavelength_input.setRange(380, 750)
        self.wavelength_input.setValue(500)
        self.wavelength_input.setSuffix(" nm")

        # Slit separation
        self.slit_input = QDoubleSpinBox()
        self.slit_input.setDecimals(3)
        self.slit_input.setRange(0.01, 5)
        self.slit_input.setSingleStep(0.05)
        self.slit_input.setValue(0.5)
        self.slit_input.setSuffix(" mm")

        # Screen distance
        self.distance_input = QDoubleSpinBox()
        self.distance_input.setRange(0.1, 10)
        self.distance_input.setSingleStep(0.1)
        self.distance_input.setValue(1)
        self.distance_input.setSuffix(" m")

        # Screen width
        self.width_input = QDoubleSpinBox()
        self.width_input.setRange(1, 100)
        self.width_input.setValue(10)
        self.width_input.setSuffix(" mm")

        # Sample count
        self.samples_input = QSpinBox()
        self.samples_input.setRange(100, 10000)
        self.samples_input.setSingleStep(100)
        self.samples_input.setValue(1000)

        # Photon count
        self.photons_input = QSpinBox()
        self.photons_input.setRange(1, 100000)
        self.photons_input.setSingleStep(100)
        self.photons_input.setValue(5000)

        form_layout.addRow(
            "Wavelength:", self.wavelength_input
        )
        form_layout.addRow(
            "Slit separation:", self.slit_input
        )
        form_layout.addRow(
            "Screen distance:", self.distance_input
        )
        form_layout.addRow(
            "Screen width:", self.width_input
        )
        form_layout.addRow(
            "Samples:", self.samples_input
        )
        form_layout.addRow(
            "Photons:", self.photons_input
        )

        controls_layout.addLayout(form_layout)

        self.run_button = QPushButton("Run Simulation")
        self.reset_button = QPushButton("Reset Parameters")

        controls_layout.addWidget(self.run_button)
        controls_layout.addWidget(self.reset_button)

        controls_layout.addStretch()

        self.tabs = QTabWidget()

        self.wave_canvas = PlotCanvas()
        self.screen_canvas = PlotCanvas()
        self.particle_canvas = PlotCanvas()

        self.tabs.addTab(
            self.wave_canvas, "Wave Intensity"
        )

        self.tabs.addTab(
            self.screen_canvas, "Detection Screen"
        )

        self.tabs.addTab(
            self.particle_canvas, "Particle Simulation"
        )

        main_layout.addWidget(controls)
        main_layout.addWidget(self.tabs, 1)

        self.run_button.clicked.connect(
            self._run_simulation
        )

        self.reset_button.clicked.connect(
            self._reset_parameters
        )

    def _get_parameters(self) -> dict:
        """Retrieve simulation parameters in SI units."""

        return {
            "wavelength":
                self.wavelength_input.value() * 1e-9,

            "slit_separation":
                self.slit_input.value() * 1e-3,

            "screen_distance":
                self.distance_input.value(),

            "screen_width":
                self.width_input.value() * 1e-3,

            "sample_count":
                self.samples_input.value(),

            "particle_count":
                self.photons_input.value(),
        }

    def _run_simulation(self) -> None:
        """Calculate and display the simulation results."""

        parameters = self._get_parameters()

        particle_count = parameters.pop("particle_count")

        try:
            positions, intensities = generate_interference_pattern(
                **parameters
            )

            detections = simulate_particles(
                **parameters,
                particle_count=particle_count,
            )

            self._draw_wave(positions, intensities)
            self._draw_screen(positions, intensities)
            self._draw_particles(
                detections,
                parameters["screen_width"],
            )   

        except (TypeError, ValueError, ArithmeticError) as error:
            QMessageBox.warning(
                self,
                "Simulation Error",
                str(error),
            )

    def _reset_parameters(self) -> None:
        """Restore the default simulation parameters."""

        self.wavelength_input.setValue(500)
        self.slit_input.setValue(0.5)
        self.distance_input.setValue(1)
        self.width_input.setValue(10)
        self.samples_input.setValue(1000)
        self.photons_input.setValue(5000)

    def _draw_wave(
        self,
        positions: list[float],
        intensities: list[float],
        ) -> None:
        """Display the interference intensity graph."""

        self.wave_canvas.clear()

        positions_mm = [
            position * 1000 for position in positions
        ]

        ax = self.wave_canvas.axes

        ax.plot(
            positions_mm,
            intensities,
            color="royalblue",
        )

        ax.set_title("Double-Slit Interference Pattern")
        ax.set_xlabel("Screen position (mm)")
        ax.set_ylabel("Relative intensity")
        ax.set_ylim(0, 4.2)
        ax.grid(alpha=0.3)

        self.wave_canvas.refresh()

    def _draw_screen(
        self,
        positions: list[float],
        intensities: list[float],
        ) -> None:
        """Display the bright and dark interference fringes."""

        self.screen_canvas.clear()

        normalized = [
            intensity / 4 for intensity in intensities
        ]

        screen_image = [
            normalized.copy() for _ in range(100)
        ]

        ax = self.screen_canvas.axes

        ax.imshow(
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

        ax.set_title("Detection Screen")
        ax.set_xlabel("Screen position (mm)")
        ax.set_yticks([])

        self.screen_canvas.refresh()

        def _draw_particles(
            self,
            detections: list[float],
            screen_width: float,
            ) -> None:
            """Display individual photon detections."""

            self.particle_canvas.clear()

            x_positions = [
                position * 1000 for position in detections
            ]

            y_positions = [
            random.uniform(0, 1)
                for _ in detections
            ]

            half_width = screen_width * 1000 / 2

            ax = self.particle_canvas.axes

            ax.set_facecolor("black")

            ax.scatter(
                x_positions,
                y_positions,
                s=1,
                color="white",
                alpha=0.7,
            )

            ax.set_xlim(-half_width, half_width)
            ax.set_ylim(0, 1)

            ax.set_title(
                f"Photon detections: {len(detections)}"
            )

            ax.set_xlabel("Screen position (mm)")
            ax.set_yticks([])

            self.particle_canvas.refresh()