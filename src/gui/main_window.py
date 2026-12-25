import random

from PySide6.QtWidgets import QMessageBox

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QSlider
from PySide6.QtCore import Qt

from src.gui.plot_canvas import PlotCanvas
from src.services.screen import generate_interference_pattern
from src.services.particle import sample_detections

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
            "Double-Slit Explorer | Quantum Physics Simulator"
        )
        
        self.resize(1350, 850)
        self.setMinimumSize(1000, 750)

        self._particle_points = []
        self._displayed_count = 0
        self._particle_scatter = None

        self._animation_timer = QTimer(self)
        self._animation_timer.setInterval(50)

        self._animation_timer.timeout.connect(
            self._update_animation
        )

        self._setup_ui()

        self.statusBar().showMessage(
            "Ready | Double-Slit Explorer v1.0"
        )

    def _setup_ui(self) -> None:
        """Create the main application layout."""

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        controls = QWidget()
        controls.setFixedWidth(320)

        controls_layout = QVBoxLayout(controls)

        controls_layout.setSpacing(10)
        controls_layout.setContentsMargins(12, 12, 12, 12)

        parameters_title = QLabel("EXPERIMENT PARAMETERS")
        parameters_title.setObjectName("sectionTitle")

        controls_layout.addWidget(parameters_title)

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
        self.run_button.setObjectName("primaryButton")
        self.reset_button = QPushButton("Reset Parameters")

        controls_layout.addWidget(self.run_button)
        controls_layout.addWidget(self.reset_button)

        animation_title = QLabel("PARTICLE ANIMATION")
        animation_title.setObjectName("sectionTitle")

        controls_layout.addWidget(animation_title)

        self.start_button = QPushButton("Start / Resume")
        self.pause_button = QPushButton("Pause")
        self.restart_button = QPushButton("Restart")

        controls_layout.addWidget(self.start_button)
        controls_layout.addWidget(self.pause_button)
        controls_layout.addWidget(self.restart_button)

        self.speed_label = QLabel("Speed: 50 photons/frame")

        self.speed_slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.speed_slider.setRange(10, 500)
        self.speed_slider.setValue(50)
        self.speed_slider.setSingleStep(10)

        controls_layout.addWidget(self.speed_label)
        controls_layout.addWidget(self.speed_slider)

        self.photon_counter = QLabel("Photons: 0 / 0")
        controls_layout.addWidget(self.photon_counter)

        self.start_button.clicked.connect(
            self._start_animation
        )

        self.pause_button.clicked.connect(
            self._pause_animation
        )

        self.restart_button.clicked.connect(
            self._restart_animation
        )

        self.speed_slider.valueChanged.connect(
            self._update_speed_label
        )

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

            detections = sample_detections(
                positions,
                intensities,
                particle_count,
            )

            self._draw_wave(positions, intensities)
            self._draw_screen(positions, intensities)
            self._draw_particles(
                detections,
                parameters["screen_width"],
            )
            self.statusBar().showMessage(
                "Simulation generated successfully"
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
            color="#60a5fa",
            linewidth=1.8,
        )

        ax.set_title("Double-Slit Interference Pattern")
        ax.set_xlabel("Screen position (mm)")
        ax.set_ylabel("Relative intensity")
        ax.set_ylim(0, 4.2)
        ax.grid(color="#334155", alpha=0.5)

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
        """Prepare the photon animation."""

        self._animation_timer.stop()

        self.particle_canvas.clear()

        self._particle_points = [
            (position * 1000, random.uniform(0, 1))
            for position in detections
        ]

        self._displayed_count = 0

        half_width = screen_width * 1000 / 2

        ax = self.particle_canvas.axes

        ax.set_facecolor("black")

        self._particle_scatter = ax.scatter(
            [],
            [],
            s=1,
            color="white",
            alpha=0.7,
        )

        ax.set_xlim(-half_width, half_width)
        ax.set_ylim(0, 1)

        ax.set_title("Photon Detection Pattern")
        ax.set_xlabel("Screen position (mm)")
        ax.set_yticks([])

        self.photon_counter.setText(
            f"Photons: 0 / {len(self._particle_points)}"
        )

        self.particle_canvas.refresh()


    def _start_animation(self) -> None:
        """Start or resume photon accumulation."""

        if not self._particle_points:
            QMessageBox.information(
                self,
                "Particle Animation",
                "Run the simulation first.",
            )
            return

        if self._displayed_count >= len(
            self._particle_points
        ):
            self._restart_animation()

        self.tabs.setCurrentWidget(
            self.particle_canvas
        )

        self._animation_timer.start()

    def _pause_animation(self) -> None:
        """Pause photon accumulation."""

        self._animation_timer.stop()

    def _restart_animation(self) -> None:
        """Reset the current photon animation."""

        self._animation_timer.stop()

        if self._particle_scatter is None:
            return

        self._displayed_count = 0

        self._particle_scatter.set_offsets(
            self._particle_points[:1]
        )

        self._particle_scatter.set_visible(False)

        self.photon_counter.setText(
            f"Photons: 0 / {len(self._particle_points)}"
        )

        self.particle_canvas.draw_idle()

    def _update_animation(self) -> None:
        """Display the next batch of photon detections."""

        total = len(self._particle_points)

        if total == 0:
            self._animation_timer.stop()
            return

        speed = self.speed_slider.value()

        self._displayed_count = min(
            self._displayed_count + speed,
            total,
        )

        visible_points = self._particle_points[
            :self._displayed_count
        ]

        self._particle_scatter.set_offsets(
            visible_points
        )

        self._particle_scatter.set_visible(True)

        self.photon_counter.setText(
            f"Photons: {self._displayed_count} / {total}"
        )

        self.particle_canvas.draw_idle()

        if self._displayed_count >= total:
            self._animation_timer.stop()

    def _update_speed_label(self, value: int) -> None:
        """Display the selected animation speed."""

        self.speed_label.setText(
            f"Speed: {value} photons/frame"
        )