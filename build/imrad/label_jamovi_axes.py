"""Add y-axis titles to the two jamovi descriptives plots (5 Dec 2026, reviewer: the axes had no titles).

jmv's paired-samples plot has no option for an axis title, so the title is drawn onto the PNG that
jamovi_figures.R saves: the image is widened on the left and the title written there, rotated. The file is
marked in its PNG metadata, so running this twice changes nothing; re-running the R script removes the mark
and this script must be run again after it.

    python build/imrad/label_jamovi_axes.py
"""
import os

from PIL import Image, ImageDraw, ImageFont
from PIL.PngImagePlugin import PngInfo

FIGS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "figures"))
LABELS = {"j1_cv_folds.png": "Balanced accuracy (%)",
          "j2_cv_patients.png": "Cycles classified correctly (%)"}
MARK = "resondi-ylabel"


def label(name, text):
    path = os.path.join(FIGS, name)
    im = Image.open(path)
    if im.info.get(MARK):
        return "already labelled"
    im = im.convert("RGB")
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 36)
    pad = 72
    out = Image.new("RGB", (im.width + pad, im.height), "white")
    out.paste(im, (pad, 0))
    box = font.getbbox(text)
    w, h = box[2] - box[0], box[3] - box[1]
    tag = Image.new("RGB", (w + 8, h + 12), "white")
    ImageDraw.Draw(tag).text((4 - box[0], 6 - box[1]), text, font=font, fill="#333333")
    tag = tag.rotate(90, expand=True)
    plot_mid = int(im.height * 0.47)            # the plot area sits above the category labels
    out.paste(tag, (10, plot_mid - tag.height // 2))
    meta = PngInfo()
    meta.add_text(MARK, text)
    out.save(path, pnginfo=meta, dpi=im.info.get("dpi", (220, 220)))
    return "labelled"


if __name__ == "__main__":
    for n, t in LABELS.items():
        print(n, label(n, t))
