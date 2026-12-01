# traci_test.py – WP0: SUMO aus Python starten und Fahrzeuge abfragen (TraCI)
# Start im Ordner sumo\hello: ..\..\.venv\Scripts\python.exe traci_test.py
# Quellen: TraCI-Dokumentation https://sumo.dlr.de/docs/TraCI.html
#          TraCI mit Python https://sumo.dlr.de/docs/TraCI/Interfacing_TraCI_from_Python.html

import sys
import traci

# 1. SUMO über Python starten
#    Normal mit Fenster (sumo-gui).
#    Mit "nogui" ohne Fenster, z. B. für den automatischen Test:
#    python traci_test.py nogui
if len(sys.argv) > 1 and sys.argv[1] == "nogui":
    sumo_befehl = ["sumo", "-c", "hello.sumocfg"]
else:
    sumo_befehl = ["sumo-gui", "-c", "hello.sumocfg", "--start"]

traci.start(sumo_befehl)

# 2. Die Simulation 80 Schritte ausführen
for schritt in range(80):

    # SUMO führt den nächsten Simulationsschritt aus
    traci.simulationStep()

    # Aktuelle Simulationszeit lesen
    zeit = traci.simulation.getTime()

    # Alle aktuell fahrenden Fahrzeuge abfragen
    fahrzeuge = traci.vehicle.getIDList()

    print("Zeit:", zeit)
    print("Fahrzeuge:", fahrzeuge)
    print("---------------------")

# 3. Verbindung zu SUMO schließen
traci.close()
