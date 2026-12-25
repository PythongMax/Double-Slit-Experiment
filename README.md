
# Double-Slit Explorer

An interactive 2D Python desktop application demonstrating wave interference and the wave-particle duality of light through the double-slit experiment.

## Features

- Interactive wave interference visualization
- Bright and dark fringe visualization
- Probabilistic photon detection simulation
- Animated photon accumulation
- Adjustable physical parameters
- Animation playback and speed controls
- Input validation and error handling
- Custom mathematical framework
- Dark-themed graphical user interface

## Technologies

- Python 3.12
- PySide6
- Matplotlib
- pytest
- pytest-cov
- Git and GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/PythongMax/Double-Slit-Experiment.git
cd Double-Slit-Experiment
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the application

```bash
python main.py
```

Adjust the simulation parameters and click Run Simulation.

Open the Particle Simulation tab and use the animation controls to observe individual photon detections.

## Architecture

The application follows a three-layer architecture:

- GUI layer: graphical interface and visualizations.
- Services layer: interference calculations, detection screen and photon simulation.
- Mathematical framework: complex numbers, probability normalization and input validation.

## Project structure

```text
Double-Slit-Experiment/
├── main.py
├── requirements.txt
├── README.md
├── docs/
├── src/
│   ├── gui/
│   ├── maths_framework/
│   └── services/
└── tests/
    ├── unit/
    └── integration/
```

## Mathematical model

The simulation calculates the difference between the distances travelled by two coherent waves.

This path difference determines their phase difference.

The two complex wave amplitudes are added, and the squared magnitude of their sum gives the relative interference intensity.

The intensity distribution is normalized into probabilities for generating simulated photon detections.

## Testing

Run all automated tests:

```bash
python -m pytest -v
```

Run tests with coverage verification:

```bash
python -m pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=99
```

Latest verified results:

- 205 automated tests passed
- 100% statement coverage within src
- 100% branch coverage within src

## Model limitations

The application uses an analytical model with two coherent, point-like slits and equal wave amplitudes.

Photon detections are generated statistically from the interference intensity distribution. The application does not simulate individual photon trajectories, which-path measurements or a complete quantum-mechanical wave equation.

The vertical dimension of the detection image is illustrative.

## Documentation

- [User Manual](docs/user_manual.md)
- [Technical Documentation](docs/html/index.html)
- [HTML Coverage Report](docs/coverage-html/index.html)
- [XML Coverage Report](docs/coverage.xml)

## Author

Maxim Dragușciuc

Babeș-Bolyai University — Mathematics and Computer Science

Developed as a university project for Problem Solving Methods.
