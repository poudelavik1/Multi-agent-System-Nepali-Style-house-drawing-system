@echo off
title Nepali House Drawing - one-time setup
cd /d "%~dp0"
echo.
echo  Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
  echo.
  echo  Python is not installed or not on PATH.
  echo  Install it from https://www.python.org/downloads/  and TICK "Add python.exe to PATH".
  echo  Then double-click install.bat again.
  pause
  exit /b 1
)
python --version
echo.
echo  Installing the parts the program needs (needs internet, takes a few minutes)...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 (
  echo.
  echo  Something went wrong - see the red text above.
  pause
  exit /b 1
)
echo.
echo  SETUP COMPLETE. Double-click start_dashboard.bat to open the dashboard.
pause
