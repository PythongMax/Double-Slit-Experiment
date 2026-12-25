import importlib
import runpy

import matplotlib.pyplot as plt
import matplotlib.animation as animation
import pytest


@pytest.mark.parametrize(
    "module_name",
    [
        "src.gui.wave_plot",
        "src.gui.screen_plot",
        "src.gui.particle_plot",
        "src.gui.particle_animation",
    ],
)
def test_visualization_example(module_name, monkeypatch):
    plt.switch_backend("Agg")

    # Prevent a blocking graphical window.
    monkeypatch.setattr(plt, "show", lambda: None)

    def test_animation(fig, update, frames, **kwargs):
        scatter, title = update(0)
        first_count = len(scatter.get_offsets())

        scatter, title = update(frames - 1)
        final_count = len(scatter.get_offsets())

        assert first_count > 0
        assert final_count >= first_count

        return object()

    monkeypatch.setattr(
        animation,
        "FuncAnimation",
        test_animation,
    )

    try:
        # Execute the standalone program.
        runpy.run_module(
            module_name,
            run_name="__main__",
        )

        assert len(plt.get_fignums()) > 0

        ax = plt.gcf().axes[0]

        if module_name.endswith("wave_plot"):
            assert len(ax.lines) > 0

        elif module_name.endswith("screen_plot"):
            assert len(ax.images) > 0

        else:
            assert len(ax.collections) > 0

        # Also verify that the module can be imported.
        importlib.import_module(module_name)

    finally:
        plt.close("all")