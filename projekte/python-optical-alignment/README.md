# Python Optical Alignment and Calibration

In my bachelor's project, I implemented the Python workflow that ran repeated alignment passes and initiated calibration after the alignment was accepted. This standalone simulation demonstrates how an alignment-and-calibration workflow can be organized using synthetic inputs.

![Simulation results showing a rising alignment score and reduced reference error](./alignment-results.png)

## What the simulation demonstrates

- **Alignment.** Scans a 3D grid and centers the next pass on the position with the strongest simulated signal. The search window gets smaller in each of the three passes.
- **Calibration.** Uses two synthetic references to correct an offset and scale error, then checks the result against a separate verification reading.
- **Reporting.** Prints the position and score for each pass and the verification error before and after calibration. All values are simulated and use arbitrary units.

## Run locally

Requires Python 3.10 or later. Run from this directory:

```sh
python demo.py
python demo.py --output results.json
```

The grid search and two-point correction are illustrative implementations for this simulation.
