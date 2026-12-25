
# Double-Slit Explorer — User Manual

## 1. Starting the application

Activate the Python virtual environment and execute:

```bash
python main.py
```

The main application window will open.

## 2. Simulation parameters

| Parameter | Description |
|---|---|
| Wavelength | Wavelength of the simulated light in nanometres |
| Slit separation | Distance between the two slits in millimetres |
| Screen distance | Distance from the slits to the detection screen |
| Screen width | Width of the detection screen in millimetres |
| Samples | Number of positions used to calculate the intensity distribution |
| Photons | Number of simulated photon detections |

## 3. Running the simulation

1. Select the desired physical parameters.
2. Click Run Simulation.
3. Open the Wave Intensity tab to examine the interference pattern.

![Wave Intensity](screenshots/01-wave-intensity.png)

The peaks represent constructive interference, while the valleys represent destructive interference.

## 4. Detection screen

Select the Detection Screen tab.

![Detection Screen](screenshots/02-detection-screen.png)

The alternating bright and dark fringes represent the relative intensity of light reaching the detection screen.

## 5. Photon animation

1. Select the desired photon count.
2. Click Run Simulation.
3. Open the Particle Simulation tab.
4. Click Start / Resume.

![Particle Animation](screenshots/03-particle-animation.gif)

Individual photon detections gradually accumulate to form an interference pattern.

## 6. Animation controls

- Start / Resume: Start or continue photon accumulation.
- Pause: Temporarily stop the animation.
- Restart: Return the animation to zero displayed photons.
- Speed slider: Adjust how many photons are displayed per animation update.
- Photon counter: Display the number of detected photons.

![Paused Animation](screenshots/04-paused-animation.gif)

![Completed Animation](screenshots/05-completed-animation.png)

![Restarted Animation](screenshots/06-restarted-animation.png)

## 7. Resetting parameters

Click Reset Parameters to restore the default physical parameters.

Click Run Simulation again to generate a new experiment using those values.

![Reset Parameters](screenshots/07-reset-parameters.gif)

## 8. Error handling

The input controls restrict values to supported ranges. If the user attempts to start an animation before generating a simulation, the application displays an informational message.

![Informational Message](screenshots/08-information.png)

## 9. Suggested experiments

- Increase wavelength and observe how the fringes spread apart.
- Increase slit separation and observe how the fringe spacing decreases.
- Increase screen distance and observe the wider interference pattern.
- Increase photon count and observe how the statistical interference pattern becomes clearer.

## 10. Closing the application

Close the main application window using the standard window close button.
