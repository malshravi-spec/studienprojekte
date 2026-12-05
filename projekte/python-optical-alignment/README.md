# Operator-Guided Optical Alignment and Calibration

For my bachelor's project, I wrote the Python routine that coordinated an optical alignment and calibration procedure. It took an operator-defined search window, called the alignment routine, and then let the operator repeat the alignment, proceed to calibration, or stop. My contribution shown here is that workflow.

## Code and simulation

- [alignment_workflow.py](alignment_workflow.py) is a newly written public example of the workflow. It accepts a sequence of search windows and keeps the alignment operation, operator decision, and calibration operation separate.
- [demo.py](demo.py) demonstrates that workflow using a synthetic signal, a 3D grid search, and two-point calibration. These numerical methods were written for the simulation. The results are illustrative.

![Simulated signal improvement over three passes and the verification error after calibration](./alignment-results.png)

## Run

Requires Python 3.10 or later. Run from this directory:

```sh
python demo.py
python demo.py --output results.json
```

The example repeats alignment twice and accepts the third pass. The report lists each simulated pass and the verification error before and after the simulated calibration.
