@echo off
cd /d "%~dp0"
py -3 SAILU_Convertisseur.py
if errorlevel 1 (
  echo.
  echo Impossible de lancer le convertisseur.
  echo Verifie que Python 3 est installe et que FFmpeg est disponible.
  pause
)
