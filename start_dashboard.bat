@echo off
title Nepali House Drawing - dashboard
cd /d "%~dp0"
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
  echo The dashboard parts are not installed yet - running install.bat first...
  call install.bat
)
echo.
echo  Starting the dashboard. Your browser will open at http://localhost:8501
echo  Keep this black window open while you use the dashboard. Close it to stop.
echo.
start "" cmd /c "timeout /t 4 >nul & start http://localhost:8501"
python -m streamlit run dashboard.py
pause
