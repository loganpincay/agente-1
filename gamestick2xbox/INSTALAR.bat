@echo off
cd /d "%~dp0"
set PY=python
where python >nul 2>&1 || set PY=py
%PY% -m pip install --upgrade pip & %PY% -m pip install -r requirements.txt
echo.
echo ===== Si ves un error arriba, mandame una captura =====
cmd /k
