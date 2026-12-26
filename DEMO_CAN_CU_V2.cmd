@echo off
chcp 65001 >nul
cd /d "%~dp0"
title DT151 - Quy trinh can cu V2
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" "scripts\evidence_workflow.py" --demo %*
) else (
  py -3 "scripts\evidence_workflow.py" --demo %*
)
if errorlevel 1 echo Demo gap loi. Xem thong bao phia tren.
echo.
pause
