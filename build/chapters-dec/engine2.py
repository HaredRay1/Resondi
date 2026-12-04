"""Edits on the team's Drive chapters (4 Dec 2026) that keep their formatting and log every change.

Builds on engine.py (written 6 Nov for the old chapter builder, which was removed on 4 Dec). Adds: run-level substitution, paragraphs cloned from a model
paragraph with bold lead-ins, restyling to match a model, moving blocks, pictures and tables, and the
"Resondition" -> "auscultation" repair (a find-and-replace of Ausculta -> Resondi had broken the word).
"""
import copy
import os
import re
import sys
import zipfile

import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt
from docx.text.paragraph import Paragraph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # engine.py, moved here from build/chapters (4 Dec)
from engine import Chapter, PAT, _sub  # noqa: E402

TITLE = ("Resondi: An IoT-Based AI-Assisted Auscultation Instrument for Cardiopulmonary Monitoring, "
         "Longitudinal Tracking, and Rehabilitation-Support System")
BROKEN = re.compile(r"\b(RESONDITION|Resondition|resondition)\b")
XMLSPACE = "{http://www.w3.org/XML/1998/namespace}space"


def _fix_word(m):
    w = m.group(1)
    return "AUSCULTATION" if w.isupper() else "auscultation"


def _set_bold(r_el, bold):
    rpr = r_el.find(qn("w:rPr"))
    if rpr is None:
        rpr = OxmlElement("w:rPr")
        r_el.insert(0, rpr)
    for tag in ("w:b", "w:bCs"):
        for x in rpr.findall(qn(tag)):
            rpr.remove(x)
    if bold:
        # w:b goes after rStyle and rFonts in the schema order
        idx = 0
        for i, ch in enumerate(list(rpr)):
            if ch.tag in (qn("w:rStyle"), qn("w:rFonts")):
                idx = i + 1
        b, bcs = OxmlElement("w:b"), OxmlElement("w:bCs")
        rpr.insert(idx, b)
        rpr.insert(idx + 1, bcs)


def _text_rpr(p):
    """Run properties of the model's first text run, without a colour (the templates mark sample text red)."""
    for r in p.runs:
        if r.text.strip():
            rpr = r._r.find(qn("w:rPr"))
            if rpr is None:
                return None
            rpr = copy.deepcopy(rpr)
            for x in rpr.findall(qn("w:color")):
                rpr.remove(x)
            return rpr
    return None


class Ch(Chapter):
    def __init__(self, src, label):
        super().__init__(src, label)
        self.body = self.d.element.body

    # ---- small edits that keep inline formatting ----
    def rsub(self, prefix, old, new, why, occ=0):
        """Replace text inside one run when it is there; otherwise fall back to the whole-paragraph edit."""
        p = self.find(prefix, occ)
        for t in p._p.iter(qn("w:t")):
            if t.text and old in t.text:
                t.text = t.text.replace(old, new)
                t.set(XMLSPACE, "preserve")
                self.log.append((self.section, "Revised", old, new, why))
                return p
        self.sub(prefix, old, new, why, occ)
        return p

    def global_sub(self, pairs, why):
        n = 0
        for t in self.body.iter(qn("w:t")):
            if not t.text:
                continue
            for old, new in pairs:
                if old in t.text:
                    n += t.text.count(old)
                    t.text = t.text.replace(old, new)
        if n:
            self.log.append((self.section, "Revised", " / ".join(o for o, _ in pairs), " / ".join(w for _, w in pairs),
                             f"{why} ({n} places)"))
        return n

    @staticmethod
    def set_plain(p, text):
        ts = list(p._p.iter(qn("w:t")))
        for t in ts:
            t.text = ""
        ts[0].text = text
        ts[0].set(XMLSPACE, "preserve")

    def restyle(self, p, model, text=None, bold=None):
        """Give p the paragraph and run formatting of model (used to make headings consistent)."""
        old = p.text.strip()
        ppr = p._p.find(qn("w:pPr"))
        if ppr is not None:
            p._p.remove(ppr)
        mp = model._p.find(qn("w:pPr"))
        if mp is not None:
            p._p.insert(0, copy.deepcopy(mp))
        rpr = _text_rpr(model)
        for r in p._p.findall(qn("w:r")):
            if not r.findall(qn("w:t")):
                continue
            x = r.find(qn("w:rPr"))
            if x is not None:
                r.remove(x)
            if rpr is not None:
                r.insert(0, copy.deepcopy(rpr))
            if bold is not None:
                _set_bold(r, bold)
        if text is not None:
            self.set_plain(p, text)
        self.log.append((self.section, "Revised", old, text or old, "Heading made consistent with the other themes."))

    # ---- new paragraphs ----
    def new_para(self, anchor_el, model, segments, why=None, log=True):
        """Insert after anchor_el a paragraph formatted like model, built from (text, bold) segments."""
        el = copy.deepcopy(model._p)
        for ch in list(el):
            if ch.tag != qn("w:pPr"):
                el.remove(ch)
        rpr = _text_rpr(model)
        for seg in segments:
            text, bold = seg[0], seg[1]
            italic = seg[2] if len(seg) > 2 else None
            r = OxmlElement("w:r")
            if rpr is not None:
                r.append(copy.deepcopy(rpr))
            _set_bold(r, bold)
            if italic is not None:
                x = r.find(qn("w:rPr"))
                for tag in ("w:i", "w:iCs"):
                    for y in x.findall(qn(tag)):
                        x.remove(y)
                if italic:
                    idx = len([ch for ch in x if ch.tag in (qn("w:rStyle"), qn("w:rFonts"), qn("w:b"), qn("w:bCs"))])
                    x.insert(idx, OxmlElement("w:i"))
                    x.insert(idx + 1, OxmlElement("w:iCs"))
            t = OxmlElement("w:t")
            t.text = text
            t.set(XMLSPACE, "preserve")
            r.append(t)
            el.append(r)
        anchor_el.addnext(el)
        if log:
            self.log.append((self.section, "Added", "", "".join(seg[0] for seg in segments), why or ""))
        return Paragraph(el, self.d._body)

    def picture(self, anchor_el, model, path, width_in, why=None):
        el = copy.deepcopy(model._p)
        for ch in list(el):
            if ch.tag != qn("w:pPr"):
                el.remove(ch)
        ppr = el.find(qn("w:pPr"))
        if ppr is not None:
            ind = ppr.find(qn("w:ind"))
            if ind is not None:
                ppr.remove(ind)
        anchor_el.addnext(el)
        p = Paragraph(el, self.d._body)
        p.add_run().add_picture(path, width=Inches(width_in))
        self.log.append((self.section, "Added", "", "Picture: " + os.path.basename(path), why or ""))
        return p

    def table(self, anchor_el, model_tbl, rows, why=None, size=None, widths=None):
        """A results table in the project's rose style (user, 5 Dec 2026: "cool but simple"): deep-rose header row with
        white bold text, soft alternating rows, thin horizontal rules only, numbers centred, full text width."""
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        HEAD, BAND, TOTAL, RULE, EDGE = "8E2A52", "FFF5F9", "F7D6E4", "EBD3DE", "8E2A52"
        ncol = len(rows[0])
        if not widths:
            widths = [2.2] + [1.0] * (ncol - 1)
        total_in = 6.3
        widths = [w * total_in / sum(widths) for w in widths]
        t = self.d.add_table(rows=len(rows), cols=ncol)
        tbl = t._tbl
        tblpr = tbl.tblPr
        for ch in list(tblpr):
            if ch.tag != qn("w:tblStyle"):
                tblpr.remove(ch)
        for ch in tblpr.findall(qn("w:tblStyle")):
            tblpr.remove(ch)

        def el(tag, **attrs):
            e = OxmlElement(tag)
            for k, v in attrs.items():
                e.set(qn("w:" + k), str(v))
            return e
        tblpr.append(el("w:tblW", w=int(total_in * 1440), type="dxa"))
        tblpr.append(el("w:jc", val="center"))
        borders = el("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            borders.append(el("w:" + side, val="nil"))
        tblpr.append(borders)
        tblpr.append(el("w:tblLayout", type="fixed"))
        mar = el("w:tblCellMar")
        for side, v in (("top", 70), ("left", 110), ("bottom", 70), ("right", 110)):
            mar.append(el("w:" + side, w=v, type="dxa"))
        tblpr.append(mar)
        grid = tbl.tblGrid
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
            gc.set(qn("w:w"), str(int(w * 1440)))

        mrpr = None
        for c in model_tbl._tbl.iter(qn("w:r")):
            if c.findall(qn("w:t")):
                mrpr = c.find(qn("w:rPr"))
                if mrpr is not None:
                    mrpr = copy.deepcopy(mrpr)
                    for x in mrpr.findall(qn("w:color")) + mrpr.findall(qn("w:sz")) + mrpr.findall(qn("w:szCs")):
                        mrpr.remove(x)
                break
        last = len(rows) - 1
        for i, row in enumerate(rows):
            is_total = i == last and str(row[0]).startswith(("Total", "Overall"))
            fill = HEAD if i == 0 else (TOTAL if is_total else (BAND if i % 2 == 0 else "FFFFFF"))
            for j, val in enumerate(row):
                cell = t.cell(i, j)
                cell.width = Inches(widths[j])
                tcpr = cell._tc.get_or_add_tcPr()
                tcpr.append(el("w:shd", val="clear", color="auto", fill=fill))
                tb = el("w:tcBorders")
                if i == last:
                    tb.append(el("w:bottom", val="single", sz=12, space=0, color=EDGE))
                elif i > 0:
                    tb.append(el("w:bottom", val="single", sz=4, space=0, color=RULE))
                if is_total:
                    tb.append(el("w:top", val="single", sz=6, space=0, color=EDGE))
                tcpr.append(tb)
                tcpr.append(el("w:vAlign", val="center"))
                p = cell.paragraphs[0]
                r = p.add_run(str(val))
                if mrpr is not None:
                    old = r._r.find(qn("w:rPr"))
                    if old is not None:
                        r._r.remove(old)
                    r._r.insert(0, copy.deepcopy(mrpr))
                _set_bold(r._r, i == 0 or is_total)
                r.font.size = Pt(size or 10)
                if i == 0:
                    from docx.shared import RGBColor
                    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                pf = p.paragraph_format
                pf.first_line_indent = 0
                pf.left_indent = 0
                pf.space_before = Pt(0)
                pf.space_after = Pt(0)
                pf.line_spacing = 1.0
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
        trpr = t.rows[0]._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:tblHeader"))
        for row in t.rows:
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        # 5 Dec 2026: a table short enough for one page is kept on one page (Table 1 of Chapter 4 had its caption and
        # two rows at the foot of a page).
        if len(t.rows) <= 20:
            for row in t.rows[:-1]:
                for cell in row.cells:
                    for p in cell.paragraphs:
                        p.paragraph_format.keep_with_next = True
        if anchor_el.tag == qn("w:p"):            # the caption above stays with its table
            Paragraph(anchor_el, self.d._body).paragraph_format.keep_with_next = True
        anchor_el.addnext(tbl)
        self.log.append((self.section, "Added", "", f"Table ({len(rows) - 1} rows): " + " | ".join(rows[0]), why or ""))
        return tbl

    # ---- removing and moving ----
    def delete_after(self, para, why):
        """Delete every body element after para (paragraphs and tables), keeping the section properties."""
        removed = []
        el = para._p.getnext()
        while el is not None:
            nxt = el.getnext()
            if el.tag != qn("w:sectPr"):
                txt = "".join(t.text or "" for t in el.iter(qn("w:t"))).strip()
                if txt:
                    removed.append(txt)
                el.getparent().remove(el)
            el = nxt
        self.log.append((self.section, "Removed", " / ".join(removed), "", why))

    def move_before(self, start_prefix, end_prefix, before_prefix, why):
        ps = self.paras()
        a = self.find(start_prefix)._p
        b = self.find(end_prefix)._p
        target = self.find(before_prefix)._p
        block, el = [], a
        while el is not None and el is not b:
            block.append(el)
            el = el.getnext()
        assert el is b, "block end not found"
        for x in block:
            target.addprevious(x)
        self.log.append((self.section, "Moved", start_prefix, "now placed before “" + before_prefix + "”", why))

    # ---- finish ----
    def save(self, out):
        self.d.save(out)
        tmp, names, broken = out + ".tmp", 0, 0
        with zipfile.ZipFile(out) as a, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as b:
            for item in a.infolist():
                data = a.read(item.filename)
                if item.filename.endswith((".xml", ".rels")):
                    s = data.decode("utf-8")
                    s, k1 = BROKEN.subn(_fix_word, s)
                    s, k2 = PAT.subn(_sub, s)
                    broken += k1
                    names += k2
                    data = s.encode("utf-8")
                b.writestr(item, data)
        os.replace(tmp, out)
        if broken:
            self.log.append(("Whole chapter", "Revised", "Resondition", "auscultation",
                             f"A find-and-replace of Ausculta -> Resondi had turned “auscultation” into “Resondition”; repaired in {broken} places."))
        if names:
            self.log.append(("Whole chapter", "Revised", "Ausculta", "Resondi",
                             f"Product name changed in {names} places (whole word only, so “auscultation” was left alone)."))
        return broken, names
