"""Visual styles for the desktop application."""

DARK_THEME = """
QMainWindow, QWidget {
    background-color: #0f172a;
    color: #e2e8f0;
    font-family: "Segoe UI";
    font-size: 13px;
}

QLabel {
    background-color: transparent;
}

QPushButton {
    background-color: #1e293b;
    color: #f8fafc;
    border: 1px solid #334155;
    border-radius: 6px;
    padding: 10px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #334155;
    border-color: #60a5fa;
}

QPushButton:pressed {
    background-color: #475569;
}

QPushButton:disabled {
    color: #64748b;
    background-color: #1e293b;
}

QPushButton#primaryButton {
    background-color: #2563eb;
    border: none;
}

QPushButton#primaryButton:hover {
    background-color: #3b82f6;
}

QSpinBox, QDoubleSpinBox {
    background-color: #1e293b;
    color: #f8fafc;
    border: 1px solid #334155;
    border-radius: 5px;
    padding: 6px;
    min-height: 22px;
}

QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: #60a5fa;
}

QTabWidget::pane {
    border: 1px solid #334155;
    border-radius: 6px;
}

QTabBar::tab {
    background-color: #1e293b;
    color: #94a3b8;
    padding: 12px 20px;
    margin-right: 3px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
}

QTabBar::tab:selected {
    background-color: #2563eb;
    color: #ffffff;
}

QTabBar::tab:hover:!selected {
    background-color: #334155;
}

QSlider::groove:horizontal {
    height: 6px;
    background-color: #334155;
    border-radius: 3px;
}

QSlider::handle:horizontal {
    background-color: #60a5fa;
    width: 16px;
    margin: -5px 0;
    border-radius: 8px;
}

QSlider::sub-page:horizontal {
    background-color: #2563eb;
    border-radius: 3px;
}

QLabel#sectionTitle {
    color: #93c5fd;
    font-size: 14px;
    font-weight: bold;
    padding-top: 8px;
    padding-bottom: 5px;
}

QStatusBar {
    background-color: #1e293b;
    color: #94a3b8;
}
"""