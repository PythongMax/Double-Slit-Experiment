import sys

from PySide6.QtWidgets import QApplication

from src.gui.main_window import MainWindow
from src.gui.styles import DARK_THEME


def main() -> None:
    """Launch the double-slit experiment application."""

    app = QApplication(sys.argv)

    app.setStyle("Fusion")
    app.setStyleSheet(DARK_THEME)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()