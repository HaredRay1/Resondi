"""App screen figures for the IMRaD and Chapter 4 (user, 18 Nov 2026: "they have the app ui in the results and discussion").

Retaken 5 Dec 2026 after the safety-gating publish (user: "retake the app screenshots after publishing"). The raw
screens were captured from resondi.base44.app at phone size (375 x 812 CSS pixels, device scale 3, so 1125 x 2436 PNG)
and are kept in Downloads/Resondi-private/app-screens-raw/ (private: they show account and patient names). This script
masks every name, age, sex and file name and writes three phone-frame panels to figures/:

    ui1_patient.png       welcome, patient dashboard, full exam, lung guide, heart guide
    ui2_records.png       device transfer, history, recording after review, recording held for re-review, trends
    ui3_practitioner.png  practitioner dashboard, patient record, heart recording review, exercise approval

The 18 Nov raw screens (pre-redesign look) are still in the raw folder but no longer used. The administrator
screen was not retaken (no administrator account is signed in on the work browser), so Figure (e) of the old
practitioner panel was dropped.

Three screens retaken again on the evening of 5 Dec 2026 after the wording fixes were published (checkpoint
6b13e78b; app-changes/app-fixes-2026-12-05.md): the device transfer page (no AUSCULTA example file name), Trends
("Score change · Higher score") and the practitioner's patient record ("AI flag" instead of "Severity"). They are
the "-2026-12-05b" files; the afternoon versions stay in the raw folder, unused.

    python build/app_ui/make_ui_figures.py
"""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RAW = os.path.normpath(os.path.join(ROOT, "..", "Resondi-private", "app-screens-raw"))
OUT = os.path.join(ROOT, "figures")
CSS_W, CSS_H = 375, 812          # capture viewport, CSS pixels
OUT_SCALE = 2.4                  # each phone screen is drawn at 900 x 1949 px (about 300 dpi at the printed size)
FONT_B = "C:/Windows/Fonts/segoeuib.ttf"
FONT_R = "C:/Windows/Fonts/segoeui.ttf"
FONT_SERIF = "C:/Windows/Fonts/times.ttf"
INK = (43, 29, 36)
D = "-2026-12-05.png"
DB = "-2026-12-05b.png"     # retaken after the evening wording fixes

# Masks in CSS pixels of the 375 x 812 viewport: (box, replacement text or None, font size in CSS px, bold, colour)
MASKS = {
    "31-pract-dashboard" + D: [((76, 694, 170, 717), "Patient", 15, False, INK),
                               (("circle", 49, 714, 18.5), "P", 15, False, (175, 30, 100))],
    "29-pat-held" + D: [((25, 243, 350, 274), "Recorded file: (name masked)", 10, False, (120, 100, 110))],
    "32-pract-patient" + DB: [((30, 172, 200, 194), "Patient", 17, False, INK),
                             ((30, 199, 200, 219), None, 0, False, INK)],
}

PANELS = {
    "ui1_patient.png": [("21-welcome" + D, "(a) Welcome"),
                        ("22-pat-dashboard" + D, "(b) Patient dashboard"),
                        ("23-pat-full-exam" + D, "(c) Full examination"),
                        ("24-pat-lung-guide" + D, "(d) Lung Mode guide"),
                        ("25-pat-heart-guide" + D, "(e) Heart Mode guide")],
    "ui2_records.png": [("26-pat-device-transfer" + DB, "(a) Transfer from device"),
                        ("27-pat-history" + D, "(b) History"),
                        ("28-pat-reviewed-heart" + D, "(c) Result after review"),
                        ("29-pat-held" + D, "(d) Result held for review"),
                        ("30-pat-trends" + DB, "(e) Trends over time")],
    "ui3_practitioner.png": [("31-pract-dashboard" + D, "(a) Practitioner dashboard"),
                             ("32-pract-patient" + DB, "(b) Patient record"),
                             ("33-pract-heart-review" + D, "(c) Heart recording review"),
                             ("34-pract-exercises" + D, "(d) Exercise approval")],
}


def masked(name):
    im = Image.open(os.path.join(RAW, name)).convert("RGB")
    k = im.width / CSS_W                                    # device scale of the capture (3)
    d = ImageDraw.Draw(im)
    for shape, text, size, bold, ink in MASKS.get(name, []):
        if shape[0] == "circle":                            # an initials avatar: repaint the disc, centre the letter
            _, cx, cy, r = shape
            fill = im.getpixel((round((cx - r + 4) * k), round(cy * k)))
            d.ellipse([round(v * k) for v in (cx - r, cy - r, cx + r, cy + r)], fill=fill)
            f = ImageFont.truetype(FONT_B if bold else FONT_R, round(size * k))
            d.text((cx * k, cy * k), text, font=f, fill=ink, anchor="mm")
            continue
        x0, y0, x1, y1 = shape
        box = tuple(round(v * k) for v in (x0, y0, x1, y1))
        bg = im.getpixel((box[0], box[1]))                  # colour at the box's own top-left corner
        d.rectangle(box, fill=bg)
        if text:
            f = ImageFont.truetype(FONT_B if bold else FONT_R, round(size * k))
            d.text((box[0] + 2 * k, (box[1] + box[3]) / 2), text, font=f, fill=ink, anchor="lm")
    w, h = round(CSS_W * OUT_SCALE), round(CSS_H * OUT_SCALE)
    return im.resize((w, h), Image.LANCZOS)


def phone(im):
    s = OUT_SCALE
    pad, r = round(9 * s), round(22 * s)
    w, h = im.width + 2 * pad, im.height + 2 * pad
    frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=(34, 30, 33))
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=r - pad, fill=255)
    frame.paste(im, (pad, pad), mask)
    return frame


def panel(items, out):
    s = OUT_SCALE
    phones = [phone(masked(f)) for f, _ in items]
    gap, cap_h, margin = round(24 * s), round(34 * s), round(10 * s)
    W = sum(p.width for p in phones) + gap * (len(phones) - 1) + 2 * margin
    H = phones[0].height + cap_h + 2 * margin
    canvas = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(canvas)
    f = ImageFont.truetype(FONT_SERIF, round(15 * s))
    x = margin
    for p, (_, cap) in zip(phones, items):
        canvas.paste(p, (x, margin), p)
        d.text((x + p.width / 2, margin + p.height + 8 * s), cap, font=f, fill=(30, 30, 30), anchor="ma")
        x += p.width + gap
    canvas.save(os.path.join(OUT, out), dpi=(300, 300))
    print("wrote", out, canvas.size)


if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for out, items in PANELS.items():
        if not only or out in only:
            panel(items, out)
