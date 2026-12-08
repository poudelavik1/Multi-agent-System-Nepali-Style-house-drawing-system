@echo off
title Nepali House Drawing
cd /d "%~dp0"
set "BRIEF=%~1"
if "%BRIEF%"=="" (
  echo.
  echo  Drag your house file ^(.yaml^) onto make_drawing.bat,
  echo  or type its name here, e.g. MY_HOUSE.yaml
  set /p "BRIEF=  House file: "
)
if not exist "%BRIEF%" (
  echo  File not found: %BRIEF%
  pause
  exit /b 1
)
echo.
echo  Designing your house - this can take 1 to 5 minutes...
echo.
python -m nepali_house "%BRIEF%" -o out --png
echo.
if exist out ( start "" "%~dp0out" )
echo  Finished. Your drawing (.dxf), picture (.png) and report (.md) are in the "out" folder.
pause
