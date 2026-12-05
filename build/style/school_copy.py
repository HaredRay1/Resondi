"""School copies of the IMRaD and research plan: the whole team as authors (user, 5 Dec 2026, evening).

The user chose "whole team for the author line", for the school copies only. The fair copies keep Ahnycca alone:
the signed Form 1A in the compiled RSTF submission registers the fair project to her, with the team-member lines
blank, and a signed form is never edited.

    Ahnyccas papers/*-FINAL.docx (fair copy, one author)  ->  Final Papers/*-FINAL.docx (school copy, three authors)

The script changes only the author line and the sentences that say "the researcher". Each replacement must match
its exact count, or the script stops and saves nothing. Run it after every rebuild of the IMRaD or the research
plan, after the fair copies have been refreshed, then export the PDFs.

    python build/style/school_copy.py
"""
import os
import sys
import docx

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FAIR = os.path.join(ROOT, "Ahnyccas papers")
SCHOOL = os.path.join(ROOT, "Final Papers")

ONE = "Ahnycca Krish N. Malimban"
TEAM = "Ahnycca Krish N. Malimban · Hared Ray A. Cabrera · Jarred Paul G. Llacuna"

# (old, new, expected count) per paper
EDITS = {
    "Resondi-IMRaD-Heart-and-Lung-FINAL.docx": [
        ("the researcher interviewed", "the researchers interviewed", 1),
        ("The researcher thanks the", "The researchers thank the", 1),
        # As co-authors they no longer thank themselves; the fair copy keeps this thanks.
        ("; fellow Team Wheezards members Hared Ray A. Cabrera and Jarred Paul G. Llacuna", "", 1),
    ],
    "Resondi-Research-Plan-Heart-and-Lung-FINAL.docx": [
        ("the researcher will use", "the researchers will use", 1),
        ("The researcher will", "The researchers will", 3),
    ],
}


def paragraphs(d):
    out = list(d.paragraphs)
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                out += c.paragraphs
    return out


def replace_in_paragraph(p, old, new):
    """Replace inside one run when possible, so formatting is kept; else rebuild the paragraph's text in its first
    run (only used if a phrase spans runs). Returns how many replacements were made."""
    n = 0
    for r in p.runs:
        if old in r.text:
            n += r.text.count(old)
            r.text = r.text.replace(old, new)
    if n == 0 and old in p.text:
        full = p.text
        n = full.count(old)
        p.runs[0].text = full.replace(old, new)
        for r in p.runs[1:]:
            r.text = ""
    return n


def make(name):
    d = docx.Document(os.path.join(FAIR, name))
    paras = paragraphs(d)
    authors = [p for p in paras if p.text.strip() == ONE]
    if len(authors) != 1:
        sys.exit(f"STOP {name}: expected one author line '{ONE}', found {len(authors)}. Nothing saved.")
    done = {"author line": replace_in_paragraph(authors[0], ONE, TEAM)}
    for old, new, want in EDITS[name]:
        got = sum(replace_in_paragraph(p, old, new) for p in paras)
        if got != want:
            sys.exit(f"STOP {name}: '{old}' matched {got} times, expected {want}. Nothing saved.")
        done[old] = got
    left = [p.text for p in paras if "researcher " in p.text.lower() and "researchers" not in p.text.lower()]
    if left:
        sys.exit(f"STOP {name}: a singular 'researcher' is left: {left[0][:120]!r}. Nothing saved.")
    out = os.path.join(SCHOOL, name)
    d.save(out)
    print("school copy:", out, done)


if __name__ == "__main__":
    for name in EDITS:
        make(name)
