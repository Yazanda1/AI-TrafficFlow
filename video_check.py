# video_check.py
# WP0: Prueft die Videos aus configs/example_config.json ohne Fenster.
# Fuer jedes Video:
#   1. Groesse, FPS und Anzahl der wirklich gelesenen Bilder ausgeben
#   2. ein Beispielbild mit der vorgeschlagenen Zaehllinie speichern
#
# Start im Projektordner:
#   .venv\Scripts\python.exe video_check.py
#
# Quellen: OpenCV-Python-Tutorials https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html
#          (VideoCapture, read, line, putText, imwrite)
#          Videoquellen: siehe configs/example_config.json und README Abschnitt 5

import json
import os
import sys

import cv2

KONFIG_DATEI = "configs/example_config.json"
AUSGABE_ORDNER = "documentation/evidence"


def video_pruefen(video_info):
    datei = video_info["file"]

    if not os.path.exists(datei):
        print(datei, ": Datei nicht gefunden (Videos liegen nicht im Git-Repository)")
        return False

    video = cv2.VideoCapture(datei)
    if not video.isOpened():
        print(datei, ": Video konnte nicht geoeffnet werden")
        return False

    # Angaben aus dem Dateikopf
    fps = video.get(cv2.CAP_PROP_FPS)
    breite = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    hoehe = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
    bilder_laut_datei = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

    # Alle Bilder wirklich lesen und zaehlen
    anzahl_bilder = 0
    beispielbild = None
    while True:
        erfolg, bild = video.read()
        if not erfolg:
            break
        if anzahl_bilder == video_info["sample_frame"]:
            beispielbild = bild
        anzahl_bilder = anzahl_bilder + 1
    video.release()

    dauer = anzahl_bilder / fps
    print(f"{datei}: {breite}x{hoehe}, {fps:.2f} FPS, "
          f"laut Datei {bilder_laut_datei} Bilder, gelesen {anzahl_bilder} Bilder, "
          f"Dauer {dauer:.1f} s")

    # Zaehllinie aus der Konfiguration in das Beispielbild zeichnen
    if beispielbild is not None:
        start = tuple(video_info["count_line"]["start"])
        ende = tuple(video_info["count_line"]["end"])
        gelb = (0, 255, 255)  # OpenCV benutzt die Reihenfolge Blau, Gruen, Rot
        cv2.line(beispielbild, start, ende, gelb, 4)
        cv2.putText(beispielbild, "Proposed counting line", (start[0], start[1] - 15),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, gelb, 2)
        ausgabe = os.path.join(AUSGABE_ORDNER, "count_line_" + video_info["name"] + ".png")
        cv2.imwrite(ausgabe, beispielbild)
        print("  Beispielbild gespeichert:", ausgabe)

    return True


# Hauptprogramm
with open(KONFIG_DATEI) as konfig_datei:
    konfig = json.load(konfig_datei)

os.makedirs(AUSGABE_ORDNER, exist_ok=True)

alles_ok = True
for video_info in konfig["videos"]:
    if not video_pruefen(video_info):
        alles_ok = False

# Fehlercode 1, damit run_wp0_checks.bat einen Fehler erkennt
if not alles_ok:
    sys.exit(1)
