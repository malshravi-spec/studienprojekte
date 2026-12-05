"""Source excerpt from the optical alignment work in my bachelor thesis."""

from collections.abc import Callable

import numpy as np

from scan_profiles import calculate_maxima_difference


def perform_alignment_and_calibration(
    rfib_cal,
    TLS,
    *,
    initial_window,
    min_window,
    max_iter,
    reduction_factor,
    alignment_steps,
    peak_tolerance,
    laser_output_state,
    show_plot: Callable[[], None],
):

    current_window = initial_window

    # Stelle sicher, dass der Laser eingeschaltet ist
    TLS.output(laser_output_state)

    # Starte den Kalibrierungsprozess
    for i in range(max_iter):
        print(f"Starting alignment with window: {current_window}")
        results = rfib_cal.align(('x', 'y', 'z'), window=current_window, steps=alignment_steps, plot=True)
        show_plot()
        max_x = None
        max_y = None
        max_z = None
        for _ in range(3):
            if _==0:
                max_x=calculate_maxima_difference(results, current_window, _)
            elif _==1:
                max_y=calculate_maxima_difference(results, current_window, _)
            elif _==2:
                max_z=calculate_maxima_difference(results, current_window, _)


        # Anpassen der Fenstergröße basierend auf den reduction_factor
        if all(np.array(current_window) > min_window):
            current_window = (max(current_window[0] * reduction_factor, min_window[0]),
                              max(current_window[1] * reduction_factor, min_window[1]),
                              max(current_window[2] * reduction_factor, min_window[2]))

        # Überprüfen, ob eine akzeptable Ausrichtung erreicht wurde, basierend auf den Maxima-Differenzen
        if max_x < peak_tolerance and max_y < peak_tolerance and max_z < peak_tolerance:
            print("Gute Ausrichtung erreicht.")
            break
