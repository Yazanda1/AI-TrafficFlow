# AI-TrafficFlow – WP0: Student Onboarding and Reproducible Development

Bachelor project of Yazan Damash, supervised by Dr. Keivan Shariatmadar.
The project will later detect vehicles in traffic videos and compare a fixed-time and an
adaptive traffic-light controller in SUMO. **This repository currently contains only WP0**:
the development environment, a first SUMO run, the TraCI tutorial and a first video-reading script.
WP1 (site, ROI and data plan) has not been started.

## 1. What is in this repository

| File / folder | What it does |
|---|---|
| `grundlagen.py` | Python basics: list, own function, NumPy mean, writes `verkehrsdaten.csv` |
| `video_test.py` | Opens a video with OpenCV, shows it in a window and counts the frames |
| `video_check.py` | Same check without a window; reads `configs/example_config.json` and saves a frame with the proposed count line |
| `configs/example_config.json` | Sample configuration: video files and one proposed count line per video |
| `sumo/hello/` | My first SUMO network (2 edges, 3 cars) and `traci_test.py` (Python controls SUMO) |
| `sumo/traci_tutorial/` | Official DLR TraCI tutorial (`runner.py` and `data/`, unchanged), my controller `mein_controller.py` and `auswertung_tripinfo.py` |
| `run_wp0_checks.bat` | Runs all examples without windows and saves the output in `documentation/evidence/test_run/` |
| `documentation/evidence/` | Screenshots and saved test results |
| `documentation/sources_and_ai_use.md` | All sources, copied code, videos and how AI was used |

Videos are **not** stored in Git (size and usage terms). They must be placed in the project folder by hand.

## 2. Installation (Windows, step by step)

1. Install **Python 3.12** (python.org), **Git** and **SUMO 1.28.0** (sumo.dlr.de, Windows installer).
   The SUMO installer adds `sumo`, `sumo-gui` and `netconvert` to the PATH and sets `SUMO_HOME`.
   Check in a new terminal: `sumo --version`
2. Get the project:

       git clone https://github.com/Yazanda1/AI-TrafficFlow.git
       cd AI-TrafficFlow

3. Create the virtual environment and install the libraries:

       py -3.12 -m venv .venv
       .\.venv\Scripts\python.exe -m pip install -r requirements.txt

4. Copy the two videos into the project folder (see section 5):
   `verkehr.webm` and `Bellevue_30_35.mp4`.

## 3. Run everything at once (acceptance check)

Double-click `run_wp0_checks.bat` (or type `run_wp0_checks.bat` in the project folder).
It first checks that `.venv`, `sumo` and `SUMO_HOME` exist, then runs steps 1 to 7 below without windows.
After each step it prints `OK` or `FAILED` and writes one text file per step into
`documentation\evidence\test_run\` (overview: `00_summary.txt`). This is the check that a new machine can reproduce the examples.

## 4. Run the examples one by one

Open a terminal in the project folder.

| Step | Command | Expected result |
|---|---|---|
| 1. Python basics | `.\.venv\Scripts\python.exe grundlagen.py` | `Fahrzeuge insgesamt: 30`, `Durchschnitt: 6.0`, file `verkehrsdaten.csv` |
| 2. Show a video | `.\.venv\Scripts\python.exe video_test.py verkehr.webm` | Video window, press `q` to stop, number of frames |
| 3. Check videos, draw count line | `.\.venv\Scripts\python.exe video_check.py` | Frame counts and two images `documentation\evidence\count_line_*.png` |
| 4. First SUMO run | `sumo-gui -c sumo\hello\hello.sumocfg` | Three cars drive over two edges; ends at 79 s |
| 5. TraCI test | `cd sumo\hello` then `..\..\.venv\Scripts\python.exe traci_test.py` | Time and vehicle IDs for 80 steps |
| 6. DLR tutorial | `cd sumo\traci_tutorial` then `..\..\.venv\Scripts\python.exe runner.py` | Crossing with traffic light; `tripinfo.xml` is written |
| 7. Tutorial summary | `..\..\.venv\Scripts\python.exe auswertung_tripinfo.py` | Vehicles and mean waiting time per route |
| 8. My controller | `..\..\.venv\Scripts\python.exe mein_controller.py` | 120 steps; message `Fahrzeug erkannt: Ampelwechsel!` when the sensor sees a vehicle |

Without a window: add `nogui` to `traci_test.py` and `mein_controller.py`, and `--nogui` to `runner.py`.

Check that the hand-written SUMO input files build the network:

    netconvert -n sumo\hello\hello.nod.xml -e sumo\hello\hello.edg.xml -o hello_check.net.xml

## 5. Videos

| Local file | Source | Terms |
|---|---|---|
| `Bellevue_30_35.mp4` | City of Bellevue Traffic Video Dataset, https://github.com/City-of-Bellevue/TrafficVideoDataset , original `Bellevue_150th_SE38th__2017-09-10_18-08-24.mp4` (150th Ave / SE 38th St, 10 Sep 2017), minutes 30:00–35:00 cut with ffmpeg | "made available for research purposes" (dataset README) |
| `verkehr.webm` | Wikimedia Commons, `File:Motorway_A40_-_on_bridge_above_the_traffic.webm`, recorded by Kathinka Engels, A40 Dortmund, 6 April 2018 (Sounds of Changes) | CC BY 4.0 (project page) |

Videos are not stored in Git. Only vehicles are of interest; no faces or number plates are processed.
Details and open questions: `documentation/sources_and_ai_use.md`.

## 6. Sources and notes

- Python tutorial https://docs.python.org/3/tutorial/ · NumPy https://numpy.org/doc/stable/ ·
  OpenCV-Python tutorials https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html
- SUMO "Hello SUMO" https://sumo.dlr.de/docs/Tutorials/Hello_SUMO.html · TraCI https://sumo.dlr.de/docs/TraCI.html ·
  TraCI4Traffic Lights https://sumo.dlr.de/docs/Tutorials/TraCI4Traffic_Lights.html
- `runner.py` and the files in `sumo/traci_tutorial/data/` are copied unchanged from the official tutorial
  (EPL-2.0 / GPL-2.0-or-later, see the header of `runner.py`).
- `mein_controller.py` uses the same decision rule as the tutorial (sensor sees a vehicle -> switch to yellow).
  It has no minimum green time, no maximum waiting time and no fairness rule. These belong to WP6.
- AI tools used (ChatGPT, Claude) and what they did: `documentation/sources_and_ai_use.md`.
