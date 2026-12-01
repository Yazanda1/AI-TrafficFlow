@echo off
REM run_wp0_checks.bat
REM WP0: runs all examples without windows, checks for errors and saves the output as evidence.
REM Start: double-click this file, or type run_wp0_checks.bat in the project folder.
REM Each step writes one text file to documentation\evidence\test_run\
REM "errorlevel 1" means: the last program ended with an error code.

cd /d "%~dp0"
set PY=%~dp0.venv\Scripts\python.exe
set OUT=%~dp0documentation\evidence\test_run
set SUMMARY=%OUT%\00_summary.txt
set PYTHONIOENCODING=utf-8
set ERRORS=0
if not exist "%OUT%" mkdir "%OUT%"

REM ---- Checks before the start ----
if not exist "%PY%" (
  echo ERROR: .venv not found. Create it first: see README, section 2.
  pause
  exit /b 1
)
where sumo > nul 2>&1
if errorlevel 1 (
  echo ERROR: sumo not found. Install SUMO and open a new terminal: see README, section 2.
  pause
  exit /b 1
)
if not defined SUMO_HOME (
  echo ERROR: SUMO_HOME is not set. The SUMO installer sets it: see README, section 2.
  pause
  exit /b 1
)

echo WP0 checks, %DATE% %TIME% > "%SUMMARY%"

echo 0/7 Environment
echo Date: %DATE% %TIME% > "%OUT%\00_environment.txt"
"%PY%" --version >> "%OUT%\00_environment.txt" 2>&1
"%PY%" -m pip freeze >> "%OUT%\00_environment.txt" 2>&1
sumo --version >> "%OUT%\00_environment.txt" 2>&1
git --version >> "%OUT%\00_environment.txt" 2>&1
echo SUMO_HOME="%SUMO_HOME%" >> "%OUT%\00_environment.txt"

echo 1/7 Python basics (lists, function, NumPy, CSV)
"%PY%" grundlagen.py > "%OUT%\01_python_basics.txt" 2>&1
if errorlevel 1 (echo    FAILED & echo 1 Python basics: FAILED >> "%SUMMARY%" & set /a ERRORS+=1) else (echo    OK & echo 1 Python basics: OK >> "%SUMMARY%")
type verkehrsdaten.csv >> "%OUT%\01_python_basics.txt"

echo 2/7 OpenCV video check and count lines
"%PY%" video_check.py > "%OUT%\02_video_check.txt" 2>&1
if errorlevel 1 (echo    FAILED - video missing? & echo 2 Video check: FAILED >> "%SUMMARY%" & set /a ERRORS+=1) else (echo    OK & echo 2 Video check: OK >> "%SUMMARY%")

echo 3/7 SUMO hello simulation
sumo -c sumo\hello\hello.sumocfg --duration-log.statistics true > "%OUT%\03_sumo_hello.txt" 2>&1
if errorlevel 1 (echo    FAILED & echo 3 SUMO hello: FAILED >> "%SUMMARY%" & set /a ERRORS+=1) else (echo    OK & echo 3 SUMO hello: OK >> "%SUMMARY%")

echo 4/7 netconvert check of hello.nod.xml and hello.edg.xml
netconvert -n sumo\hello\hello.nod.xml -e sumo\hello\hello.edg.xml -o "%OUT%\hello_rebuilt.net.xml" > "%OUT%\04_netconvert_hello.txt" 2>&1
if errorlevel 1 (echo    FAILED & echo 4 netconvert: FAILED >> "%SUMMARY%" & set /a ERRORS+=1) else (echo    OK & echo 4 netconvert: OK >> "%SUMMARY%")

echo 5/7 TraCI test (hello network)
cd sumo\hello
"%PY%" traci_test.py nogui > "%OUT%\05_traci_test.txt" 2>&1
if errorlevel 1 (echo    FAILED & echo 5 TraCI test: FAILED >> "%SUMMARY%" & set /a ERRORS+=1) else (echo    OK & echo 5 TraCI test: OK >> "%SUMMARY%")
cd /d "%~dp0"

echo 6/7 Official DLR TraCI tutorial (runs until all vehicles have left)
cd sumo\traci_tutorial
"%PY%" runner.py --nogui > "%OUT%\06_dlr_tutorial.txt" 2>&1
if errorlevel 1 (echo    FAILED & echo 6 DLR tutorial: FAILED >> "%SUMMARY%" & set /a ERRORS+=1) else (echo    OK & echo 6 DLR tutorial: OK >> "%SUMMARY%")
"%PY%" auswertung_tripinfo.py > "%OUT%\06_dlr_tutorial_summary.txt" 2>&1

echo 7/7 Own sensor-based controller
"%PY%" mein_controller.py nogui > "%OUT%\07_own_controller.txt" 2>&1
if errorlevel 1 (echo    FAILED & echo 7 Own controller: FAILED >> "%SUMMARY%" & set /a ERRORS+=1) else (echo    OK & echo 7 Own controller: OK >> "%SUMMARY%")
copy /y data\cross.out "%OUT%\07_own_controller_detector.xml" > nul
REM Extra check: the sensor must have switched the traffic light at least once
findstr /c:"Fahrzeug erkannt" "%OUT%\07_own_controller.txt" > nul
if errorlevel 1 (echo    FAILED - no traffic-light switch found & echo 7 Switch by sensor: FAILED >> "%SUMMARY%" & set /a ERRORS+=1) else (echo    OK - traffic-light switch found & echo 7 Switch by sensor: OK >> "%SUMMARY%")
cd /d "%~dp0"

echo.
echo Errors: %ERRORS% >> "%SUMMARY%"
if %ERRORS%==0 (echo All checks passed.) else (echo %ERRORS% check[s] failed. See documentation\evidence\test_run)
echo Results are in documentation\evidence\test_run
pause
