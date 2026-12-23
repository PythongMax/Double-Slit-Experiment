from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class PlotCanvas(FigureCanvasQTAgg):
    """Reusable Matplotlib canvas for the desktop application."""

    def __init__(self) -> None:
        self.figure = Figure(figsize=(8, 5))
        self.axes = self.figure.add_subplot(111)

        super().__init__(self.figure)

    def clear(self) -> None:
        """Remove the previous visualization."""

        self.axes.clear()

    def refresh(self) -> None:
        """Refresh the displayed visualization."""

        self.figure.tight_layout()
        self.draw()