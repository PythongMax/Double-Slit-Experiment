from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class PlotCanvas(FigureCanvasQTAgg):
    """Reusable dark-themed Matplotlib canvas."""

    def __init__(self) -> None:
        self.figure = Figure(
            figsize=(8, 5),
            facecolor="#0f172a",
        )

        self.axes = self.figure.add_subplot(111)

        super().__init__(self.figure)

        self._apply_theme()

    def _apply_theme(self) -> None:
        """Apply consistent colors to the graph."""

        self.axes.set_facecolor("#111827")

        self.axes.tick_params(colors="#94a3b8")

        self.axes.xaxis.label.set_color("#e2e8f0")
        self.axes.yaxis.label.set_color("#e2e8f0")
        self.axes.title.set_color("#f8fafc")

        for spine in self.axes.spines.values():
            spine.set_color("#334155")

    def clear(self) -> None:
        """Remove the previous visualization."""

        self.axes.clear()
        self._apply_theme()

    def refresh(self) -> None:
        """Refresh the displayed visualization."""

        self.figure.tight_layout()
        self.draw()