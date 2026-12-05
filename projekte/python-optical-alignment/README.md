# Optical Alignment and Calibration

These Python excerpts show the three alignment variants I compared in my bachelor's thesis.

| Thesis listing | Variant | Source |
| --- | --- | --- |
| 5.2 | **Manual window selection.** The operator sets the X, Y, and Z search windows, then repeats the alignment, starts calibration, or stops. | [test_align_and_calibrate.py](./test_align_and_calibrate.py) |
| 5.3 | **Automatic window reduction.** The routine shrinks the search windows by a fixed factor and compares peak positions across scans. | [automatic_reduction.py](./automatic_reduction.py) |
| 5.4 | **Dynamic window adjustment.** The routine adjusts each axis using the difference between the measured peak positions. It can widen the search if the initial signal is too low. | [dynamic_peak_alignment.py](./dynamic_peak_alignment.py) |

## Illustrative X, Y, and Z scans

![Simulated optical-power profiles on three axes, comparing two peak positions per axis](./simulated-axis-scans.png)

The dashed markers show the peak positions of two simulated scans. The shaded span illustrates how peak separation can inform the next search-window size. The curves and coordinates are synthetic.

Both automatic variants use [scan_profiles.py](./scan_profiles.py) to compare peak positions. The automatic variants also use NumPy.

The examples retain the original control logic, with laboratory settings passed as arguments and plot display passed as a callback. They expect compatible instrument interfaces from the caller.
