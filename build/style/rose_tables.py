"""Restyle every data table in a finished paper to match Chapter 4 (user, 5 Dec 2026: "restyle them to match
chapter 4"): a deep-rose header row with white bold text, soft rose banding on alternate rows, thin horizontal rules
only, a heavier rose rule under the last row, and a light rose fill on a Total or Overall row.

Layout tables (the borderless boxes that hold a caption with its table or figure, or that contain another table or a
picture) are left alone. Widths, fonts, sizes and alignment are kept.

    import rose_tables; rose_tables.apply(doc)   # just before doc.save
"""
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HEAD, BAND, TOTAL, RULE, EDGE = "8E2A52", "FFF5F9", "F7D6E4", "EBD3DE", "8E2A52"


def _el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn("w:" + k), str(v))
    return e


def _cell_text(tc):
    return "".join(t.text or "" for t in tc.iter(qn("w:t"))).strip()


def _set_child(parent, tag, new, before=()):
    for old in parent.findall(qn(tag)):
        parent.remove(old)
    # keep the schema order roughly: insert before any of the listed later siblings
    for i, ch in enumerate(list(parent)):
        if ch.tag in [qn(b) for b in before]:
            parent.insert(i, new)
            return
    parent.append(new)


_TCPR_AFTER_BORDERS = ("w:shd", "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark")
_TCPR_AFTER_SHD = ("w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark")


def _is_data_table(tbl):
    rows = tbl.findall(qn("w:tr"))
    return (len(rows) >= 2 and tbl.find(".//" + qn("w:tbl")) is None
            and tbl.find(".//" + qn("w:drawing")) is None and tbl.find(".//" + qn("w:pict")) is None)


def apply(doc):
    n = 0
    for tbl in list(doc.element.body.iter(qn("w:tbl"))):
        if not _is_data_table(tbl):
            continue
        n += 1
        tblpr = tbl.find(qn("w:tblPr"))
        if tblpr is None:
            tblpr = _el("w:tblPr")
            tbl.insert(0, tblpr)
        for s in tblpr.findall(qn("w:tblStyle")):
            tblpr.remove(s)
        borders = _el("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            borders.append(_el("w:" + side, val="nil"))
        _set_child(tblpr, "w:tblBorders", borders,
                   before=("w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription"))
        # A table inside a layout box (IMRaD two-column pages) gets tight padding: the box's row may not split, so a
        # taller table is cut off at the foot of the page (5 Dec: Table 2 lost its Total row).
        nested = any(a.tag == qn("w:tbl") for a in tbl.iterancestors())
        pad = (("top", 0), ("left", 40), ("bottom", 0), ("right", 40)) if nested else               (("top", 50), ("left", 100), ("bottom", 50), ("right", 100))
        mar = _el("w:tblCellMar")
        for side, v in pad:
            mar.append(_el("w:" + side, w=v, type="dxa"))
        _set_child(tblpr, "w:tblCellMar", mar, before=("w:tblLook", "w:tblCaption", "w:tblDescription"))

        rows = tbl.findall(qn("w:tr"))
        last = len(rows) - 1
        for i, tr in enumerate(rows):
            cells = tr.findall(qn("w:tc"))
            is_total = i == last and any(_cell_text(tc) in ("Total", "Overall") for tc in cells)
            fill = HEAD if i == 0 else (TOTAL if is_total else (BAND if i % 2 == 0 else "FFFFFF"))
            for tc in cells:
                tcpr = tc.find(qn("w:tcPr"))
                if tcpr is None:
                    tcpr = _el("w:tcPr")
                    tc.insert(0, tcpr)
                tb = _el("w:tcBorders")
                for side in ("top", "left", "right"):
                    tb.append(_el("w:" + side, val="nil"))
                if i == last:
                    tb.append(_el("w:bottom", val="single", sz=12, space=0, color=EDGE))
                elif i == 0:
                    tb.append(_el("w:bottom", val="nil"))
                else:
                    tb.append(_el("w:bottom", val="single", sz=4, space=0, color=RULE))
                if is_total:
                    tb.remove(tb.find(qn("w:top")))
                    tb.insert(0, _el("w:top", val="single", sz=6, space=0, color=EDGE))
                _set_child(tcpr, "w:tcBorders", tb, before=_TCPR_AFTER_BORDERS)
                _set_child(tcpr, "w:shd", _el("w:shd", val="clear", color="auto", fill=fill), before=_TCPR_AFTER_SHD)
                if i == 0 or is_total:
                    for r in tc.iter(qn("w:r")):
                        rpr = r.find(qn("w:rPr"))
                        if rpr is None:
                            rpr = _el("w:rPr")
                            r.insert(0, rpr)
                        if rpr.find(qn("w:b")) is None:
                            idx = len([c for c in rpr if c.tag in (qn("w:rStyle"), qn("w:rFonts"))])
                            rpr.insert(idx, _el("w:b"))
                        if i == 0:
                            for c in rpr.findall(qn("w:color")):
                                rpr.remove(c)
                            col = _el("w:color", val="FFFFFF")
                            # color goes after b/i/caps/... and before sz in the schema; place before w:sz if present
                            sz = rpr.find(qn("w:sz"))
                            if sz is not None:
                                sz.addprevious(col)
                            else:
                                rpr.append(col)
    return n
