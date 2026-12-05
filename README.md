# Studienprojekte – Technische Informatik

Projekte und praktische Arbeiten aus meinem Studium. In den Projektordnern sind der Quellcode und Hinweise zur Einrichtung direkt einsehbar. Demos sind direkt beim jeweiligen Projekt verlinkt.

## Spieleentwicklung

| Projekt | Beschreibung | Material |
| --- | --- | --- |
| Cube^4 | Unity-Spiel. Lokal liegt ein Windows-Build vor. | Projektübersicht |
| Breakout-Prototyp | Unity-Übung mit C#-Skripten für Schlägersteuerung und Ballverhalten. | [C#-Skripte](projekte/unity-breakout-skripte/) |

## Web und mobile Anwendungen

| Projekt | Beschreibung | Material |
| --- | --- | --- |
| Berlin-Stadtführer | Website zu Berliner Sehenswürdigkeiten und Freizeitangeboten mit HTML, CSS und JavaScript. | [Quellcode und lokale Browser-Demo](projekte/berlin-stadtfuehrer/) |
| Android-Taschenrechner | Java-App aus dem Modul Mobile Anwendungsentwicklung. | [Quellcode und Startanleitung](projekte/android-taschenrechner/) |

## Eingebettete und digitale Systeme

| Projekt | Beschreibung | Material |
| --- | --- | --- |
| STM32-Labor | Timer- und GPIO-Übung in C mit STM32CubeIDE. | [STM32CubeIDE-Projekt](projekte/stm32-systick/) |
| Optischer Schalter | Zwei PCB-Revisionen in KiCad und Mikrocontroller-Firmware für die Bachelorarbeit. | [Projektbeschreibung und Platinenfoto](projekte/optical-switch/) |
| Programmierbare Logik | VHDL-Labor mit einem seriell-parallelen Schieberegister. | [VHDL-Quellcode und Testbench](projekte/vhdl-sipo/) |

## Software, Daten und Signalverarbeitung

| Projekt | Beschreibung | Material |
| --- | --- | --- |
| Optische Ausrichtung und Kalibrierung | Python-Routine aus der Bachelorarbeit zur Steuerung des Ausrichtungs- und Kalibrierungsablaufs. | [Quellcode](projekte/python-optical-alignment/) |
| DSLP-Chat | Chat-Übung in C aus dem Modul Verteilte Systeme. | Projektübersicht |
| SQL-Datenbankprojekt | Oracle-SQL mit Tabellenschemata und Constraints. | [SQL-Schemata](projekte/oracle-sql-schemata/) |
| Kanal- und Quellencodierung | MATLAB-Labor zur blockweisen Bildverarbeitung mit diskreter Kosinustransformation und Quantisierung. | [MATLAB-Quellcode und Demo-Skript](projekte/matlab-dct/) · [Bildvergleich](dct-vergleich.png) |
| Maschinelles Lernen | Jupyter-Übungen zur Klassifikation, unter anderem mit k-nächsten Nachbarn. | Projektübersicht |

### Demo zur Bildcodierung

Links steht das synthetische Testbild, rechts die DCT-Rekonstruktion nach Quantisierung mit Faktor 80. Die Vorschau wurde mit der JavaScript-Umsetzung aus dem MATLAB-Archiv erzeugt.

![Synthetisches Original links und blockweise rekonstruierte Fassung rechts](dct-vergleich.png)
