def perform_alignment_and_calibration(
    rfib_cal,
    polC,
    laser_WL,
    PDHP,
    TLS,
    *,
    polarization_setting,
    alignment_steps,
    calibration_setting,
):
    """
    Führt die Ausrichtung durch, wobei der Benutzer die Größe des Suchfensters in jedem Durchgang bestimmt,
    und überprüft interaktiv, ob die Blenden geschlossen bzw. geöffnet sind.

    :param rfib_cal: Instanz des Rechten Faser Kalibrators.
    :param polC: Instanz des Polarization Controllers.
    :param laser_WL: Wellenlänge des Lasers.
    :param PDHP: Instanz des Photodetektors.
    :param TLS: Instanz des Tuneable Laser Systems.
    """
    # Überprüfen, ob die Blenden am Anfang geschlossen sind
    input("Stellen Sie sicher, dass die Blenden geschlossen sind und drücken Sie dann Enter...")
    polC.set_TE_TM("TE", polarization_setting)  # Setzt die Polarisationseinstellungen

    initial_params = ('x', 'y', 'z')
    continue_alignment = True

    while continue_alignment:
        # Benutzer gibt die Fenstergrößen ein
        try:
            window_x = int(input("Bitte geben Sie die Fenstergröße für X ein: "))
            window_y = int(input("Bitte geben Sie die Fenstergröße für Y ein: "))
            window_z = int(input("Bitte geben Sie die Fenstergröße für Z ein: "))
            window = (window_x, window_y, window_z)
        except ValueError:
            print("Ungültige Eingabe. Bitte geben Sie ganze Zahlen ein.")
            continue

        # Führe die Ausrichtung aus und erzeuge den Plot
        rfib_cal.align(initial_params, window=window, steps=alignment_steps)

        # Benutzer entscheidet, ob das Ergebnis akzeptabel ist
        user_input = input(f"Alignment completed with window {window}. Enter 'y' to calibrate, 'n' to continue alignment, or 'q' to quit: ")

        if user_input.lower() == 'y':
            # Stellen Sie sicher, dass die Blenden geöffnet sind
            input("Bitte öffnen Sie die Blenden und drücken Sie dann Enter, um mit der Kalibrierung fortzufahren...")

            # Wenn Benutzer zufrieden ist, führe die Kalibrierung durch
            calibration_success = polC.calibrate(laser_WL, PDHP, calibration_setting, TLS)
            if calibration_success:
                print("Kalibrierung erfolgreich.")
            else:
                print("Kalibrierung fehlgeschlagen, bitte überprüfen.")
            break
        elif user_input.lower() == 'q':
            # Benutzer entscheidet, den Prozess abzubrechen
            print("Prozess vom Benutzer abgebrochen.")
            break
        elif user_input.lower() == 'n':
            print("Fortsetzung der Ausrichtung mit einem neuen Fenster.")
