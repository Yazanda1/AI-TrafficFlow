# video_test.py – WP0: Video mit OpenCV öffnen, anzeigen und Bilder (Frames) zählen
# Start im Projektordner: .venv\Scripts\python.exe video_test.py Bellevue_30_35.mp4   (Taste q beendet)
# Quelle: OpenCV-Python-Tutorial "Getting Started with Videos"
#         https://docs.opencv.org/4.x/dd/d43/tutorial_py_video_display.html

import cv2
import sys
video_pfad = sys.argv[1] if len(sys.argv) > 1 else "verkehr.webm"
video = cv2.VideoCapture(video_pfad)

if not video.isOpened():
    print("Video konnte nicht geöffnet werden.")

else:
    anzahl_bilder = 0

    while True:
        erfolg, bild = video.read()

        if not erfolg:
            break

        anzahl_bilder = anzahl_bilder + 1

        cv2.imshow("AI-TrafficFlow", bild)

        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

    print("Gelesene Bilder:", anzahl_bilder)

video.release()
cv2.destroyAllWindows()