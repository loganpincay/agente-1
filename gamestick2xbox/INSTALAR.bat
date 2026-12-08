@echo off
echo === Instalando dependencias (necesitas Python 3.9+ con "Add to PATH") ===
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo.
echo vgamepad instala el driver ViGEmBus; si pide permiso, acepta y reinicia la PC.
pause
