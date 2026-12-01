# auswertung_tripinfo.py
# Liest tripinfo.xml (Ausgabe des DLR-Tutorials) und gibt pro Route
# die Anzahl der Fahrzeuge und die Wartezeiten aus.
#
# Start im Ordner sumo\traci_tutorial:
#   ..\..\.venv\Scripts\python.exe auswertung_tripinfo.py
# Quelle: Aufbau von tripinfo.xml https://sumo.dlr.de/docs/Simulation/Output/TripInfo.html
#         XML lesen mit Python https://docs.python.org/3/library/xml.etree.elementtree.html

import xml.etree.ElementTree as ET

wartezeiten = {}      # Route -> Liste der Wartezeiten in Sekunden
letzte_ankunft = 0

for fahrt in ET.parse("tripinfo.xml").getroot().iter("tripinfo"):
    route = fahrt.get("id").split("_")[0]          # z. B. "left_12" -> "left"
    if route not in wartezeiten:
        wartezeiten[route] = []
    wartezeiten[route].append(float(fahrt.get("waitingTime")))
    letzte_ankunft = max(letzte_ankunft, float(fahrt.get("arrival")))

alle_wartezeiten = []
for route in sorted(wartezeiten):
    werte = wartezeiten[route]
    alle_wartezeiten = alle_wartezeiten + werte
    mittelwert = sum(werte) / len(werte)
    print(f"{route}: {len(werte)} Fahrzeuge, mittlere Wartezeit {mittelwert:.1f} s, maximal {max(werte):.0f} s")

mittelwert_alle = sum(alle_wartezeiten) / len(alle_wartezeiten)
print(f"gesamt: {len(alle_wartezeiten)} Fahrzeuge, mittlere Wartezeit {mittelwert_alle:.1f} s")
print(f"letzte Ankunft: {letzte_ankunft:.0f} s")
