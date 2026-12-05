"""Source excerpt from the optical alignment work in my bachelor thesis."""

from collections.abc import Callable

import numpy as np

from scan_profiles import calculate_maxima_difference


def perform_alignment_and_calibration(
    rfib_cal,
    PDHP,
    initial_power_requirement,
    *,
    initial_window,
    window_boundaries,
    alignment_steps,
    refinement_steps,
    detector_channel,
    peak_tolerance,
    window_growth_factor,
    step_growth_factor,
    show_plot: Callable[[], None],
):
    current_window = list(initial_window)
    steps = alignment_steps
    # Phase 1: Ausrichtung bei offenen Blenden
    enter = input("Bitte öffnen Sie die Blenden für die erste Ausrichtungsphase und drücken Sie Enter ")
    while enter == '':
        results = rfib_cal.align(('x', 'y', 'z'), window=current_window, steps=steps, plot=True) #Befehl für Ausrichtung
        show_plot()

        # Überprüfen, ob die Leistung über 1 mW liegt
        if results and PDHP.getpower(detector_channel) >= initial_power_requirement:
            print("Leistungsgrenze erreicht. Anpassung des Fensters anhand der Maxima-Differenzen.")

            max_difference = float('inf')

            while max_difference >= peak_tolerance:
                max_difference = 0  # Setze die Differenz auf 0 vor jedem Durchlauf

                # Berechne Maxima-Differenzen
                maxima_differences = []
                for axis_index in range(3):  # Für die Achsen x, y und z
                    difference = calculate_maxima_difference(results, current_window, axis_index)
                    print(f"Achse {axis_index}: Berechnete Differenz der Maxima: {difference}")
                    maxima_differences.append(difference)
                    max_difference = max(max_difference, difference)


                # Prüfen, ob alle Maxima-Differenzen kleiner als 50 µm sind
                if all(diff < peak_tolerance for diff in maxima_differences):
                    print("Alle Maxima-Differenzen liegen unter der Toleranz.")
                    break  # Beende die Schleife, wenn alle Maxima-Differenzen kleiner als 50 µm sind

                # Falls die Maxima-Differenzen größer als 50 µm sind, passe die Fenstergrößen an
                for axis_index, difference in enumerate(maxima_differences):
                    # Verkleinere das Fenster basierend auf der Maxima-Differenz
                    current_window[axis_index] = max(difference, window_boundaries[axis_index][0])
                    print(f"Verkleinertes Fenster für Achse {axis_index}: {current_window[axis_index]}")


                # Starte die Ausrichtung erneut, um die neuen Fenstergrößen zu verwenden
                print(f"Verkleinertes Fenster : {current_window}")
                results = rfib_cal.align(('x', 'y', 'z'), window=current_window, steps=refinement_steps, plot=True)
                show_plot()
            break


        print("Erneutes Ausrichten erforderlich.")

        # Vergrößere das Fenster, solange die Leistungsanforderung von 1 mW nicht erreicht wird
        if PDHP.getpower(detector_channel) < initial_power_requirement:
            current_window = [min(w * window_growth_factor, window_boundaries[i][1]) for i, w in enumerate(current_window)]
            steps = int(steps * step_growth_factor)
            print(f"Vergrößertes Fenster: {current_window}, neue schrittzahl: {steps}")
