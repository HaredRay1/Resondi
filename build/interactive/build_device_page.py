"""Build the interactive 3D page of the version 2.0 device (user, 20 Dec 2026; made with the `visualize` skill).

    python build/interactive/build_device_page.py   -> interactive/Resondi-Prototype-3D.html

One self-contained file: the model, the 3D library (three.js 0.170, MIT) and the font (Poppins, OFL) are all inside it,
so it opens by double-click with no internet. Model: build/dev2/export_glb.py. Prices come from build/fig/bom_v2.py,
and the build stops if the parts on the page do not add up to that total.
"""
import base64
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "build", "fig"))
import bom_v2  # noqa: E402

# part on the page -> lines of the bill of materials
BOM = {
    "sensor": ["Acoustic stethoscope set", "22 AWG stranded wires (lot)"],
    "battery": ["10,000 mAh Li-ion battery"],
    "sd": ["32 GB microSD card", "MicroSD card module"],
    "case": ["3D-printed PLA enclosure"],
    "esp": ["ESP32 30-pin board"],
    "lcd": ["20 × 4 LCD with I²C adapter"],
    "mic": ["INMP441 MEMS microphone"],
    "boost": ["LM2577 boost converter"],
    "buttons": ["Push buttons"],
    "board": ["7 × 9 cm FR4 circuit board"],
    "rocker": ["Power rocker switch"],
    "screws": ["M3 bolts and brass inserts (lot)"],
    "leds": ["5 mm LEDs", "220 Ω resistors"],
}
line = {n: q * p for n, q, p, _ in bom_v2.ITEMS}
used = [n for v in BOM.values() for n in v]
assert sorted(used) == sorted(line), set(line) ^ set(used)
price = {k: sum(line[n] for n in v) for k, v in BOM.items()}
assert abs(sum(price.values()) - bom_v2.TOTAL) < 1e-9


def b64(*p):
    return base64.b64encode(open(os.path.join(HERE, *p), "rb").read()).decode()


def js(name, *subs):
    t = open(os.path.join(HERE, "vendor", name), encoding="utf-8").read()
    for a, b in subs:
        assert a in t, (name, a)
        t = t.replace(a, b)
    return "data:text/javascript;base64," + base64.b64encode(t.encode()).decode()


imports = {"imports": {
    "three": js("three.module.min.js"),
    "orbit": js("OrbitControls.js"),
    "bgu": js("BufferGeometryUtils.js"),
    "gltf": js("GLTFLoader.js", ("'../utils/BufferGeometryUtils.js'", "'bgu'")),
    "room": js("RoomEnvironment.js"),
}}
RANGE = {"latin": "U+0000-00FF,U+2000-206F,U+2122,U+2212", "latin-ext": "U+0100-02BA,U+20A0-20C0"}
fonts = "\n".join(
    f"@font-face{{font-family:Poppins;font-weight:{w};font-display:swap;unicode-range:{RANGE[s]};"
    f"src:url(data:font/woff2;base64,{b64('vendor', f'{s}-{w}.woff2')}) format('woff2')}}"
    for w in (400, 500, 600, 700) for s in RANGE)

page = open(os.path.join(HERE, "device.html"), encoding="utf-8").read()
for k, v in {"/*FONTS*/": fonts, "__IMPORTS__": json.dumps(imports), "__PRICES__": json.dumps(price),
             "__TOTAL__": f"{bom_v2.TOTAL:,.0f}", "__GLB__": b64("resondi-v2.glb")}.items():
    assert k in page, k
    page = page.replace(k, v)
out = os.path.join(ROOT, "interactive", "Resondi-Prototype-3D.html")
open(out, "w", encoding="utf-8", newline="\n").write(page)
print("wrote", out, f"{os.path.getsize(out) / 1e6:.1f} MB")
