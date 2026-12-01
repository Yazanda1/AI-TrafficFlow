# mein_controller.py – WP0: eigener einfacher Ampelcontroller mit Sensor (Induktionsschleife)
# Start im Ordner sumo\traci_tutorial: ..\..\.venv\Scripts\python.exe mein_controller.py
# Quelle: Die Entscheidungsregel stammt aus der Funktion run() in runner.py des offiziellen
#         SUMO-Tutorials "TraCI4Traffic Lights" (DLR, Lizenz EPL-2.0 oder GPL-2.0-or-later):
#         https://sumo.dlr.de/docs/Tutorials/TraCI4Traffic_Lights.html
#         Eigene Version: feste 120 Schritte, Ausgabe pro Schritt, Zähler für Ampelwechsel.
# Phasen der Ampel "0" (aus data/cross.net.xml): 0 = Nord-Süd grün, 1 = gelb, 2 = Ost-West grün, 3 = gelb

import sys
import traci

# SUMO starten und mit Python verbinden
# Normal mit Fenster (sumo-gui).
# Mit "nogui" ohne Fenster, z. B. für den automatischen Test:
# python mein_controller.py nogui
if len(sys.argv) > 1 and sys.argv[1] == "nogui":
    sumo_befehl = ["sumo", "-c", "data/cross.sumocfg"]
else:
    sumo_befehl = ["sumo-gui", "-c", "data/cross.sumocfg", "--start"]

traci.start(sumo_befehl)

# Ost-West bekommt zunächst Grün (Phase 2)
traci.trafficlight.setPhase("0", 2)

# Zählt, wie oft der Sensor einen Ampelwechsel ausgelöst hat
anzahl_wechsel = 0

# 120 Simulationsschritte ausführen
for schritt in range(120):

    # Nächsten Simulationsschritt ausführen
    traci.simulationStep()

    # Aktuelle Ampelphase lesen
    phase = traci.trafficlight.getPhase("0")

    # Anzahl der am Sensor erkannten Fahrzeuge
    fahrzeuge = traci.inductionloop.getLastStepVehicleNumber("0")

    # Nur reagieren, wenn Ost-West Grün hat
    if phase == 2:

        if fahrzeuge > 0:
            # Fahrzeug aus Norden: Wechsel zu Gelb
            traci.trafficlight.setPhase("0", 3)
            anzahl_wechsel = anzahl_wechsel + 1
            print("Fahrzeug erkannt: Ampelwechsel!")

        else:
            # Kein Fahrzeug: Ost-West Grün halten
            traci.trafficlight.setPhase("0", 2)

    print("Zeit:", traci.simulation.getTime(),
          "Phase:", phase,
          "Sensor:", fahrzeuge)

print("Ampelwechsel durch den Sensor:", anzahl_wechsel)

# Verbindung beenden
traci.close()
