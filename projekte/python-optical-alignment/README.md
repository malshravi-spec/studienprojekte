# Optical Alignment and Calibration

This code sample comes from my bachelor's project on optical fiber alignment and calibration. I wrote the Python routine that coordinates repeated alignment passes and lets the operator decide whether to start calibration.

## Original code sample

[Open `test_align_and_calibrate.py`](./test_align_and_calibrate.py)

The function asks for a search window along the X, Y, and Z axes and calls the alignment routine. After each pass, the operator can repeat the alignment with a different window, proceed to calibration, or stop. The function also prompts the operator before changing from alignment to calibration and reports the result.

The original function body is reproduced here with three laboratory settings passed as arguments. The laboratory startup block has been omitted. The code expects the caller to supply objects for alignment and calibration, so it is a hardware-dependent source excerpt.
