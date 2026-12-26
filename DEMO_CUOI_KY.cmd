@echo off
chcp 65001 >nul
cd /d "%~dp0"
title DT151 - Demo cai tien near-miss
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" "scripts\demo_near_miss_upgrade.py" %*
) else (
  py -3 "scripts\demo_near_miss_upgrade.py" %*
)
if errorlevel 1 echo Demo gap loi. Xem thong bao phia tren hoac mo ban du phong trong docs\near_miss_upgrade\demo.
echo.
pause
