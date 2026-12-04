"""Proofreading fixes applied to a finished paper just before it is saved (4 Dec 2026, after two independent
proofreads of the Final Papers folder).

Unlike review_fixes, this reaches every paragraph in the body, including table cells nested inside the two-column
layout boxes. Each (old, new) must match at least once or the build stops; the count is returned for the log.
Formatting is kept: the replacement takes the formatting of the run where the old text starts.
"""
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

from review_fixes import _replace_once


def apply(doc, fixes):
    body = doc.element.body
    done = []
    for old, new in fixes:
        n = 0
        for p_el in list(body.iter(qn("w:p"))):
            p = Paragraph(p_el, doc._body)
            guard = 0
            while old in "".join(r.text for r in p.runs) and guard < 20:
                _replace_once(p, old, new)
                n += 1
                guard += 1
                if old in new:
                    break
        if n == 0:
            raise SystemExit(f"final fix matched nothing: {old[:80]!r}")
        done.append(n)
    return done


def spelling(doc, pairs, keep=("SJTU",)):
    """Whole-word spelling changes in every text node, skipping nodes that contain a proper name in `keep`
    (e.g. the SJTU Paediatric Respiratory Sound Database). Returns the number of changes."""
    import re
    n = 0
    for t in doc.element.body.iter(qn("w:t")):
        if not t.text or any(k in t.text for k in keep):
            continue
        new = t.text
        for old, rep in pairs:
            new, k = re.subn(rf"\b{old}\b", rep, new)
            n += k
            cap_old, cap_rep = old[0].upper() + old[1:], rep[0].upper() + rep[1:]
            new, k = re.subn(rf"\b{cap_old}\b", cap_rep, new)
            n += k
        t.text = new
    return n
