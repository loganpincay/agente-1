@echo off
chcp 65001 >nul
echo === APAGAR LA PC AUTOMATICAMENTE ===
set /p MIN=En cuantos MINUTOS quieres que se apague? 
set /a SEG=%MIN%*60
shutdown /a >nul 2>&1
shutdown /s /t %SEG%
echo.
echo Listo: la PC se apagara en %MIN% minutos.
echo Para cancelar, abre CANCELAR_APAGADO.bat
pause
