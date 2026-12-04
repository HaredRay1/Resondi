"""Remove the research questions that the study could not answer (user, 4 Dec 2026: "remove the questions that has
no answers"): old 7 (reference-dataset vs device recordings, Hypothesis 2), 8 (conventional stethoscope vs Resondi,
Hypothesis 3) and 10 (instructional-support preferences). The same three were removed from the IMRaD and the
chapters earlier that day. Old 9 becomes 7 and old 11 becomes 8. One paragraph after the list says what was removed.

Called by build_plan.py just before the plan is saved. Every step asserts that it found its target, so a change in
the plan's text stops the build instead of silently skipping an edit.
"""
import copy
import re

from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

XMLSPACE = "{http://www.w3.org/XML/1998/namespace}space"
NOTE = ("The approved plan also asked whether classification differs between reference-dataset recordings and Resondi "
        "device recordings, whether recording quality differs between a conventional stethoscope and Resondi, and which "
        "instructional support end users prefer. The data gathered could not answer these questions, so they were "
        "removed from this version, together with their two hypotheses, and are left to the next phase.")


def _set(p, text):
    ts = list(p._p.iter(qn("w:t")))
    assert ts, ("no text", text[:40])
    for t in ts:
        t.text = ""
    ts[0].text = text
    ts[0].set(XMLSPACE, "preserve")


def _renum(el, old, new):
    """Change the leading number in the first non-empty text node, keeping tabs, runs and formatting."""
    for t in el.iter(qn("w:t")):
        if t.text and t.text.strip():
            assert t.text.lstrip().startswith(old), (t.text[:20], old)
            t.text = t.text.replace(old, new, 1)
            return
    raise AssertionError(("no text to renumber", old))


def _paras(D):
    return list(D.paragraphs)


def _find(D, prefix, start=None, stop=None):
    ps = _paras(D)
    lo = 0 if start is None else start
    hi = len(ps) if stop is None else stop
    hits = [i for i in range(lo, hi) if ps[i].text.strip().startswith(prefix)]
    assert hits, ("not found", prefix[:60])
    return hits[0]


def _remove(p):
    p._p.getparent().remove(p._p)


def _remove_block(D, start_prefix, stop_prefix):
    """Remove every body element from the paragraph starting start_prefix up to (not including) stop_prefix."""
    ps = _paras(D)
    a = ps[_find(D, start_prefix)]._p
    b = ps[_find(D, stop_prefix)]._p
    el, n = a, 0
    while el is not None and el is not b:
        nxt = el.getnext()
        el.getparent().remove(el)
        n += 1
        el = nxt
    assert el is b, ("block end not found", stop_prefix)
    return n


def _sub(D, prefix, old, new):
    p = _paras(D)[_find(D, prefix)]
    for t in p._p.iter(qn("w:t")):
        if t.text and old in t.text:
            t.text = t.text.replace(old, new)
            return
    full = p.text
    assert old in full, ("substring missing", old[:60])
    _set(p, full.replace(old, new))


def _table(D, head):
    for t in D.tables:
        if [c.text.strip() for c in t.rows[0].cells[:2]] == head:
            return t
    raise AssertionError(("table not found", head))


def _first_cell_set(cell, text):
    ts = list(cell._tc.iter(qn("w:t")))
    for t in ts:
        t.text = ""
    ts[0].text = text
    ts[0].set(XMLSPACE, "preserve")


def _fix_table(t):
    for row in list(t.rows):
        first = row.cells[0].text.strip()
        if re.match(r"^(7|8|10)\.\s", first):
            row._tr.getparent().remove(row._tr)
        elif first.startswith("9. "):
            _renum(row.cells[0]._tc, "9.", "7.")
        elif first.startswith("11. "):
            _renum(row.cells[0]._tc, "11.", "8.")


def apply(D):
    done = []
    # 1. The research questions
    rq = _find(D, "RESEARCH QUESTIONS")
    hy = _find(D, "HYPOTHESES, GOALS")
    ps = _paras(D)
    seg = ps[rq + 1:hy]
    drop, keep_last = False, None
    for p in seg:
        t = p.text.strip()
        m = re.match(r"^(\d+)\.\s", t)
        if m:
            n = int(m.group(1))
            drop = n in (7, 8, 10)
            if n == 9:
                _renum(p._p, "9.", "7.")
            elif n == 11:
                _renum(p._p, "11.", "8.")
            if not drop:
                keep_last = p
        if drop and t:
            _remove(p)
    assert keep_last is not None and keep_last.text.strip().startswith("8."), keep_last.text[:40]
    note = copy.deepcopy(_paras(D)[_find(D, "This study will develop and evaluate Resondi")]._p)
    keep_last._p.addnext(note)
    _set(Paragraph(note, keep_last._parent), NOTE)
    done.append("questions 7, 8, 10 removed; 9 -> 7, 11 -> 8; note added")

    # Question 4 also asks for classification performance (4 Dec, second proofread): its results report it.
    ps = _paras(D)
    rq = _find(D, "RESEARCH QUESTIONS")
    cnn = [p for p in ps[rq:rq + 60] if p.text.strip().endswith("CNN branch architecture; and")]
    fus = [p for p in ps[rq:rq + 60] if p.text.strip().endswith("Feature-fusion architecture?")]
    assert len(cnn) == 1 and len(fus) == 1, (len(cnn), len(fus))
    for t in cnn[0]._p.iter(qn("w:t")):
        if t.text and "; and" in t.text:
            t.text = t.text.replace("; and", ";")
    for t in fus[0]._p.iter(qn("w:t")):
        if t.text and "architecture?" in t.text:
            t.text = t.text.replace("architecture?", "architecture; and")
    new = copy.deepcopy(fus[0]._p)
    fus[0]._p.addnext(new)
    for t in new.iter(qn("w:t")):
        if t.text and "Feature-fusion architecture; and" in t.text:
            t.text = t.text.replace("Feature-fusion architecture; and", "Classification performance?")
    done.append("question 4: classification performance added")

    # 2. Hypotheses 2 and 3 with their alternatives
    h = _find(D, "Hypotheses")
    g = _find(D, "Goals", start=h)
    for p in _paras(D)[h + 1:g]:
        t = p.text.strip()
        if t.startswith(("2.", "3.")) or ("H₁" in t and ("reference-dataset" in t or "conventional stethoscope" in t)):
            _remove(p)
    # With one hypothesis left, its "1." number goes, with the tab after it.
    hp = _paras(D)[_find(D, "1.", start=_find(D, "Hypotheses"))]
    assert "H₀" in hp.text, hp.text[:40]
    for t in hp._p.iter(qn("w:t")):
        if t.text and t.text.strip():
            t.text = t.text.replace("1.", "", 1).lstrip("	 ")
            nxt = t.getnext()
            if nxt is not None and nxt.tag == qn("w:tab"):
                nxt.getparent().remove(nxt)
            break
    done.append("hypotheses 2 and 3 removed")

    # 3. Data analysis: the methods that served only the removed hypotheses
    _sub(D, "Where classification outcomes are compared under two conditions",
         "clean against noise-contaminated recordings, or reference-dataset audio against the same audio re-recorded "
         "through the Resondi device — the outcomes",
         "clean against noise-contaminated recordings — the outcomes")
    _sub(D, "Where a continuous measure is compared between two paired conditions",
         "for example signal-to-noise ratio in decibels, or the severity score", "for example the severity score")
    n = _remove_block(D, "Equivalence Testing", "Effect Sizes and Correction for Multiple Comparisons")
    done.append(f"equivalence testing removed ({n} elements)")
    _fix_table(_table(D, ["Research question", "Data"]))

    # 4. Results
    _set(_paras(D)[_find(D, "This section answers the eleven research questions")],
         "This section answers the eight research questions in order. The earlier field evaluation, which used the "
         "original and since-withdrawn classification model, supplies the answers on recording quality (Research "
         "Question 1), response time (Research Question 5), and acceptance (Research Question 7). The specifications of "
         "the device, the platform, and the analysis system answer Research Questions 2 to 4; under Research Question "
         "4, the rebuilt lung-sound classifier is reported on the held-out test patients, compared across feature "
         "representations, confirmed by cross-validation with a paediatric corpus, set beside the original model and "
         "the reference study, and followed by the heart-sound models. The hypothesis is tested under Research "
         "Question 6, and the severity score is reported under Research Question 8, whose planned monitoring rule "
         "depends on it. Table 22, at the end of the results, summarizes the answer to every question.")
    _sub(D, "Table 7 summarizes the system-level results",
         "so no inferential test was applied and Hypothesis 3 remains untested.",
         "so no inferential test was applied.")
    n7 = _remove_block(D, "Research Question 7: Reference-Dataset", "Research Question 8: Recording Quality")
    n8 = _remove_block(D, "Research Question 8: Recording Quality", "Research Question 9: End-User Acceptance")
    _set(_paras(D)[_find(D, "Research Question 9: End-User Acceptance")], "Research Question 7: End-User Acceptance")
    _sub(D, "Twenty-seven respondents (13 patients", "Research Question 9 named five aspects",
         "Research Question 7 named five aspects")
    n10 = _remove_block(D, "Research Question 10: Preferences", "Research Question 11: Longitudinal")
    p11 = _paras(D)[_find(D, "Research Question 11: Longitudinal")]
    _set(p11, p11.text.strip().replace("Research Question 11", "Research Question 8"))
    _sub(D, "Research Question 11 asked how Resondi", "Research Question 11 asked", "Research Question 8 asked")
    _set(_paras(D)[_find(D, "Table 22 gives the answer to each research question")],
         "Table 22 gives the answer to each research question, the evidence behind it, and how complete it is. Of the "
         "eight questions, five are answered (Questions 1 to 5), the hypothesis was tested and rejected (Question 6), "
         "and two are answered in part (Questions 7 and 8).")
    _fix_table(_table(D, ["Research question", "Answer"]))
    done.append(f"results sections removed ({n7}, {n8}, {n10} elements); 9 -> 7, 11 -> 8; Table 22 rows")

    text = "\n".join(p.text for p in D.paragraphs)
    for t in D.tables:
        for r in t.rows:
            text += "\n" + " | ".join(c.text for c in r.cells)
    for bad in ("Research Question 9", "Research Question 10", "Research Question 11", "Hypothesis 2", "Hypothesis 3",
                "eleven research questions", "three hypotheses", "Equivalence Testing"):
        assert bad not in text, ("still present", bad)
    return done
