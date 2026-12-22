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

        self.tabs.addTab(QWidget(), "Wave Intensity")
        self.tabs.addTab(QWidget(), "Detection Screen")
        self.tabs.addTab(QWidget(), "Particle Simulation")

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
        """Retrieve the current simulation parameters."""

        parameters = self._get_parameters()

        print(parameters)

    def _reset_parameters(self) -> None:
        """Restore the default simulation parameters."""

        self.wavelength_input.setValue(500)
        self.slit_input.setValue(0.5)
        self.distance_input.setValue(1)
        self.width_input.setValue(10)
        self.samples_input.setValue(1000)
        self.photons_input.setValue(5000)