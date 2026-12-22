from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTabWidget,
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

        self.run_button = QPushButton("Run Simulation")

        controls_layout.addWidget(self.run_button)
        controls_layout.addStretch()

        self.tabs = QTabWidget()

        self.tabs.addTab(QWidget(), "Wave Intensity")
        self.tabs.addTab(QWidget(), "Detection Screen")
        self.tabs.addTab(QWidget(), "Particle Simulation")

        main_layout.addWidget(controls)
        main_layout.addWidget(self.tabs, 1)