#!/usr/bin/env python3
"""
GameStick -> Xbox 360 (XInput)
==============================
Lee tus mandos genéricos (receptor 2.4G de Game Stick) y crea un mando
virtual de Xbox 360 por cada uno, que TODOS los juegos de PC reconocen.

Comandos:
  python gamestick2xbox.py list      -> muestra los mandos detectados
  python gamestick2xbox.py monitor   -> muestra en vivo botones/ejes (diagnóstico)
  python gamestick2xbox.py map       -> asistente: te pide presionar cada botón
  python gamestick2xbox.py run       -> convierte los mandos en mandos Xbox 360
"""
import json
import os
import sys
import time

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
# Este programa SI debe ver los mandos reales aunque el juego los ignore.
for _k in ("SDL_GAMECONTROLLER_IGNORE_DEVICES", "SDL_GAMECONTROLLER_IGNORE_DEVICES_EXCEPT"):
    os.environ.pop(_k, None)
import pygame

CONFIG = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "mapeo.json")
DEADZONE = 0.12

# (clave, texto que se le muestra al usuario, tipo)  tipo: btn | stick | trig
TARGETS = [
    ("A", "botón A (abajo)", "btn"),
    ("B", "botón B (derecha)", "btn"),
    ("X", "botón X (izquierda)", "btn"),
    ("Y", "botón Y (arriba)", "btn"),
    ("LB", "bumper izquierdo (LB / L1)", "btn"),
    ("RB", "bumper derecho (RB / R1)", "btn"),
    ("LT", "gatillo izquierdo (LT / L2)", "trig"),
    ("RT", "gatillo derecho (RT / R2)", "trig"),
    ("BACK", "botón BACK / SELECT", "btn"),
    ("START", "botón START", "btn"),
    ("GUIDE", "botón HOME / Guía (opcional)", "btn"),
    ("L3", "presionar stick izquierdo (L3)", "btn"),
    ("R3", "presionar stick derecho (R3)", "btn"),
    ("DUP", "cruceta ARRIBA", "btn"),
    ("DDOWN", "cruceta ABAJO", "btn"),
    ("DLEFT", "cruceta IZQUIERDA", "btn"),
    ("DRIGHT", "cruceta DERECHA", "btn"),
    ("LX", "stick izquierdo a la DERECHA", "stick"),
    ("LY", "stick izquierdo ARRIBA", "stick"),
    ("RX", "stick derecho a la DERECHA", "stick"),
    ("RY", "stick derecho ARRIBA", "stick"),
    # Solo si el stick derecho de tu mando manda BOTONES (modo digital):
    ("RXP", "[SOLO SI TU STICK DERECHO MANDA BOTONES] stick derecho a la DERECHA", "btn"),
    ("RXN", "[SOLO SI TU STICK DERECHO MANDA BOTONES] stick derecho a la IZQUIERDA", "btn"),
    ("RYP", "[SOLO SI TU STICK DERECHO MANDA BOTONES] stick derecho ARRIBA", "btn"),
    ("RYN", "[SOLO SI TU STICK DERECHO MANDA BOTONES] stick derecho ABAJO", "btn"),
]
OPTIONAL = {"GUIDE", "LT", "RT", "L3", "R3", "RX", "RY", "LX", "LY",
            "RXP", "RXN", "RYP", "RYN"}


# ----------------------------------------------------------------- utilidades
def init():
    pygame.init()
    pygame.joystick.init()


def is_virtual(j):
    """Ignora mandos 'Xbox' (los virtuales que crea este mismo programa)."""
    return "xbox" in j.get_name().lower()


def open_pads():
    pads = []
    for i in range(pygame.joystick.get_count()):
        j = pygame.joystick.Joystick(i)
        j.init()
        if not is_virtual(j):
            pads.append(j)
    return pads


def snapshot(j):
    return {
        "b": [j.get_button(i) for i in range(j.get_numbuttons())],
        "a": [j.get_axis(i) for i in range(j.get_numaxes())],
        "h": [j.get_hat(i) for i in range(j.get_numhats())],
    }


def load_cfg():
    if os.path.exists(CONFIG):
        with open(CONFIG, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_cfg(cfg):
    with open(CONFIG, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)


# ------------------------------------------------------------------- comandos
def cmd_list():
    init()
    pads = open_pads()
    if not pads:
        print("No se detecta ningún mando.\n"
              "- Enchufa el receptor USB y enciende el mando.\n"
              "- Prueba otro puerto USB (mejor directo a la PC, no a un hub).\n"
              "- Muchos mandos tienen combinación para cambiar de modo\n"
              "  (ej. mantener HOME+X, o HOME+A, o HOME+B 3 segundos).\n"
              "- Revisa en Windows: Win+R -> joy.cpl")
        return
    for i, j in enumerate(pads):
        print(f"[{i}] {j.get_name()}  botones={j.get_numbuttons()} "
              f"ejes={j.get_numaxes()} cruces(hat)={j.get_numhats()}")


def cmd_monitor():
    init()
    pads = open_pads()
    if not pads:
        return cmd_list()
    print("Mueve sticks / presiona botones. Ctrl+C para salir.\n")
    last = {}
    try:
        while True:
            pygame.event.pump()
            for i, j in enumerate(pads):
                s = snapshot(j)
                pressed = [n for n, v in enumerate(s["b"]) if v]
                axes = [f"{n}:{v:+.2f}" for n, v in enumerate(s["a"]) if abs(v) > 0.05]
                hats = [f"{n}:{v}" for n, v in enumerate(s["h"]) if v != (0, 0)]
                line = f"Mando {i}  botones={pressed} ejes={axes} hats={hats}"
                if last.get(i) != line:
                    print(line)
                    last[i] = line
            time.sleep(0.02)
    except KeyboardInterrupt:
        pass


def wait_release(j):
    while True:
        pygame.event.pump()
        s = snapshot(j)
        if not any(s["b"]) and all(h == (0, 0) for h in s["h"]):
            return
        time.sleep(0.02)


def detect(j, kind, base):
    """Espera una acción y devuelve la especificación detectada (o 'skip')."""
    t0 = time.time()
    while True:
        pygame.event.pump()
        s = snapshot(j)
        for i, v in enumerate(s["b"]):
            if v and kind != "stick":
                return {"t": "b", "i": i}
        for i, v in enumerate(s["h"]):
            if v != (0, 0) and kind != "stick":
                return {"t": "h", "i": i, "x": v[0], "y": v[1]}
        for i, v in enumerate(s["a"]):
            if abs(v - base["a"][i]) > 0.6:
                return {"t": "a", "i": i, "base": round(base["a"][i], 3),
                        "press": round(v, 3)}
        # saltar con Enter en consola no es posible sin bloquear: 8 s = omitir
        if time.time() - t0 > 12:
            return "skip"
        time.sleep(0.01)


def cmd_map():
    init()
    pads = open_pads()
    if not pads:
        return cmd_list()
    print("Mandos detectados:")
    for i, j in enumerate(pads):
        print(f"  [{i}] {j.get_name()}")
    n = input("¿Cuál quieres configurar? (número, Enter = 0): ").strip()
    j = pads[int(n) if n else 0]
    print(f"\nConfigurando: {j.get_name()}")
    print("Suelta todo y deja los sticks en el centro...")
    time.sleep(1.5)
    pygame.event.pump()
    base = snapshot(j)
    mapping = {}
    for key, text, kind in TARGETS:
        print(f"\n>> Presiona: {text}" + (" (si no tiene, espera 12 s para omitir)"
                                          if key in OPTIONAL else ""))
        spec = detect(j, kind, base)
        if spec == "skip":
            print("   omitido")
            continue
        mapping[key] = spec
        print(f"   OK -> {spec}")
        wait_release(j)
        # espera a que el eje vuelva al centro
        t0 = time.time()
        while time.time() - t0 < 2:
            pygame.event.pump()
            s = snapshot(j)
            if all(abs(a - b) < 0.3 for a, b in zip(s["a"], base["a"])):
                break
            time.sleep(0.02)
    cfg = load_cfg()
    cfg[j.get_name()] = mapping
    save_cfg(cfg)
    print(f"\nGuardado en {CONFIG}. El mapeo vale para todos los mandos del mismo modelo.")
    print("Ahora ejecuta:  python gamestick2xbox.py run")


# -------------------------------------------------------------- lectura de spec
def read_spec(spec, s, signed=False):
    """Devuelve 0..1 (o -1..1 si signed) según la especificación guardada."""
    if not spec:
        return 0.0
    t = spec["t"]
    try:
        if t == "b":
            return 1.0 if s["b"][spec["i"]] else 0.0
        if t == "h":
            hx, hy = s["h"][spec["i"]]
            ok = (spec["x"] == 0 or hx == spec["x"]) and (spec["y"] == 0 or hy == spec["y"])
            return 1.0 if ok else 0.0
        if t == "a":
            span = spec["press"] - spec["base"]
            if abs(span) < 1e-3:
                return 0.0
            v = (s["a"][spec["i"]] - spec["base"]) / span
            return max(-1.0, min(1.0, v)) if signed else max(0.0, min(1.0, v))
    except IndexError:
        return 0.0
    return 0.0


def default_map():
    """Mapeo por defecto típico de mandos genéricos (por si no corres 'map')."""
    b = lambda i: {"t": "b", "i": i}
    ax = lambda i, d=1: {"t": "a", "i": i, "base": 0.0, "press": float(d)}
    hat = lambda x, y: {"t": "h", "i": 0, "x": x, "y": y}
    return {
        "A": b(0), "B": b(1), "X": b(2), "Y": b(3), "LB": b(4), "RB": b(5),
        "BACK": b(6), "START": b(7), "L3": b(8), "R3": b(9),
        "DUP": hat(0, 1), "DDOWN": hat(0, -1), "DLEFT": hat(-1, 0), "DRIGHT": hat(1, 0),
        "LX": ax(0), "LY": ax(1, -1), "RX": ax(2), "RY": ax(3, -1),
    }


# ------------------------------------------------------------------------ run
def cmd_run():
    try:
        import vgamepad as vg
    except Exception as e:  # noqa: BLE001
        print("Falta 'vgamepad' o el driver ViGEmBus (solo Windows).\n"
              "Ejecuta INSTALAR.bat o lee el README.\nDetalle:", e)
        return
    B = vg.XUSB_BUTTON
    btn_map = {
        "A": B.XUSB_GAMEPAD_A, "B": B.XUSB_GAMEPAD_B, "X": B.XUSB_GAMEPAD_X,
        "Y": B.XUSB_GAMEPAD_Y, "LB": B.XUSB_GAMEPAD_LEFT_SHOULDER,
        "RB": B.XUSB_GAMEPAD_RIGHT_SHOULDER, "BACK": B.XUSB_GAMEPAD_BACK,
        "START": B.XUSB_GAMEPAD_START, "GUIDE": B.XUSB_GAMEPAD_GUIDE,
        "L3": B.XUSB_GAMEPAD_LEFT_THUMB, "R3": B.XUSB_GAMEPAD_RIGHT_THUMB,
        "DUP": B.XUSB_GAMEPAD_DPAD_UP, "DDOWN": B.XUSB_GAMEPAD_DPAD_DOWN,
        "DLEFT": B.XUSB_GAMEPAD_DPAD_LEFT, "DRIGHT": B.XUSB_GAMEPAD_DPAD_RIGHT,
    }
    init()
    cfg = load_cfg()
    active = {}  # instance_id -> (joystick, virtual pad, mapping, prev_buttons)

    def attach(device_index):
        j = pygame.joystick.Joystick(device_index)
        j.init()
        if is_virtual(j):
            return  # no re-convertir los mandos Xbox virtuales (evita bucle)
        if len(active) >= 4:
            print("(!) Máximo 4 mandos Xbox virtuales.")
            return
        m = cfg.get(j.get_name())
        if not m:
            print(f"(!) '{j.get_name()}' sin mapeo guardado: uso el predeterminado. "
                  "Corre 'map' si los botones no coinciden.")
            m = default_map()
        active[j.get_instance_id()] = (j, vg.VX360Gamepad(), m)
        print(f"+ Mando conectado: {j.get_name()}  ->  Xbox 360 virtual #{len(active)}")

    for i in range(pygame.joystick.get_count()):
        attach(i)
    if not active:
        print("Esperando mandos... (enciéndelos / conecta los receptores)")
    print("Corriendo. Cierra esta ventana o Ctrl+C para detener.\n")

    try:
        while True:
            for ev in pygame.event.get():
                if ev.type == pygame.JOYDEVICEADDED:
                    attach(ev.device_index)
                elif ev.type == pygame.JOYDEVICEREMOVED:
                    if ev.instance_id in active:
                        print("- Mando desconectado")
                        del active[ev.instance_id]
            for j, pad, m in active.values():
                s = snapshot(j)
                for key, xb in btn_map.items():
                    if read_spec(m.get(key), s) > 0.5:
                        pad.press_button(xb)
                    else:
                        pad.release_button(xb)

                def stick(kx, ky):
                    x = read_spec(m.get(kx), s, True)
                    y = read_spec(m.get(ky), s, True)
                    if kx == "RX":  # stick derecho digital (botones)
                        x += read_spec(m.get("RXP"), s) - read_spec(m.get("RXN"), s)
                        y += read_spec(m.get("RYP"), s) - read_spec(m.get("RYN"), s)
                        x = max(-1.0, min(1.0, x))
                        y = max(-1.0, min(1.0, y))
                    x = 0.0 if abs(x) < DEADZONE else x
                    y = 0.0 if abs(y) < DEADZONE else y
                    return x, y

                pad.left_joystick_float(*stick("LX", "LY"))
                pad.right_joystick_float(*stick("RX", "RY"))
                pad.left_trigger_float(read_spec(m.get("LT"), s))
                pad.right_trigger_float(read_spec(m.get("RT"), s))
                pad.update()
            time.sleep(0.004)
    except KeyboardInterrupt:
        pass


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    {"list": cmd_list, "monitor": cmd_monitor, "map": cmd_map, "run": cmd_run}.get(
        cmd, lambda: print(__doc__))()


if __name__ == "__main__":
    main()
