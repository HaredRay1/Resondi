"""Revised copies of the team's Drive chapters 1-5 (4 Dec 2026), and a log of every change.

Input:  Resondi-private/chapters-drive-2026-12-04/C1..C5.docx (the Drive files as downloaded on 4 Dec; kept outside the
        shared folder because the original Chapter 4 holds other students' personal data)
Output: Final Papers/RESONDI - C1..C5.docx; chapters/Resondi-Chapters-1-5-Changes-2026-12-04.docx

    python build/chapters-dec/build.py
"""
import os
import re
import sys
import textwrap
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from engine2 import Ch  # noqa: E402
import c1, c2, c3, c4, c5  # noqa: E402
import chapter_fixes  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
SRC = os.path.normpath(os.path.join(ROOT, "..", "Resondi-private", "chapters-drive-2026-12-04"))
# 4 Dec 2026 (user): the final chapters live with the final IMRaD and research plan in one folder, Final Papers/; the change log stays in chapters/.
OUT = os.path.join(ROOT, "Final Papers")
LOGDIR = os.path.join(ROOT, "chapters")
PARADIGM = os.path.join(ROOT, "figures", "Resondi-Research-Paradigm-2026-12.png")

COLS = [
    ("Input", ["1. Specifications of the Resondi device and platform",
               "2. Lung sound recordings: ICBHI 2017, SPRSound, and Resondi recordings at seven standardized sites",
               "3. Heart sound recordings: CirCor DigiScope and Resondi recordings at five cardiac sites",
               "4. Recording quality: signal strength, clarity ratings, ambient noise in three settings",
               "5. Response times of connection, recording, quality assessment, preprocessing, classification",
               "6. Acceptance ratings of 27 end-user respondents"]),
    ("Process", ["1. Design and development of the smart stethoscope and web platform (Lung and Heart modes)",
                 "2. Preprocessing: 16 kHz, band-limiting, normalization, 1-second windows",
                 "3. MFCC, spectrogram and chromagram; three-branch CNN fusion model; heart timing and murmur models",
                 "4. Mean, SD, weighted mean, Cronbach's alpha; Wilson interval and exact binomial test",
                 "5. Balanced accuracy with patient bootstrap CIs; McNemar's exact and Wilcoxon signed-rank tests for added noise (0.05 level)"]),
    ("Output", ["1. A documented Resondi smart stethoscope and platform with guided auscultation at seven lung and five cardiac sites",
                "2. Recording quality and response times",
                "3. Performance of the lung and heart sound models",
                "4. Result of the hypothesis test on noise",
                "5. Level of end-user acceptance"]),
]


def draw_paradigm():
    fig, ax = plt.subplots(figsize=(10, 7.07))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7.07)
    ax.axis("off")
    for i, (head, items) in enumerate(COLS):
        x, w = 0.1 + i * 3.4, 2.9
        ax.text(x + w / 2, 6.72, head, ha="center", va="center", fontsize=17)
        ax.add_patch(FancyBboxPatch((x, 0.12), w, 6.25, boxstyle="round,pad=0.01,rounding_size=0.18",
                                    facecolor="white", edgecolor="black", linewidth=1.8))
        ax.text(x + 0.14, 6.2, "\n\n".join(textwrap.fill(t, 31) for t in items), ha="left", va="top", fontsize=9,
                linespacing=1.22)
        if i < 2:
            ax.add_patch(Polygon([[x + w + 0.08, 3.75], [x + w + 0.42, 3.3], [x + w + 0.08, 2.85]], closed=True, color="black"))
    fig.savefig(PARADIGM, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(fig)


def swap_paradigm(c):
    """Point the picture just above the paradigm caption at the redrawn diagram."""
    cap = c.find("Figure 2. The Conceptual Framework")
    el = cap._p.getprevious()
    while el is not None and not list(el.iter(qn("a:blip"))):
        el = el.getprevious()
    blips = list(el.iter(qn("a:blip")))
    assert blips, "paradigm picture not found"
    new, _ = c.d.part.get_or_add_image(PARADIGM)
    blips[0].set(qn("r:embed"), new)
    c.sec("Research Paradigm")
    c.log.append((c.section, "Replaced", "Figure 4 input-process-output diagram (six sites, thirty participants, t-test, "
                  "McNemar on classification errors, Mel-spectrogram).", "Redrawn diagram in the same three-column layout, "
                  "showing the study as carried out.", "The old figure repeated the errors in the text."))


def clip(s, n=300):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0] + " …"


def log_doc(chapters, path):
    d = Document()
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(10)
    s = d.sections[0]
    s.orientation = WD_ORIENT.LANDSCAPE
    s.page_width, s.page_height = s.page_height, s.page_width
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(s, side, Inches(0.6))
    ROSE = RGBColor(0x8E, 0x2A, 0x52)

    def P(t, size=10, bold=False, italic=False, color=None, after=5):
        p = d.add_paragraph()
        p.paragraph_format.space_after = Pt(after)
        r = p.add_run(t)
        r.font.size, r.bold, r.italic = Pt(size), bold, italic
        if color:
            r.font.color.rgb = color

    def table(rows, widths):
        t = d.add_table(rows=len(rows), cols=len(widths))
        t.style = "Table Grid"
        t.autofit = False
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                cell = t.cell(i, j)
                cell.width = Inches(widths[j])
                pp = cell.paragraphs[0]
                pp.paragraph_format.space_after = Pt(1)
                r = pp.add_run(str(v))
                r.font.size, r.bold = Pt(8.5), i == 0
        tr = t.rows[0]._tr.get_or_add_trPr()
        tr.append(tr.makeelement(qn("w:tblHeader"), {}))
        P("", after=4)

    P("Resondi · Chapters 1–5 · Changes made, 4 December 2026", 16, True, color=ROSE, after=2)
    P("Revised copies of the five chapter files in the team's Google Drive, as downloaded on 4 December 2026. The Drive files "
      "were not changed. Layout, headers, fonts and paragraph formats were kept; only the text, the Chapter 2 paradigm "
      "diagram, and (in Chapter 4) the tables and figures were changed. Every fact comes from the final IMRaD and research plan.",
      after=8)
    rows = [("Chapter", "Revised", "Added", "Removed", "Replaced", "Moved")]
    for c in chapters:
        n = Counter(x[1] for x in c.log)
        rows.append((c.label, n["Revised"], n["Added"], n["Removed"], n["Replaced"], n["Moved"]))
    table(rows, [2.4, 1, 1, 1, 1, 1])
    P("Decisions to confirm with your adviser", 12.5, True, color=ROSE, after=3)
    for t in ("Title: every chapter now uses the title of the approved research plan and the IMRaD.",
              "Research questions: Chapter 1 now has eight questions, the research plan's eleven less the three the data "
              "could not answer (reference vs device recordings, conventional stethoscope vs Resondi, instructional support), "
              "removed at the user's request on 4 Dec together with Hypotheses 2 and 3; one sentence after the list says so. "
              "The research plan was revised the same way the same day.",
              "Tense: Chapters 1 and 3 are now in the past tense, because the study is finished. Chapter 2 now uses the past tense wherever it describes "
              "the study (4 Dec).",
              "Chapter 2's themes were renumbered 1–6 and the heart theme moved before the Synthesis. The repetition of Shehab et al. "
              "(2024) and Tzeng et al. (2025) across themes was left as written; trimming it is still worth doing.",
              "Citations were checked online on 4 Dec 2026 and a reference list (20 sources, APA 7) was added after Chapter 5. "
              "Fixed: the review of 62 studies is Garcia-Mendez et al. (2023), not Perna and Tagarelli (2023); the 2022 Journal "
              "of Emergency Medicine study is Au et al. (2022); PhysioNet Challenge 2022 is cited as Reyna et al. (2023); Leng "
              "et al. (2015) supports heart sounds only; the PSA 2024 death figures were released in January 2026. The 8.7% "
              "adult asthma figure comes from the National Nutrition and Health Survey (Philippine Journal of Internal "
              "Medicine, 2014), not PCHRD 2023; it stays out of Chapter 1 until its full reference is found.",
              "Chapter 3 no longer mentions “hazardous activities”. If precautions were taken during recording (for example, "
              "cleaning the chest piece between participants), add a short Risk and Safety paragraph that describes them."):
        P("•  " + t, after=3)
    for c in chapters:
        d.add_page_break()
        P(c.label + ": every change", 13, True, color=ROSE, after=4)
        rows = [("#", "Section", "Action", "Was", "Now", "Why")]
        for i, (sec, act, was, now, why) in enumerate(c.log, 1):
            rows.append((i, sec, act, clip(was), clip(now), why))
        table(rows, [0.3, 1.05, 0.6, 2.85, 2.85, 2.1])
    d.save(path)


def main():
    os.makedirs(OUT, exist_ok=True)
    draw_paradigm()
    chapters = []
    for n, mod in ((1, c1), (2, c2), (3, c3), (4, c4), (5, c5)):
        c = Ch(os.path.join(SRC, f"C{n}.docx"), f"Chapter {n}")
        mod.apply(c)
        if n == 2:
            swap_paradigm(c)
        if n == 3:
            c3.fix_procedure_diagram(c)
        if n == 5:
            c5.add_references(c)
        chapter_fixes.apply(c, n)
        out = os.path.join(OUT, f"RESONDI - C{n}.docx")
        broken, names = c.save(out)
        chapters.append(c)
        print(c.label, dict(Counter(x[1] for x in c.log)), "auscultation repaired", broken, "Ausculta renamed", names)
    path = os.path.join(LOGDIR, "Resondi-Chapters-1-5-Changes-2026-12-04.docx")
    log_doc(chapters, path)
    print(path)


if __name__ == "__main__":
    main()
