"""Peak-position comparison used by both automatic variants."""

import numpy as np


def calculate_maxima_difference(results, window, axis_index): #Berechnung der Differenz zwischen den Maxima der pinken und grünen Kurven
    first_displacement = None
    difference = 0
    for iteration, profiles in enumerate(results):
        optimum_index = profiles[axis_index][0] #Index in der die Kurve ihren Maximum erreicht
        powers_filtered = profiles[axis_index][2] #Werte von der Ausrichtungskurve

        displacement = np.linspace(-window[axis_index] / 4,
                                   window[axis_index] / 4,
                                   len(powers_filtered)) #Fenster von der pinken kurve

        displacement_interpolated = np.linspace(-window[axis_index] / 2,
                                                window[axis_index] / 2,
                                                len(powers_filtered)) #Fenster von der grünen Kurve


        if iteration == 0:
            first_displacement = displacement_interpolated[optimum_index]
            print(f"Maximum der grünen Kurve: {displacement_interpolated[optimum_index]}\n")
        elif iteration == 1:
            print(f"Maximum der pinken Kurve: {displacement[optimum_index]}\n")
            difference = abs(first_displacement - displacement[optimum_index]) #Differenz der Maxima der beiden Kurven
            print(f"Achse {axis_index}: Differenz der Maxima: {difference}\n")

    return difference
