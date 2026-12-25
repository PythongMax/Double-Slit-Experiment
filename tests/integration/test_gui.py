import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

from types import SimpleNamespace
from src.gui import main_window as main_window_module

from PySide6.QtWidgets import QApplication

from src.gui.main_window import MainWindow
from src.gui.styles import DARK_THEME


@pytest.fixture(scope="session")
def app():
    application = QApplication.instance()

    if application is None:
        application = QApplication([])

    application.setQuitOnLastWindowClosed(False)
    application.setStyle("Fusion")
    application.setStyleSheet(DARK_THEME)

    return application


@pytest.fixture
def window(app):
    main_window = MainWindow()

    yield main_window

    main_window._animation_timer.stop()
    main_window.close()
    main_window.deleteLater()
    app.processEvents()

def test_default_parameters(window):
    assert window._get_parameters() == pytest.approx({
        "wavelength": 500e-9,
        "slit_separation": 0.0005,
        "screen_distance": 1,
        "screen_width": 0.01,
        "sample_count": 1000,
        "particle_count": 5000,
    })


def test_reset_parameters(window):
    window.wavelength_input.setValue(700)
    window.slit_input.setValue(2)
    window.distance_input.setValue(5)
    window.width_input.setValue(20)
    window.samples_input.setValue(2000)
    window.photons_input.setValue(10000)

    window.reset_button.click()

    assert window.wavelength_input.value() == 500
    assert window.slit_input.value() == 0.5
    assert window.distance_input.value() == 1
    assert window.width_input.value() == 10
    assert window.samples_input.value() == 1000
    assert window.photons_input.value() == 5000

def test_run_simulation(window):
    window.samples_input.setValue(100)
    window.photons_input.setValue(120)

    window.run_button.click()

    assert len(window.wave_canvas.axes.lines) == 1
    assert len(window.screen_canvas.axes.images) == 1
    assert window._particle_scatter is not None
    assert len(window._particle_points) == 120
    assert window._displayed_count == 0

def test_animation_controls(window):
    window.photons_input.setValue(120)
    window.speed_slider.setValue(100)

    window.run_button.click()

    window.start_button.click()

    assert window._animation_timer.isActive()

    window._update_animation()

    assert window._displayed_count == 100

    window.pause_button.click()

    assert not window._animation_timer.isActive()

    window.start_button.click()
    window._update_animation()

    assert window._displayed_count == 120
    assert not window._animation_timer.isActive()

    window.restart_button.click()

    assert window._displayed_count == 0
    assert not window._animation_timer.isActive()


def test_animation_speed(window):
    window.speed_slider.setValue(200)

    assert window.speed_label.text() == (
        "Speed: 200 photons/frame"
    )

def test_animation_without_simulation(window, monkeypatch):
    messages = []

    monkeypatch.setattr(
        main_window_module,
        "QMessageBox",
        SimpleNamespace(
            information=lambda *args: messages.append(args)
        ),
    )

    window.start_button.click()

    assert len(messages) == 1
    assert not window._animation_timer.isActive()

    window.restart_button.click()
    window._update_animation()

    assert window._displayed_count == 0


def test_restart_completed_animation(window):
    window.photons_input.setValue(120)
    window.speed_slider.setValue(500)

    window.run_button.click()
    window.start_button.click()
    window._update_animation()

    assert window._displayed_count == 120
    assert not window._animation_timer.isActive()

    window.start_button.click()

    assert window._displayed_count == 0
    assert window._animation_timer.isActive()


def test_simulation_error(window, monkeypatch):
    messages = []

    def invalid_simulation(**kwargs):
        raise ValueError("Test simulation error")

    monkeypatch.setattr(
        main_window_module,
        "generate_interference_pattern",
        invalid_simulation,
    )

    monkeypatch.setattr(
        main_window_module,
        "QMessageBox",
        SimpleNamespace(
            warning=lambda *args: messages.append(args)
        ),
    )

    window.run_button.click()

    assert len(messages) == 1
    assert messages[0][-1] == "Test simulation error"