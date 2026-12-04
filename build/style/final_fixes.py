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
