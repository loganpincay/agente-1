# GameStick → Xbox 360

Convierte tus mandos genéricos de Game Stick (receptor USB 2.4G) en mandos
**Xbox 360 virtuales (XInput)**, que cualquier juego de PC reconoce.
Soporta 2 mandos a la vez (jugador 1 y 2).

## Por qué los juegos no los reconocen
Estos mandos salen como "HID genérico" (DirectInput). La mayoría de juegos
modernos solo entienden XInput (Xbox). Este programa hace de traductor.

## Instalación (Windows 10/11)
1. Instala Python 3.9+ desde python.org (marca **Add Python to PATH**).
2. Doble clic en `INSTALAR.bat` (instala pygame y vgamepad + driver ViGEmBus).
   Acepta los permisos y reinicia si lo pide.
3. Enchufa los receptores y enciende los mandos.
4. Verifica: `python gamestick2xbox.py list` debe mostrar tus mandos.
   (También puedes mirar `Win+R` → `joy.cpl`.)
5. Doble clic en `CONFIGURAR.bat`: te pide presionar cada botón (se hace una
   sola vez; sirve para los 2 mandos si son del mismo modelo).
6. Doble clic en `INICIAR.bat` y **deja la ventana abierta** mientras juegas.
   Prueba en `joy.cpl` o en el juego: aparecerán 2 "Xbox 360 Controller".

## Si no aparece ningún mando
- Prueba otro puerto USB, sin hub.
- Muchos mandos tienen modos; mantén 3 s combinaciones como HOME+X
  (modo Xbox/XInput), HOME+A o HOME+B hasta que cambie la luz.
  Si ya hay un modo "Xbox/X-input", quizá no necesites este programa.
- `python gamestick2xbox.py monitor` muestra en vivo qué envía el mando.

## Notas
- Si un juego recibe doble input (mando real + virtual), activa en Steam
  "Ocultar mando físico" o usa HidHide.
- Herramientas alternativas: Steam Input (agregar juego a Steam), x360ce, reWASD.
- Mapeo guardado en `mapeo.json` (se crea al configurar).
