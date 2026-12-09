@echo off
cd /d "%~dp0"
set SDL_GAMECONTROLLER_IGNORE_DEVICES=
set PY=python
where python >nul 2>&1 || set PY=py
%PY% gamestick2xbox.py run
echo.
cmd /k
