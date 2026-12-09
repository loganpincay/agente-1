@echo off
cd /d "%~dp0"
set PY=python
where python >nul 2>&1 || set PY=py
%PY% gamestick2xbox.py monitor
echo.
echo ===== Si ves un error arriba, mandame una captura =====
cmd /k
