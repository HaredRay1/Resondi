"""Business plan of Resondi (user, 5 Dec 2026), laid out after the 14 guideline pages the user photographed
(a school business-plan template: cover, brand page, table of contents, sections I-IX, appendices).
`business-plan/GUIDE-MAP.md` maps every guideline page to the plan page that implements it.

    python build/business_plan/build_business_plan.py            # docx only
    python build/business_plan/build_business_plan.py --pdf      # docx, then PDF through WPS, with the
                                                                 # table of contents' page numbers filled in

Sources (nothing is retyped where a source can be read):
  - every peso figure of the revenue model:  build/finpack/model.py  (imported)
  - bill of materials (2,775):                build/fig/bom_v2.py    (imported)
  - prices, tiers, bundles, seed allocation, risk register, reach, competitor rows: the tables of the
    concept note final/01-Resondi-Concept-Note.docx, read at build time and checked against model.py
  - model results: model-rebuild/results/accuracy-summary-lung-heart.md (quoted in the text)
Anything the project has no record of is written as "not recorded", and every modelling assumption is
labelled as one.
"""
import os, re, sys, subprocess, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "build", "finpack"))
sys.path.insert(0, os.path.join(ROOT, "build", "fig"))
import model as M          # noqa: E402
import bom_v2 as BOM       # noqa: E402

from docx import Document                                   # noqa: E402
from docx.shared import Pt, Inches, RGBColor                # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER, WD_BREAK  # noqa: E402
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT  # noqa: E402
from docx.enum.section import WD_ORIENT, WD_SECTION         # noqa: E402
from docx.oxml import OxmlElement                           # noqa: E402
from docx.oxml.ns import qn                                 # noqa: E402

OUT_DIR = os.path.join(ROOT, "business-plan")
FIG_DIR = os.path.join(ROOT, "figures", "business-plan")
DOCX = os.path.join(OUT_DIR, "Resondi-Business-Plan-2026-12-05.docx")
PDF = DOCX[:-5] + ".pdf"
CN = os.path.join(ROOT, "final", "01-Resondi-Concept-Note.docx")
WPS = r"C:\Users\Hared\AppData\Local\Temp\claude\0acc4168f67dbe85\fd9b8ae5-720f-464a-91ec-c64b992a0b41\scratchpad\wpspdf.ps1"

ROSE, DEEP, MUTE, BLUSH, LINE = "#E91E76", "#8E2A52", "#9E8892", "#F7D6E4", "#EBD3DE"
INK = RGBColor(0x1A, 0x1A, 0x1A)
GREY = RGBColor(0x55, 0x55, 0x55)
FONT = "Arial"

# ── App safety gating (app-changes/safety-gating-2026-12-05.md). PUBLISHED 5 Dec 2026 (14:24 PHT), so True.
# Set False only if the app is rolled back; then rebuild: every sentence about who sees a result
# before practitioner review is generated from the strings below.
GATING_LIVE = True
if GATING_LIVE:
    GATE = ("A patient sees a result, labelled as a screening aid, only after a practitioner has reviewed it; a "
            "flagged murmur gets no automatic activity plan.")
    GATE_FLOW = "shows each result to the patient only after a practitioner reviews it"
    GATE_RISK = ("Results are released to patients only after practitioner review, labelled as a screening aid; no "
                 "automatic activity plan is suggested when a murmur is flagged; the reviewing practitioner decides "
                 "(CTO)")
else:
    GATE = ("Every AI-assisted result is meant to be confirmed by a licensed practitioner; the user sends each "
            "result to a practitioner, and a change that withholds results from patients until review is saved "
            "and awaiting release.")
    GATE_FLOW = "lets the user send each result to a practitioner for review"
    GATE_RISK = ("Every result is sent to a practitioner to confirm; a change that withholds results from patients "
                 "until review, and gives no automatic activity plan when a murmur is flagged, is saved and awaiting "
                 "release (CTO)")


# ════════════════════════════════════════════════════════════════════════════════════════════════
# 1. FACTS, read from the sources
# ════════════════════════════════════════════════════════════════════════════════════════════════
def money(s):
    d = re.sub(r"[^\d]", "", s)
    return int(d) if d else None


_cn = Document(CN)
_tables = [[[c.text.strip() for c in r.cells] for r in t.rows] for t in _cn.tables]


def cn_table(*head):
    for t in _tables:
        if all(t[0][i].startswith(h) for i, h in enumerate(head)):
            return t
    raise SystemExit("concept-note table not found: %r" % (head,))


T_STREAMS = cn_table("Stream", "Who pays")
T_UNIT = cn_table("Component", "Derivation", "Amount")
T_TIERS = cn_table("", "Essential", "Clinical", "Network")
T_BUNDLES = cn_table("Bundle", "Contents")
T_DEVICES = cn_table("Device", "List price")
T_ALLOC = cn_table("Category", "Share", "Amount")
T_LINES = cn_table("Line item", "Cost")
T_RISK = cn_table("Risk", "Likelihood")
T_REACH = cn_table("Measure", "Commercial Year 1")
T_PESTLE = cn_table("Factor", "Strengths")


def row(t, first):
    for r in t:
        if r[0].startswith(first):
            return r
    raise SystemExit("row not found: " + first)


PRICE = money(row(T_UNIT, "Device selling price")[2])                    # 8,000
UNIT_COST = money(row(T_UNIT, "Fully loaded unit cost")[2])              # 4,000
COMPONENTS = int(re.search(r"≈ ₱([\d,]+) of components", row(T_UNIT, "Fully loaded unit cost")[1]).group(1).replace(",", ""))
SUB_PRICE = money(row(T_TIERS, "Price per facility per month")[1])       # 1,500
CLOUD = money(row(T_TIERS, "Cloud allowance")[1])                        # 350
RESERVE = money(row(T_TIERS, "Service and replacement reserve")[1])      # 250
TIER_PRICES = [money(x) for x in row(T_TIERS, "Price per facility per month")[1:]]
TIER_CONTRIB = [money(x) for x in row(T_TIERS, "Monthly contribution")[1:]]
LIC_PRICE = money(row(T_STREAMS, "Institutional licence")[2])            # 30,000
LIC_PLATFORM = LIC_PRICE - M.LIC                                         # 4,200
assert PRICE - UNIT_COST == M.DEV, "device margin disagrees with model.py"
assert SUB_PRICE - CLOUD - RESERVE == M.SUB, "subscription contribution disagrees with model.py"
assert LIC_PLATFORM == 12 * CLOUD, "licence platform cost is no longer 12 x the cloud allowance"
assert abs(BOM.TOTAL - 2775) < 1e-9
ALLOWANCE = COMPONENTS - int(BOM.TOTAL)                                  # 625
ASSEMBLY = UNIT_COST - COMPONENTS                                        # 600

ALLOC = [(r[0], money(r[2])) for r in T_ALLOC[1:] if r[0] != "TOTAL"]
SEED = sum(a for _, a in ALLOC)
assert SEED == M.SEED == 500_000

LINES, _cat = {}, None
for r in T_LINES[1:]:
    if r[0] == "TOTAL":
        break
    if r[0].isupper():
        _cat = r[0]
        LINES[_cat] = []
    else:
        LINES[_cat].append((r[0], money(r[1])))
for cat, amt in ALLOC:
    assert sum(a for _, a in LINES[cat.upper()]) == amt, cat


def line(cat, start):
    for n, a in LINES[cat.upper()]:
        if n.startswith(start):
            return a
    raise SystemExit("line not found: " + start)


def cat_amt(name):
    return dict(ALLOC)[name]


CLOUD_OPS = line("Cloud infrastructure and operation", "Cloud operation, first 12 months")    # 18,000
MARKETING = cat_amt("Deployment and marketing")                                             # 15,000
PRODUCTION = cat_amt("Production working capital")                                          # 40,000
CONTINGENCY = cat_amt("Contingency")                                                        # 50,000
_units = PRODUCTION // UNIT_COST                                                            # first ten units
LABOUR = line("Production working capital", "Assembly, calibration") // _units              # 400
PACKING = line("Production working capital", "Packaging and delivery") // _units            # 200
assert LABOUR + PACKING == ASSEMBLY, "labour and packaging no longer add up to the concept note's 600"
EVAL_PW = line("AI development", "Performance evaluation on a patient-wise split")             # 7,000
EVAL_FUSION = line("AI development", "Feature-fusion training and ablation")                  # 5,000

# ── commercial Year 1, month by month, from model.py ──────────────────────────────────────────
Y1ROWS = M.ROWS[:12]
assert sum(r["new"] for r in Y1ROWS) * UNIT_COST == PRODUCTION, "first batch no longer equals the production line"
cust_months = []
for r in Y1ROWS:
    cust_months += [r["m"]] * (r["new"] + M.schools.get(r["m"], 0))
N_CUST = len(cust_months)                                          # 13 Year 1 customers
_base, _rem = divmod(MARKETING, N_CUST)
mkt = {m: 0 for m in range(1, 13)}
for i, m in enumerate(cust_months):
    mkt[m] += _base + (1 if i < _rem else 0)
assert sum(mkt.values()) == MARKETING


def month_lines(r):
    billed = r["sub"] // M.SUB
    sch = r["lic"] // M.LIC
    d = dict(new=r["new"], billed=billed, sch=sch,
             rev_dev=r["new"] * PRICE, rev_sub=billed * SUB_PRICE, rev_lic=sch * LIC_PRICE,
             c_dev=r["new"] * UNIT_COST, c_cloud=billed * CLOUD, c_res=billed * RESERVE,
             c_lic=sch * LIC_PLATFORM, o_mkt=mkt[r["m"]], o_sal=0)
    # No separate hosting expense: the seed's cloud operation line pays the per-facility cloud allowance that is
    # already in the cost of services (concept note), so counting it again as opex would double count it.
    d["rev"] = d["rev_dev"] + d["rev_sub"] + d["rev_lic"]
    d["cogs"] = d["c_dev"] + d["c_cloud"] + d["c_res"] + d["c_lic"]
    d["gp"] = d["rev"] - d["cogs"]
    d["opex"] = d["o_mkt"] + d["o_sal"]
    d["net"] = d["gp"] - d["opex"]
    assert d["gp"] == r["cash"], "gross profit no longer equals model.py's cash contribution"
    return d


ML = [month_lines(r) for r in Y1ROWS]
Y1 = {k: sum(d[k] for d in ML) for k in ML[0]}
assert Y1["gp"] == M.Y1


def year_tot(a, b):
    rows = [month_lines_any(r) for r in M.ROWS[a:b]]
    return {k: sum(d[k] for d in rows) for k in rows[0]}


def month_lines_any(r):
    billed, sch = r["sub"] // M.SUB, r["lic"] // M.LIC
    d = dict(rev=r["new"] * PRICE + billed * SUB_PRICE + sch * LIC_PRICE,
             cogs=r["new"] * UNIT_COST + billed * (CLOUD + RESERVE) + sch * LIC_PLATFORM,
             new=r["new"], billed=billed, sch=sch)
    d["gp"] = d["rev"] - d["cogs"]
    assert d["gp"] == r["cash"]
    return d


YR = [year_tot(0, 12), year_tot(12, 24), year_tot(24, 36)]
assert [y["gp"] for y in YR] == [M.Y1, M.Y2, M.Y3]

# ── pro forma balance sheet, end of commercial Year 1 ─────────────────────────────────────────
INV_SHARE = M.INVESTOR_SHARE
DEV_SPEND = SEED - CONTINGENCY - PRODUCTION - CLOUD_OPS - MARKETING       # pre-operating development
REPAID = round(INV_SHARE * Y1["net"])
RESERVE_HELD = Y1["c_res"]
# The cloud operation line is not a separate outflow: it is the cash that pays the cloud allowance (c_cloud, c_lic).
CASH = SEED - DEV_SPEND - PRODUCTION - MARKETING + Y1["rev"] - Y1["c_cloud"] - Y1["c_lic"] - REPAID
assert Y1["c_dev"] == PRODUCTION and Y1["o_mkt"] == MARKETING
INVESTOR_LIAB = SEED - REPAID
RETAINED = -DEV_SPEND + Y1["net"]
TOT_LIAB = INVESTOR_LIAB + RESERVE_HELD
assert CASH == TOT_LIAB + RETAINED, "balance sheet does not balance"
assert DEV_SPEND == 377_000 and Y1["opex"] == MARKETING
# alternative treatments of the seed (note to the balance sheet)
ALT_EQ_EQUITY = SEED - DEV_SPEND + Y1["net"] - REPAID          # seed as share capital, 40% paid as a distribution
assert CASH == RESERVE_HELD + ALT_EQ_EQUITY
ALT_GRANT_CASH = CASH + REPAID                                   # unconditional grant: no 40% share is paid
ALT_GRANT_EQUITY = SEED - DEV_SPEND + Y1["net"]
assert ALT_GRANT_CASH == RESERVE_HELD + ALT_GRANT_EQUITY
IP_FEES = line("Intellectual property and registration", "IPOPHL trademark") + \
    line("Intellectual property and registration", "Utility model")                     # expensed, not capitalised
PCT_TAX = round(0.03 * Y1["rev"])                                # 3% percentage tax, non-VAT (not included)
# accrual view of the school licences at M12: the unexpired months of each licence paid in Year 1
_unexp = [(m - 1) * M.schools[m] for m in M.schools if m <= 12]            # licence paid in m covers m..m+11
UNEARNED_LIC = sum(_unexp) * LIC_PRICE // 12
DEFERRED_LIC_COST = sum(_unexp) * LIC_PLATFORM // 12
ACCRUAL_DIFF = UNEARNED_LIC - DEFERRED_LIC_COST
assert UNEARNED_LIC == 22_500
# recovery at this plan's Year 1 overhead share, carried forward
OH_SHARE = Y1["opex"] / Y1["gp"]
_cum, NET_X500 = 0.0, None
for _r in M.ROWS:
    _cum += _r["cash"] * (1 - OH_SHARE)
    if _cum >= SEED:
        NET_X500 = _r["m"]
        break
INV_MONTH = M.investor_month(OH_SHARE)

# reach (Table 4 of the concept note)
REACH = {r[0]: r[1:4] for r in T_REACH[1:]}


def peso(n, paren=True):
    if n < 0 and paren:
        return f"(₱{-n:,})"
    return f"₱{n:,}"


def num(n):
    if n == 0:
        return "–"
    return f"({-n:,})" if n < 0 else f"{n:,}"


# ════════════════════════════════════════════════════════════════════════════════════════════════
# 2. FIGURES (matplotlib, rose theme, Arial to match the template's type)
# ════════════════════════════════════════════════════════════════════════════════════════════════
def make_figures():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    plt.rcParams.update({"font.family": FONT, "text.color": "#1a1a1a", "axes.edgecolor": LINE,
                         "xtick.color": "#555555", "ytick.color": "#555555"})
    os.makedirs(FIG_DIR, exist_ok=True)

    # Figure: allocation of the seed (one series; the two drivers in the deeper rose, direct labels)
    rows = sorted(ALLOC, key=lambda kv: -kv[1])
    fig, ax = plt.subplots(figsize=(6.3, 3.6), dpi=300)
    n = len(rows)
    for i, (name, amt) in enumerate(rows):
        y = n - 1 - i
        drv = name in ("Clinical validation", "AI development")
        ax.barh(y, amt, height=0.62, color=DEEP if drv else ROSE, zorder=3)
        ax.text(-3_000, y, name, ha="right", va="center", fontsize=8.2)
        ax.text(amt + 2_500, y, f"₱{amt:,}  ({amt / SEED * 100:.1f}%)", ha="left", va="center", fontsize=8)
    ax.set_xlim(0, 175_000); ax.set_ylim(-0.7, n - 0.3); ax.axis("off")
    fig.subplots_adjust(left=0.36, right=0.99, top=0.98, bottom=0.02)
    fig.savefig(os.path.join(FIG_DIR, "bp-seed-allocation.png"), facecolor="white")
    plt.close(fig)

    # Figure: cumulative cash contribution against the seed (one series + reference line)
    xs = [r["m"] for r in M.ROWS]
    ys = [r["cum"] for r in M.ROWS]
    fig, ax = plt.subplots(figsize=(6.3, 3.1), dpi=300)
    ax.plot(xs, ys, color=ROSE, lw=2, zorder=3)
    ax.axhline(SEED, color=MUTE, lw=1, ls=(0, (4, 3)), zorder=2)
    ax.text(1, SEED + 30_000, f"Seed requested, ₱{SEED:,}", fontsize=8, color="#555555")
    xm = M.X500
    ax.plot([xm], [M.ROWS[xm - 1]["cum"]], "o", ms=8, color=DEEP, mec="white", mew=2, zorder=4)
    ax.annotate(f"Commercial month {xm}\n(month {xm + M.OFFSET} from funding)", (xm, M.ROWS[xm - 1]["cum"]),
                xytext=(xm + 1.2, M.ROWS[xm - 1]["cum"] - 260_000), fontsize=8,
                arrowprops=dict(arrowstyle="-", color=MUTE, lw=0.8))
    for k in (12, 24, 36):
        ax.text(k, M.ROWS[k - 1]["cum"] + 45_000, f"₱{M.ROWS[k - 1]['cum']:,}", ha="center", fontsize=8)
    ax.set_xlim(0.5, 37.5); ax.set_ylim(0, 1_700_000)
    ax.set_xticks([1, 6, 12, 18, 24, 30, 36])
    ax.set_xlabel("Month of commercial operation", fontsize=8.5)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"₱{v / 1000:,.0f}k"))
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "bp-cumulative-contribution.png"), facecolor="white")
    plt.close(fig)

    # Figure: organizational chart (black and white with rose accents, no fills: house rule)
    fig = plt.figure(figsize=(6.3, 3.3), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 52); ax.axis("off")

    def node(x, y, title, name, w=27, h=10.5):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=1.2",
                                    fc="white", ec="#1a1a1a", lw=0.9))
        ax.plot([x - w / 2 + 1.5, x + w / 2 - 1.5], [y + h / 2 - 0.1] * 2, color=ROSE, lw=2.2)
        ax.text(x, y + 1.6, title, ha="center", va="center", fontsize=8.2, color=DEEP, fontweight="bold")
        ax.text(x, y - 2.0, name, ha="center", va="center", fontsize=8.2)

    node(50, 44, "Advisory Board", "advisers · clinicians · engineer", w=34)
    node(50, 26, "Chief Executive Officer", "Ahnycca Krish N. Malimban", w=34)
    node(18, 7, "Chief Technology Officer", "Hared Ray A. Cabrera", w=31)
    node(82, 7, "Chief Operating Officer", "Jarred Paul G. Llacuna", w=31)
    ax.plot([50, 50], [38.75, 31.25], color=MUTE, lw=1, ls=(0, (3, 2)))
    ax.text(51.5, 35, "advises, endorses", fontsize=7, color="#555555", va="center")
    ax.plot([50, 50], [20.75, 16.5], color="#1a1a1a", lw=0.9)
    ax.plot([18, 82], [16.5, 16.5], color="#1a1a1a", lw=0.9)
    for x in (18, 82):
        ax.plot([x, x], [16.5, 12.25], color="#1a1a1a", lw=0.9)
    fig.savefig(os.path.join(FIG_DIR, "bp-org-chart.png"), facecolor="white")
    plt.close(fig)


# ════════════════════════════════════════════════════════════════════════════════════════════════
# 3. DOCUMENT HELPERS (plain black type and ruled tables, as on the guideline pages)
# ════════════════════════════════════════════════════════════════════════════════════════════════
doc = None
TCOUNT = [0]
FCOUNT = [0]
HEADINGS = []          # (text, level) for the table of contents


def _font(run, size=11, bold=None, italic=None, color=INK):
    run.font.name = FONT
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    run.font.color.rgb = color


def add_runs(p, text, size=11, color=INK, italic=False):
    """**bold** and _italic_ spans."""
    for part in re.split(r"(\*\*[^*]+\*\*|_[^_]+_)", text):
        if not part:
            continue
        if part.startswith("**"):
            _font(p.add_run(part[2:-2]), size, True, italic, color)
        elif part.startswith("_") and part.endswith("_") and len(part) > 2:
            _font(p.add_run(part[1:-1]), size, False, True, color)
        else:
            _font(p.add_run(part), size, False, italic, color)


def P(text="", size=11, align=None, after=6, before=0, italic=False, color=INK, keep=False, indent=None,
      line=1.15):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after, pf.space_before, pf.line_spacing = Pt(after), Pt(before), line
    if align is not None:
        p.alignment = align
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if keep:
        pf.keep_with_next = True
    if indent is not None:
        pf.left_indent = Inches(indent)
    if text:
        add_runs(p, text, size, color, italic)
    return p


def H1(text, new_page=True):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after, pf.keep_with_next = Pt(0), Pt(10), True
    pf.page_break_before = new_page
    _font(p.add_run(text), 14, True)
    HEADINGS.append((text, 1))
    return p


def H2(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after, pf.keep_with_next = Pt(10), Pt(4), True
    _font(p.add_run(text), 11.5, True)
    HEADINGS.append((text, 2))
    return p


def bullets(items, size=11, indent=0.3):
    for it in items:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent, pf.first_line_indent = Inches(indent + 0.22), Inches(-0.22)
        pf.space_after, pf.line_spacing = Pt(3), 1.15
        pf.tab_stops.add_tab_stop(Inches(indent + 0.22))
        _font(p.add_run("•\t"), size)
        add_runs(p, it, size)


def numbered(items, size=11, indent=0.3):
    for i, it in enumerate(items, 1):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent, pf.first_line_indent = Inches(indent + 0.3), Inches(-0.3)
        pf.space_after, pf.line_spacing = Pt(3), 1.15
        pf.tab_stops.add_tab_stop(Inches(indent + 0.3))
        _font(p.add_run(f"{i}.\t"), size)
        add_runs(p, it, size)


def _cell_border(cell, sz=6, color="000000"):
    tcPr = cell._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:color"), color)
        b.append(e)
    tcPr.append(b)


def _shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), fill)
    tcPr.append(sh)


def caption(kind, title):
    if kind == "Table":
        TCOUNT[0] += 1
        n = TCOUNT[0]
    else:
        FCOUNT[0] += 1
        n = FCOUNT[0]
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after, pf.keep_with_next = Pt(8), Pt(4), True
    _font(p.add_run(f"{kind} {n}. "), 10.5, True)
    _font(p.add_run(title), 10.5, False, True)
    return n


def table(head, rows, widths, title=None, size=9.5, bold_rows=(), sub_rows=(), align_right=(), note=None,
          head_fill=None, total_last=False, indent_rows=(), keep_all=True):
    if title:
        caption("Table", title)
    t = doc.add_table(rows=1 + len(rows), cols=len(head))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    allrows = [head] + rows
    if total_last:
        bold_rows = tuple(bold_rows) + (len(rows) - 1,)
    for i, r in enumerate(allrows):
        tr = t.rows[i]
        trPr = tr._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); trPr.append(cs)
        if i == 0:
            hd = OxmlElement("w:tblHeader"); trPr.append(hd)
        for j, txt in enumerate(r):
            c = tr.cells[j]
            c.width = Inches(widths[j])
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            _cell_border(c)
            if i == 0 and head_fill:
                _shade(c, head_fill)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.line_spacing = 1.0
            if j in align_right and i > 0:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            if i == 0 and j in align_right:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            bold = i == 0 or (i - 1) in bold_rows
            if (i - 1) in indent_rows and j == 0:
                p.paragraph_format.left_indent = Inches(0.15)
            if (i - 1) in sub_rows:
                _shade(c, "F2F2F2")
            for k, piece in enumerate(str(txt).split("\n")):
                if k:
                    p = c.add_paragraph()
                    p.paragraph_format.space_after = Pt(1)
                    p.paragraph_format.line_spacing = 1.0
                if bold:
                    _font(p.add_run(piece.replace("**", "")), size, True)
                else:
                    add_runs(p, piece, size)
    for j, w in enumerate(widths):
        t.columns[j].width = Inches(w)
    n_keep = len(allrows) - 1 if (len(allrows) <= 16 and keep_all) else 3
    for tr in t.rows[:n_keep]:
        for c in tr.cells:
            for p in c.paragraphs:
                p.paragraph_format.keep_with_next = True
    if note:
        P(note, 9, after=8, before=3, italic=True, color=GREY, align=WD_ALIGN_PARAGRAPH.LEFT)
    else:
        P("", after=4)
    return t


def figure(path, width, title, note=None):
    caption("Figure", title)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = bool(note)
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(path, width=Inches(width))
    if note:
        P(note, 9, after=8, italic=True, color=GREY, align=WD_ALIGN_PARAGRAPH.LEFT)


def page_field(par):
    r = par.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = " PAGE "
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    r._r.append(f1); r._r.append(it); r._r.append(f2)
    _font(r, 9.5, color=GREY)


def _continue_numbering(sec):
    for e in sec._sectPr.findall(qn("w:pgNumType")):
        sec._sectPr.remove(e)


def set_margins(sec, top=1.0, bottom=1.0, left=1.0, right=1.0):
    sec.top_margin, sec.bottom_margin = Inches(top), Inches(bottom)
    sec.left_margin, sec.right_margin = Inches(left), Inches(right)


# ════════════════════════════════════════════════════════════════════════════════════════════════
# 4. THE PLAN
# ════════════════════════════════════════════════════════════════════════════════════════════════
def build(toc_pages=None):
    global doc
    doc = Document()
    TCOUNT[0] = FCOUNT[0] = 0
    HEADINGS.clear()
    st = doc.styles["Normal"]
    st.font.name = FONT; st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    set_margins(sec)

    # ── Cover (guideline 10) ──────────────────────────────────────────────────────────────────
    p = P(align=WD_ALIGN_PARAGRAPH.CENTER, after=2, before=0)
    p.add_run().add_picture(os.path.join(FIG_DIR, "logo-mark.png"), width=Inches(0.95))
    P("RESONDI", 15, align=WD_ALIGN_PARAGRAPH.CENTER, after=2).runs[0].bold = True
    P("AI-assisted smart stethoscope and cardiopulmonary monitoring platform", 9.5,
      align=WD_ALIGN_PARAGRAPH.CENTER, color=GREY, after=90)
    p = P(align=WD_ALIGN_PARAGRAPH.CENTER, after=60)
    _font(p.add_run("BUSINESS PLAN"), 40, True)
    P("**Address of the Proposed Business**", 11.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
    for s in ["RESONDI (TEAM WHEEZARDS)", "PUERTO PRINCESA CITY NATIONAL SCIENCE HIGH SCHOOL",
              "PUERTO PRINCESA CITY, PALAWAN, PHILIPPINES", "resondi.base44.app"]:
        P(s, 11.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
    P("", after=70)
    P("Prepared by:", 11.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
    P("**(The Owners)**", 11.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    for s in ["AHNYCCA KRISH N. MALIMBAN", "HARED RAY A. CABRERA", "JARRED PAUL G. LLACUNA"]:
        P(s, 11.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
    P("", after=30)
    P("5 December 2026", 10, align=WD_ALIGN_PARAGRAPH.CENTER, color=GREY)

    # ── Brand page (guideline 6) ──────────────────────────────────────────────────────────────
    p = P(align=WD_ALIGN_PARAGRAPH.CENTER, before=230, after=14)
    p.paragraph_format.page_break_before = True
    p.add_run().add_picture(os.path.join(FIG_DIR, "logo-wordmark.png"), width=Inches(3.0))
    P("Resondi", 16, align=WD_ALIGN_PARAGRAPH.CENTER, after=6).runs[0].bold = True
    P("Every breath, every heartbeat carries information.", 12.5, align=WD_ALIGN_PARAGRAPH.CENTER,
      italic=True, after=4)

    # ── Table of contents (guideline 14) ──────────────────────────────────────────────────────
    p = P(align=WD_ALIGN_PARAGRAPH.CENTER, after=24)
    p.paragraph_format.page_break_before = True
    _font(p.add_run("TABLE OF CONTENTS"), 14, True)
    toc = ["I. INTRODUCTION", "II. EXECUTIVE SUMMARY", "III. ENVIRONMENTAL ANALYSIS",
           "IV. BUSINESS DESCRIPTION", "V. ORGANIZATIONAL PLAN", "VI. PRODUCTION PLAN",
           "VII. OPERATION PLAN", "VIII. MARKETING PLAN", "IX. FINANCIAL PLAN", "APPENDICES"]
    for h in toc:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(14)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        pg = (toc_pages or {}).get(h, "")
        _font(p.add_run(f"{h}\t{pg}"), 12)

    # ── body section: page numbers from 1 ─────────────────────────────────────────────────────
    body = doc.add_section(WD_SECTION.NEW_PAGE)
    set_margins(body)
    body.footer.is_linked_to_previous = False
    fp = body.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    page_field(fp)
    pg = OxmlElement("w:pgNumType"); pg.set(qn("w:start"), "1"); body._sectPr.append(pg)
    doc.sections[0].footer.is_linked_to_previous = False

    y1_fac = sum(r["new"] for r in Y1ROWS)
    y1_sch = sum(M.schools.get(m, 0) for m in range(1, 13))
    fac24 = sum(r["new"] for r in M.ROWS[:24])
    fac36 = sum(r["new"] for r in M.ROWS[:36])
    sch_total = int(REACH['Schools licensed, cumulative'][2])
    assert int(REACH['Facilities deployed, cumulative'][2]) == fac36

    # ══ I. INTRODUCTION (guideline 3) ═══════════════════════════════════════════════════════════
    H1("I. INTRODUCTION", new_page=False)
    H2("A. Business Introduction")
    P(f"**Resondi** is a proposed health-technology business based in Puerto Princesa City, Palawan, founded by "
      "three senior high school students of Puerto Princesa City National Science High School: Ahnycca Krish N. "
      "Malimban, Hared Ray A. Cabrera and Jarred Paul G. Llacuna (Team Wheezards). It is a manufacturing and "
      "service business: the team assembles a low-cost smart stethoscope and runs the web platform that stores, "
      "analyses and routes its recordings for review by a licensed practitioner. It will sell a device at "
      f"{peso(PRICE)}, a platform subscription from {peso(SUB_PRICE)} per facility per month, and a "
      f"{peso(LIC_PRICE)} yearly school licence for nursing and medical schools. Its customers are institutions "
      "(rural health units, municipal health centres, private clinics and schools), and the patients they serve "
      "benefit through the health workers who use it. Its purpose is to turn each act of listening to the lungs "
      "and heart into a recording that can be compared with the same chest site at the next visit and reviewed by "
      f"a clinician who was not in the room. The start-up capital needed is **{peso(SEED)}**, requested as seed "
      "investment from an investor or funding programme; it is not yet secured, and the founders contribute their "
      "time without pay.", after=8)
    P("Resondi is a research prototype, not a registered medical device. It is a screening and documentation aid: "
      "it does not diagnose, and every AI-assisted result is meant to be confirmed by a practitioner.", 10,
      italic=True, color=GREY)

    # ══ II. EXECUTIVE SUMMARY (guideline 12) ════════════════════════════════════════════════════
    H1("II. EXECUTIVE SUMMARY")
    H2("A. Business Overview")
    P("Resondi is an AI-assisted smart stethoscope with a web platform. The device, built on an ESP32 board, "
      "records lung sounds at seven guided chest sites and heart sounds at five, saves each recording to a "
      "microSD card, and serves its own page over its own Wi-Fi network, so recording works with no internet. "
      "The platform files every recording by patient and site, runs the AI models, and "
      f"{GATE_FLOW}. We will sell to institutions, not to patients: rural health units and municipal health "
      "centres, nursing and medical schools, and private clinics, starting in Palawan. We will earn money from "
      "three streams: the device "
      f"({peso(PRICE)}, about half of it margin), the monthly platform subscription ({peso(SUB_PRICE)} on the "
      f"Essential tier), and the {peso(LIC_PRICE)} yearly school licence.")
    H2("B. Vision, Mission, Goals, and Objectives (VMGO)")
    bullets([
        "**Vision:** Every lung and heart examination in Philippine primary care leaves behind a recording that a "
        "clinician can hear again and compare with the last one.",
        "**Mission:** We build affordable, offline-capable tools that guide health workers to record the same "
        "chest sites the same way and route each recording to a licensed practitioner.",
        f"**Goal:** Reach the obtainable market of {fac36} health facilities and {sch_total} schools by the end of "
        "the third year of commercial operation, with every AI-assisted result reviewed by a practitioner.",
        f"**Objectives:** (1) Sign {y1_fac} facilities and {y1_sch} school licences in the first commercial year, "
        f"training {REACH['Health workers trained, cumulative'][0]} health workers. (2) Bring cumulative gross "
        f"profit past the {peso(SEED)} seed by commercial month {M.X500} (month {M.X500 + M.OFFSET} from funding).",
    ])
    P("Note. Drafts from the concept note's value proposition; the team has not adopted an official vision or "
      "mission statement.", 9, italic=True, color=GREY,
      align=WD_ALIGN_PARAGRAPH.LEFT)
    H2("C. Competitive Advantage")
    P("The imported digital stethoscopes reviewed guide at most a four-point cardiac exam (or, in one case, a "
      "parent's home examination), none documents same-site comparison across visits, and Eko's AI is not sold "
      "in the Philippines or ASEAN. Resondi captures at guided sites without a network and does the comparison "
      f"and review on its platform, with a {peso(PRICE)} device: it costs less, records with no signal, and is "
      "built around practitioner review.")
    H2("D. Profitability and Business Support")
    P(f"Every device sold at {peso(PRICE)} would return {peso(M.DEV)} of margin over its {peso(UNIT_COST)} fully "
      f"loaded cost, and every Essential subscription would leave {peso(M.SUB)} a month after cloud and replacement "
      f"costs, so the business would be profitable per unit from the first sale. Modelled month by month, gross profit is "
      f"{peso(M.Y1)} in commercial Year 1, {peso(M.Y2)} in Year 2 and {peso(M.Y3)} in Year 3; cumulative "
      f"gross profit passes the {peso(SEED)} seed in commercial month {M.X500}. Costs stay low: no founder is paid "
      "during development and devices are built only against confirmed orders. Support comes from the school's "
      "research advisers, consulting physicians, and the requested seed investor (40% of net earnings until the "
      "seed is returned, plus an agreed equity stake).")

    # ══ III. ENVIRONMENTAL ANALYSIS (guideline 5) ═══════════════════════════════════════════════
    H1("III. ENVIRONMENTAL ANALYSIS")
    H2("A. Industry Trends and External Factors (PESTEL Analysis)")
    P("Heart and lung disease lead Philippine mortality: of 701,884 deaths registered in 2024, ischaemic heart "
      "disease caused 134,074 and pneumonia 47,260 (Philippine Statistics Authority, 2026). Care for both starts "
      "at the primary level, which receives about four percent of total health spending, and only half of "
      "Filipinos can reach a rural health unit within thirty minutes (Department of Health, 2020). The Universal "
      "Health Care Act (RA 11223) is moving money and services toward that level, and since 2020 facilities have "
      "become used to telemedicine and digital records. Buyers want low cost, equipment that works where the "
      "signal is weak, and tools that let a midwife or nurse do more where no physician is resident. The main "
      "challenges are medical-device registration with the FDA, slow yearly local-government procurement, and "
      "scepticism toward AI in clinical work.")
    table(["Factor", "Example of Factor", "Possible Impact on Resondi"], [
        ["Political", "Universal Health Care Act (RA 11223); DOH and DOST-PCHRD health-technology programmes",
         "Creates budget and mandate at the primary level; offers funding and endorsement routes. LGU leadership "
         "changes can stop a purchase mid-cycle."],
        ["Economic", "Imported electronic stethoscopes list from about ₱11,500 (Eko CORE 300) to ₱22,000 and more before "
         "shipping and duties; LGU equipment budgets are small",
         f"A {peso(PRICE)} device and a monthly fee fit an operating budget better than a capital purchase; "
         "component prices move with the exchange rate."],
        ["Social", "Physician shortage in island provinces; task shifting to midwives and nurses",
         "Raises demand for guided recording a health worker can do and a remote physician can review; some "
         "workers prefer the familiar acoustic stethoscope."],
        ["Technological", "Cheaper MEMS microphones and edge AI; open lung and heart sound datasets",
         "Lowers development cost; also lets better-funded rivals add similar software."],
        ["Environmental", "Electronic waste; limited e-waste collection in the provinces",
         "Needs a repair-first service model (spare units, recalibration) and a take-back plan for dead units."],
        ["Legal", "FDA Act (RA 9711) registration; Data Privacy Act (RA 10173)",
         "No clinical sale before registration, so the school channel opens first; recordings are sensitive "
         "personal information and need a Data Protection Officer and consent records."],
    ], [1.15, 2.45, 2.9], title="PESTEL Analysis", note="Note. Factors condensed from the PESTLE table of the "
          "Resondi concept note (6 November 2026).")
    H2("B. SWOT Analysis")
    table(["Strengths", "Weaknesses"], [
        ["1. Working field prototype and platform: version 2.0 of the device is built, not yet evaluated, and "
         "records offline at guided sites; the platform stores, analyses and routes recordings for practitioner "
         "review.",
         "1. Model performance is modest: the lung model reaches 40.0% balanced accuracy in cross-validation "
         "(chance is 25%), and no model has been tested on Resondi recordings with clinician labels."],
        [f"2. Low cost: {peso(PRICE)} against about ₱11,500–₱22,000 and up for an imported electronic "
         "stethoscope, with "
         f"about 50% margin per device.",
         "2. The recording-quality check takes about 145 seconds per recording, and the device-to-platform link is "
         "still manual (memory card or phone Wi-Fi transfer)."],
    ], [3.25, 3.25], size=9.5, head_fill="F2F2F2", title="SWOT Analysis: Strengths and Weaknesses")
    table(["Opportunities", "Threats"], [
        ["1. Universal Health Care reforms and DOH/DOST health-technology funding point budgets at primary care.",
         "1. Eko's CORE 300 (USD 199–249, October 2026) narrows the price gap; better-funded firms could copy the "
         "workflow."],
        ["2. No public Filipino lung-sound dataset was found; consented recordings from deployments would be an "
         "asset competitors cannot easily buy.",
         "2. FDA registration or reclassification to a higher device class could delay clinical sales; slow LGU "
         "procurement cycles."],
    ], [3.25, 3.25], size=9.5, head_fill="F2F2F2", title="SWOT Analysis: Opportunities and Threats",
          note="Note. Model results are from the team's "
          "model-results summary; all are on public datasets, patient-wise.")
    H2("C. Competitor Analysis (Competitive Matrix)")
    eko500 = row(T_DEVICES, "Eko CORE 500")
    eko300 = row(T_DEVICES, "Eko CORE 300")
    lit = row(T_DEVICES, "3M Littmann CORE")
    table(["Criteria", "Resondi", "Competitor 1: Eko Health (CORE 500 / CORE 300)",
           "Competitor 2: 3M Littmann CORE Digital", "Competitor 3: conventional acoustic stethoscope"], [
        ["Business name", "Resondi (Team Wheezards)", "Eko Health, United States", "3M Littmann (Eko-powered)",
         "Many brands"],
        ["Target customers", "Rural health units, health centres, clinics, nursing and medical schools",
         "Clinicians and hospitals in the US, Canada, Europe, Australia and New Zealand",
         "Clinicians and hospitals", "Every health worker"],
        ["Product and price", f"Device {peso(PRICE)} + subscription from {peso(SUB_PRICE)} per facility per month",
         f"CORE 500 {eko500[1]}; CORE 300 {eko300[1]}, before shipping and duties", f"{lit[1]} (about ₱22,000) before "
         "shipping and duties", "₱500 – ₱3,000"],
        ["Product quality", "Research prototype; records 16 kHz WAV at guided sites; AI results are modest and "
         "reviewed by a practitioner; not FDA-registered", "Cleared medical devices; heart AI only",
         "Cleared medical device; murmur AI only", "Proven acoustic instrument; keeps no recording"],
        ["Main strength", "Guided lung and heart sites, offline capture, low price; same-site comparison over visits "
         "(Clinical tier, after the funded build)",
         "Brand, regulatory clearance, cardiac AI", "Brand trusted by clinicians",
         "Cheap, familiar, universal"],
        ["Main weakness", "Unregistered; AI not yet tested on device recordings; manual device-to-platform "
         "transfer", "AI (Eko+) not sold in the Philippines or ASEAN; no lung AI; needs internet",
         "AI behind Eko+, not sold in the Philippines; no lung AI", "No record to compare or review later"],
        ["Selling method", "Offline: direct institutional sale and LGU procurement; online platform",
         "Online and distributors (import only here)", "Online and distributors (import only here)",
         "Offline medical supply stores and online shops"],
    ], [1.0, 1.45, 1.4, 1.3, 1.35], size=8.5, title="Competitive Matrix", keep_all=False,
          note="Note. List prices as published in October 2026 (concept note, Table 10); a Philippine buyer pays "
               "more after shipping and duties.")
    H2("D. Business Strategies")
    table(["Business Strategy", "How Will It Help Resondi?"], [
        ["1. Open the school channel first (school licence and Teaching bundle).",
         "A teaching tool carries a lighter regulatory burden than a clinical device, earns revenue while clinical "
         "validation runs, and puts Resondi in the hands of future nurses and doctors (addresses the FDA threat)."],
        ["2. Price as an operating cost: a low device price plus a monthly subscription, and prepaid bundles.",
         "Fits LGU and clinic budgets that cannot fund an ₱11,500–₱22,000 capital purchase (uses Opportunity 1 "
         "and answers Eko's price cut)."],
        ["3. Build a consented, clinician-labelled Filipino recording library from every deployment.",
         "Improves the AI for every user and becomes an asset that is slow for a competitor to copy "
         "(answers the copying threat and the weak-model weakness)."],
        ["4. Fix the two technical gaps first: a faster quality check and an automatic device-to-platform link.",
         "Turns a prototype a practitioner can use deliberately into one a busy clinic can use on every patient."],
    ], [2.6, 3.9], title="Business Strategies")

    # ══ IV. BUSINESS DESCRIPTION (guideline 13) ═════════════════════════════════════════════════
    H1("IV. BUSINESS DESCRIPTION")
    H2("A. Product or Service Description")
    P("Resondi offers one product in three parts. The **device** pairs an acoustic chest piece with a digital "
      "MEMS microphone, an ESP32 board, a 32 GB microSD card, a 20 × 4 display, Heart and Lungs buttons and a "
      "10,000 mAh battery in a 3D-printed PLA case (173 × 80 × 70 mm); it records 15-second, 16 kHz WAV files "
      "under Heart or Lungs and serves its own page at 192.168.4.1. The **platform** guides the health worker "
      "through seven lung and five heart sites, stores each recording by patient and site, suggests one of four "
      "lung-sound patterns or, for the heart, a heart rate and a murmur flag, and "
      f"{GATE_FLOW}; on the Clinical tier it also shows the same site from an earlier visit beside today's. The "
      "**subscription** pays for the platform, model updates, backup and device replacement, and the customers "
      "(rural health units, health centres, clinics and schools) get a recording a second clinician can hear and "
      "compare, rather than a line of handwriting.")
    P("What makes it different is guided recording at fixed chest sites, offline capture with no app install, "
      "practitioner review built into the workflow and, on the Clinical tier, comparison of the same site across "
      "visits. Its limits are stated plainly: the AI results are modest (lung model 40.0% balanced accuracy in "
      "cross-validation against 25% chance; murmur sensitivity 66.7%, short of the 80% target) and untested on "
      "Resondi recordings with clinician labels; the quality check takes about 145 seconds per recording; and the "
      "automatic device-to-platform link is not built, so recordings move on the memory card or through a phone "
      "that joins the device's Wi-Fi and uploads them.")
    figure(os.path.join(ROOT, "figures", "Resondi-Device-3D-Labelled.png"), 5.7,
           "The Resondi Device, Enclosure Version 2.0",
           "Note. Concept render from the team's Blender model; proportions and the internal layout are "
           "illustrative. The printed enclosure measures 173 × 80 × 70 mm. All field results in this plan came from "
           "the earlier field build (electret microphone on a MAX4466, Bluetooth Low Energy); version 2.0 has not "
           "yet been evaluated.")
    table(["Product or tier", "Price", "Who it is for", "What it includes", "Available"], [
        ["Device", peso(PRICE) + " one time", "Any buying institution", "The Resondi smart stethoscope",
         "Built; clinical sale after FDA notification"],
        ["Essential", peso(TIER_PRICES[0]) + " per facility per month", "One facility, 1 device, 2 users",
         "Guided capture, quality check, AI suggestion, practitioner review, offline capture, backup, model updates",
         "Built; clinical sale after FDA notification"],
        ["Clinical", peso(TIER_PRICES[1]) + " per facility per month", "One facility, 3 devices, 8 users",
         "Essential plus same-site (longitudinal) comparison, rehabilitation module, role-based access and audit log, "
         "monthly facility report", "After the funded build"],
        ["Network", peso(TIER_PRICES[2]) + " per facility per month (3 facilities minimum)",
         "A cluster of facilities", "Clinical plus routing to a remote clinician, cluster dashboard, DOH/LGU data "
         "export, quarterly clinical review, yearly refresher training", "After the funded build"],
        ["School licence", peso(LIC_PRICE) + " per school per year", "Nursing and medical schools",
         "A cohort of student accounts; covers two enrolled devices, bought separately (Teaching bundle)",
         "Built (education use)"],
    ], [0.95, 1.2, 1.15, 2.2, 1.0], size=8.5, title="Products, Services and Prices",
          note="Note. Prices from the concept note (Tables 5 and 7); the tiers are a proposal no buyer has agreed "
               "to yet. Some Clinical features (same-site comparison, exercise plans) already run in the app but "
               "have not been evaluated with users. No clinical sale is made before FDA notification. Four health "
               "workers are trained per facility (Section VIII) for cover; Essential has two user accounts, so a "
               "facility needing more moves to Clinical, which the revenue model does not count.")
    H2("B. Business Location")
    P("Resondi operates from Puerto Princesa City, Palawan, where the founders study and assemble and test the "
      "devices. It suits the business because the first customers are the rural health units, clinics and "
      "schools of Palawan and MIMAROPA, an island region with few resident physicians, where the team has "
      "clinical and school contacts and can deliver, train and service devices in person. A street address and "
      "a location map are not recorded.")
    H2("C. Business Core Values")
    bullets([
        "**Honesty with numbers.** We publish results as they are, including weak ones (6 of 15 field "
        "recordings, 40%, matched the reference with the original model, since withdrawn; who set the reference "
        "labels was not recorded), and we never call the device validated or diagnostic. In "
        "practice: every brochure, report and pitch states what exists and what is still to be built.",
        f"**Patient safety through professional oversight.** {GATE} In practice: the review step is in every "
        "subscription tier, including the cheapest.",
        "**Respect for privacy.** Recordings belong to the facility and the patient. In practice: consent for "
        "research use is asked separately and can be refused without affecting care, and a Data Protection "
        "Officer will be named before deployment.",
        "**Teamwork and responsibility.** Every task has one named owner. In practice: every phase's exit "
        "criterion has an owning founder, with a second founder supporting.",
    ])

    # ══ V. ORGANIZATIONAL PLAN (guideline 4) ════════════════════════════════════════════════════
    H1("V. ORGANIZATIONAL PLAN")
    H2("A. Business Ownership")
    P("Resondi will be a **corporation** registered with the Securities and Exchange Commission within two "
      "months of funding; today it is an unregistered school research project. The three founders will own it "
      "together in shares not yet recorded, held in trust by an adult incorporator (the research adviser or a "
      "parent or guardian) until each turns 18, and the seed investor will receive an agreed equity stake. "
      "Ownership of the intellectual property is still to be formalised with the school by an assignment "
      "agreement.")
    H2("B. Organizational Structure and Management Team")
    figure(os.path.join(FIG_DIR, "bp-org-chart.png"), 6.0, "Organizational Chart of Resondi",
           "Note. The Advisory Board (research advisers, consulting clinicians, an electronics engineer and the "
           "practitioner reviewer network) reviews and endorses; it holds no delivery responsibility. Its members "
           "are not named in this plan.")
    table(["Name of Member", "Position", "Relevant Skills or Qualifications", "Main Responsibilities"], [
        ["Ahnycca Krish N. Malimban", "Chief Executive Officer (CEO)",
         "Senior high school researcher; sole author of the Resondi research plan and IMRaD paper; leads AI and "
         "data for the team",
         "Strategy, sales and partnerships; dataset, model retraining and the product claim; FDA registration "
         "and regulatory file; marketing budget"],
        ["Hared Ray A. Cabrera", "Chief Technology Officer (CTO)",
         "Senior high school student; builds the Resondi web platform and its cloud side",
         "Web app and cloud operation, backup, releases and security; operational Data Protection Officer role"],
        ["Jarred Paul G. Llacuna", "Chief Operating Officer (COO)",
         "Senior high school student; builds the Resondi hardware",
         "Device assembly, testing and field service; clinical relationships and validation studies; finance "
         "and administration"],
        ["Advisory Board (names not listed)", "Advisers",
         "Research advisers (including a qualified scientist) from the school's research programme; consulting "
         "clinicians; an electronics engineer; the practitioner reviewer network",
         "Review, endorse and approve; no delivery role"],
    ], [1.35, 1.15, 1.95, 2.05], size=9, title="Members of the Management Team",
          note="Note. All three founders are senior high school students at Puerto Princesa City National Science "
               "High School; individual awards and achievements are not recorded. The team won the regional round "
               "of the Philippine Startup Challenge XI on 26 October 2026. No role is salaried during development; "
               "the first paid hires are a field service technician (at about 25 facilities) and a support officer "
               "(at about 50).")

    # ══ VI. PRODUCTION PLAN (guideline 9) ═══════════════════════════════════════════════════════
    H1("VI. PRODUCTION PLAN")
    H2("A. Production or Service Process")
    numbered([
        "**Purchasing materials:** buy the parts on the bill of materials (Appendix C) for a batch of units against "
        "confirmed orders.",
        "**Printing the enclosure:** print the case, base and chest-piece mount in PLA on an FDM 3D printer.",
        "**Assembling:** mount the ESP32, INMP441 microphone, microSD module, 20 × 4 display, buttons, LEDs, boost "
        "converter and battery on the circuit board and wire them; fix the parts with M3 bolts and brass inserts.",
        "**Loading the firmware:** install the recording firmware (15-second, 16 kHz, 16-bit WAV; Heart and Lungs "
        "folders; own Wi-Fi network and web page).",
        "**Checking quality:** functional test and calibration of every unit before dispatch (record, save, play "
        "back, display, Wi-Fi).",
        "**Packaging:** pack the unit with printed quick-reference guides for the seven lung and five heart sites.",
        "**Delivery and onboarding:** deliver, set up the facility on the platform, and train its health workers "
        "on site.",
    ])
    P("_Purchasing materials → Printing → Assembling → Loading firmware → Checking quality → Packaging → "
      "Delivery and training._", 10, align=WD_ALIGN_PARAGRAPH.CENTER)
    H2("B. Production or Service Schedule")
    P(f"Devices are built in small batches as orders are confirmed, not for stock. The first batch of "
      f"{y1_fac} saleable units is funded by the {peso(PRODUCTION)} production line of the seed; later batches "
      "are paid from earlier sales and from deposits on purchase orders. Assembly stays in-house until demand "
      "passes about 100 units, then moves to a contract assembler. The service runs every working day: "
      "facilities record examinations, the platform stores and analyses them, and practitioners review them.")
    table(["Period", "New devices produced and sold", "Rhythm", "Facilities using the service at year end"], [
        ["Commercial Year 1", str(YR[0]["new"]), "About one a month (months 1–10)", str(y1_fac)],
        ["Commercial Year 2", str(YR[1]["new"]), "One or two a month", str(fac24)],
        ["Commercial Year 3", str(YR[2]["new"]), "About two a month", str(fac36)],
    ], [1.4, 1.6, 1.9, 1.6], title="Production Schedule", align_right=(1, 3),
          note="Note. Units follow the acquisition ramp of the team's revenue model: one device "
               "per facility. School devices and pilot devices are not counted; pilot devices (about ₱32,000, "
               "including spares and school units) are not in the budget.")
    H2("C. Equipment and Suppliers")
    hw = LINES["HARDWARE REFINEMENT"]
    table(["Equipment", "Quantity", "Estimated Total Cost"],
          [[n, "lot", peso(a)] for n, a in hw]
          + [["FDM 3D printer, soldering tools, computer (school laboratory equipment)", "not recorded",
              "not budgeted"],
             ["Total", "", peso(sum(a for _, a in hw))]],
          [3.9, 1.0, 1.6], title="Equipment Requirements", align_right=(2,), total_last=True,
          note="Note. The budgeted items are the hardware refinement line of the seed (concept note, Table 16). "
               "The team uses school laboratory equipment, which is excluded from the budget; which tools are used "
               "and their quantities are not recorded.")
    table(["Supplier", "Materials or Products Supplied", "Location", "Payment Terms"], [
        ["Not recorded", "Electronic parts: ESP32 board, INMP441 microphone, LCD, microSD card and module, boost "
         "converter, battery, switches, LEDs, resistors, wire, circuit board", "Not recorded", "Not recorded"],
        ["Not recorded", "Acoustic stethoscope set (chest piece)", "Not recorded", "Not recorded"],
        ["In-house printing", "PLA enclosure; filament supplier not recorded", "Puerto Princesa City", "—"],
        ["Base44 (online app platform)", "Hosting of the Resondi web platform", "Online", "Plan and terms not "
         "recorded"],
    ], [1.5, 2.6, 1.2, 1.2], size=9, title="List of Suppliers",
          note="Note. The bill of materials gives preliminary Philippine-market prices that may vary by supplier, "
               "shipping, quality and availability; the suppliers themselves were not recorded.")
    H2("D. Estimated Production Cost")
    table(["Cost Component", "Estimated Cost per Unit"], [
        ["Raw materials / parts (bill of materials, Appendix C)", peso(int(BOM.TOTAL))],
        ["Battery protection, charging circuit and production allowance", peso(ALLOWANCE)],
        ["Direct labour: assembly, calibration and functional test", peso(LABOUR)],
        ["Packaging and delivery to the facility", peso(PACKING)],
        ["Total estimated production cost per device", peso(UNIT_COST)],
    ], [4.5, 2.0], title="Estimated Production Cost", align_right=(1,), total_last=True,
          note=f"Note. Per-unit cost once the design is frozen (concept note, Table 6). Labour is an allowance; "
               f"the founders are unpaid. The service has its own monthly direct cost per facility: cloud "
               f"{peso(CLOUD)} and replacement reserve {peso(RESERVE)}.")

    # ══ VII. OPERATION PLAN (guideline 7) ═══════════════════════════════════════════════════════
    H1("VII. OPERATION PLAN")
    H2("A. Daily Business Operations")
    P("The support desk works on working days (Monday to Friday) and answers every request within one business "
      "day; its hours are not yet set. A day in operation runs as follows:")
    numbered([
        "**At the facility:** a health worker picks Lung or Heart mode and records the guided sites; the plan "
        "assumes three examinations a facility per working day. The device works offline.",
        "**Transfer:** recordings reach the platform on the microSD card or through a phone that joins the "
        "device's Wi-Fi and uploads them (the automatic gateway is not built).",
        "**Analysis and review:** the platform grades recording quality, suggests a lung-sound pattern or a heart "
        f"rate and murmur flag, and {GATE_FLOW}; the practitioner confirms, changes or asks for a repeat.",
        "**Back office:** the team answers support requests, prepares devices for confirmed orders, and monitors "
        "the platform and backups.",
        f"**Orders and payments:** LGUs buy through their procurement process; clinics and schools buy "
        f"directly. The device is paid on purchase; the subscription is billed monthly from the month after "
        f"installation; school licences and bundles are paid a year in advance. Payment channels (bank, cheque, "
        f"e-wallet) are not recorded.",
    ])
    H2("B. Inventory, Quality, and Safety Management")
    P("Stock is kept small: units are built in batches against confirmed orders, and one spare unit is held for "
      "every cluster of five facilities. Every unit passes a functional test before dispatch and a calibration "
      "check each year. On the service side, the platform grades every recording good, acceptable or poor before "
      f"analysis, and a poor recording is repeated rather than analysed. {GATE} Recordings are sensitive personal information under "
      "the Data Privacy Act: access is by role, and encryption of stored recordings and a registered Data "
      "Protection Officer will be in place before deployment. The device itself is cleaned between patients like "
      "any stethoscope; the cleaning procedure is not yet written.")
    H2("C. Customer Service and Risk Management")
    P("Complaints, suggestions and requests come in through the support desk and are answered within one "
      "business day. A faulty device is swapped within five working days and repaired; a lost recording is "
      "restored from backup within 24 hours of the request; feedback from facilities is reviewed at the end of "
      "the pilot, together with the subscription price.")
    picks = ["Classification performance", "Team disperses", "Device is classified", "Breach or loss",
             "Local government procurement", "Device failure"]
    rk = []
    plain = {  # plain wording and spelled-out FDA terms; the source cells are checked so a change there stops the build
        "Classification performance remains weak after retraining on a patient-wise split":
            "Classification performance stays weak, at 40.0% balanced accuracy after patient-wise retraining",
        "Device is classified above Class A, requiring a CMDR rather than a CMDN":
            "Device is classified above Class A, requiring a Certificate of Medical Device Registration (CMDR) "
            "rather than a Certificate of Medical Device Notification (CMDN)",
    }
    for i, k in enumerate(picks, 1):
        r = row(T_RISK, k)
        resp, _, owner = r[3].rpartition(" — ")
        if "Data Protection Officer designated from the first recording" in resp:     # as in Section IV.C
            resp = resp.replace("designated from the first recording", "named before deployment")
        if "CDRRHR" in resp:
            assert resp.count("from the CDRRHR") == 1
            resp = resp.replace("from the CDRRHR", "from the FDA's Center for Device Regulation, Radiation Health, "
                                "and Research (CDRRHR)")
        name = r[0]
        if k in ("Classification performance", "Device is classified"):
            assert name in plain, name
            name = plain[name]
        rk.append([f"{i}. {name} (likelihood {r[1].lower()}, impact {r[2].lower()})", f"{resp} ({owner})"])
    rk.append([f"{len(rk) + 1}. False reassurance from an unreviewed \"no murmur\" or \"no abnormal pattern\" "
               "result (likelihood medium, impact high; graded by this plan)", GATE_RISK])
    table(["Possible Business Risk", "Prevention or Solution"], rk, [2.6, 3.9], size=9,
          title="Business Risks and Solutions", note="Note. Risks 1–6 from the risk register of the concept note "
          "(Table 12); risk 7 is added by this plan, after a clinical review of the app found that patients saw "
          "AI results before practitioner review.")

    # ══ VIII. MARKETING PLAN (guideline 2) ══════════════════════════════════════════════════════
    H1("VIII. MARKETING PLAN")
    H2("A. Target Market and Customer Needs")
    P("Our buyers are institutions: rural health units and municipal health centres (3,518 nationwide, "
      "the serviceable market), nursing and medical schools, and private clinics, starting in Palawan and "
      "MIMAROPA; the users are their midwives, nurses and physicians, and the patients benefit through them. "
      "They need a cheap, sturdy way to record lung and heart sounds that works without signal, can be compared "
      "with the last visit, and can be reviewed by a physician who is not on site; schools need real, labelled "
      "recordings to teach auscultation. Demand is shown by the disease burden, by the 27 people who rated "
      "the earlier version 3.95 of 5 (\"Agree\") on a technology-acceptance survey, and by exploratory talks "
      "with Palawan rural health units, clinics and schools. Those talks are not commitments: no purchase order, "
      "memorandum or letter of intent has been signed.")
    H2("B. Marketing Goals and Objectives")
    bullets([
        f"Sign **{y1_fac} health facilities and {y1_sch} school licences** in the first commercial year "
        f"(about one facility a month).",
        f"Train **{REACH['Health workers trained, cumulative'][0]} health workers** and support "
        f"**{REACH['Guided examinations performed'][0]} guided examinations** in the first commercial year "
        f"(four workers per facility; {REACH['Guided examinations performed'][0]} = "
        f"{REACH['Facility-months of service'][0]} facility-months × 60; the "
        f"{REACH['Facility-months of service'][0]} facility-months in use include the installation month, and "
        f"{Y1['billed']} are billed).",
        "Before launch, interview facility budget-holders and two nursing deans on willingness to pay, and obtain "
        "at least one signed letter of intent (assumption: target set by this plan).",
    ])
    H2("C. Marketing Strategies and Action Programs (7Ps)")
    table(["Marketing Element", "Guide Question", "Proposed Strategy or Activity"], [
        ["Product", "What products or services will you offer, and what benefits will customers receive?",
         "The device, the platform subscription and the school licence: guided, offline recording at fixed chest "
         "sites, AI suggestions and practitioner review; same-site comparison over visits on the Clinical tier "
         f"({peso(PRICE)} + {peso(TIER_PRICES[1])} a month, after the funded build)."],
        ["Price", "How will you set affordable and profitable prices?",
         f"Device {peso(PRICE)} (cost {peso(UNIT_COST)}); Essential {peso(TIER_PRICES[0])} a month; school "
         f"licence {peso(LIC_PRICE)} a year; prepaid bundles; a limited trial of 14 days or 25 examinations. "
         "No discount is taken from the money that pays cloud and replacement."],
        ["Place", "Where and how will you sell your products or services?",
         "Direct sale to schools and clinics; LGU and DOH procurement for public facilities; donor-funded "
         "deployments; medical distributors beyond MIMAROPA later. Platform online at resondi.base44.app."],
        ["Promotion", "How will you advertise and attract customers?",
         "Demonstrations at RHUs and nursing schools, product website and demo materials, exhibits and science "
         "fairs, health-professional channels, outreach through the team's clinical and school contacts."],
        ["People", "How will your team provide good customer service?",
         "On-site training for every facility; one-business-day support desk; a named founder for every function; "
         "a practitioner reviewer network."],
        ["Packaging", "How will you package or present your products?",
         "The device in a protective box with printed quick-reference guides for the seven lung and five heart "
         "sites; packaging design is not recorded."],
        ["Positioning", "How will you make your business stand out from competitors?",
         "\"The record, not the stethoscope\": no option reviewed at an RHU's price guides the site, keeps the "
         "sound and compares it with the last visit. Resondi captures offline and routes the recording to a "
         "practitioner once uploaded; comparison comes with the Clinical tier."],
    ], [1.1, 2.1, 3.3], size=9, title="Marketing Strategies and Action Programs (7Ps)",
          note="Note. The trial terms are from the concept note's text on onboarding offers and the bundle terms from "
               "its pricing section; both are a proposal, not tested with buyers.")
    H2("D. Marketing Budget")
    mk = LINES["DEPLOYMENT AND MARKETING"]
    table(["Marketing Activity / Material", "Quantity", "Estimated Total Cost"],
          [[n, "lot", peso(a)] for n, a in mk] + [["Total Marketing Budget", "", peso(MARKETING)]],
          [3.9, 1.0, 1.6], title="Marketing Budget", align_right=(2,), total_last=True,
          note=f"Note. The deployment and marketing line of the seed (concept note, Table 16); quantities are not "
               f"recorded. The same {peso(MARKETING)} appears as an operating expense in the Financial Plan, "
               f"spread over the {N_CUST} first-year customers (about {peso(round(MARKETING / N_CUST))} each).")

    # ══ IX. FINANCIAL PLAN (guideline 8) ════════════════════════════════════════════════════════
    H1("IX. FINANCIAL PLAN")
    H2("A. Sources and Uses of Funds")
    table(["Source of Capital", "Amount"], [
        ["Seed investment requested (40% of net earnings until returned, plus an agreed equity stake); not yet "
         "secured", peso(SEED)],
        ["Owners' contribution (founders' unpaid time; school laboratory equipment)", "₱0 in cash"],
        ["Total Sources of Funds", peso(SEED)],
    ], [4.5, 2.0], title="Sources of Funds", align_right=(1,), total_last=True)
    other = SEED - cat_amt("Hardware refinement") - PRODUCTION - CONTINGENCY
    table(["Start-up Requirement", "Estimated Cost"], [
        ["Equipment (hardware refinement: iteration units, microphones, PCB and casing revisions)",
         peso(cat_amt("Hardware refinement"))],
        ["Initial materials or inventory (parts and assembly of the first ten saleable units)", peso(PRODUCTION)],
        ["Other start-up expenses (clinical validation, AI development, cloud, the mobile application for the "
         "device-to-platform link and platform features, IP and registration, documentation, deployment and "
         "marketing)", peso(other)],
        ["Initial cash reserve (contingency, released only against a documented overrun)", peso(CONTINGENCY)],
        ["Total Uses of Funds", peso(SEED)],
    ], [4.5, 2.0], title="Uses of Funds", align_right=(1,), total_last=True,
          note="Note. Total Sources of Funds equal Total Uses of Funds and the start-up capital stated in the "
               "Introduction.")
    rows3, bold3 = [], []
    for cat, amt in sorted(ALLOC, key=lambda kv: -kv[1]):
        bold3.append(len(rows3))
        rows3.append([cat, peso(amt), f"{amt / SEED * 100:.1f}%"])
        for n, a in LINES[cat.upper()]:
            rows3.append([n, peso(a), ""])
    rows3.append(["Total", peso(SEED), "100.0%"])
    table(["Category and line item", "Cost", "Share"], rows3, [4.4, 1.2, 0.9], size=8.5,
          title="Detailed Uses of Funds", align_right=(1, 2), bold_rows=bold3, sub_rows=bold3, total_last=True,
          indent_rows=[i for i in range(len(rows3) - 1) if i not in bold3],
          note=f"Note. Line items from the concept note (Table 16). The {peso(cat_amt('Mobile application'))} mobile "
               "application line also builds the automatic device-to-platform link (offline capture and "
               "synchronisation), the one tier not yet built; it should not be reallocated away from that. Two AI "
               f"development items, performance evaluation on a patient-wise split ({peso(EVAL_PW)}) and "
               f"feature-fusion training and ablation against the baseline ({peso(EVAL_FUSION)}), were done without "
               "funding in November 2026 on public datasets; whether their "
               f"{peso(EVAL_PW + EVAL_FUSION)} is kept for repeating them on Filipino recordings is for the team to "
               "decide.")
    figure(os.path.join(FIG_DIR, "bp-seed-allocation.png"), 5.5, f"Allocation of the {peso(SEED)} Seed",
           "Note. Darker bars: clinical validation and AI development, the two commitments that drive the request.")

    H2("B. Projected Income Statement")
    P(f"The statement below covers the first twelve months of commercial operation, which begin in month "
      f"{M.OFFSET + 1} after funding. The calendar months depend on the funding date, which is not recorded, so "
      "the columns are numbered rather than named January to December. Assumptions, all from the team's revenue "
      "model unless marked:")
    bullets([
        f"Selling prices: device {peso(PRICE)}; Essential subscription {peso(SUB_PRICE)} per facility per month; "
        f"school licence {peso(LIC_PRICE)} per year. Every facility is modelled on Essential.",
        f"Sales quantities: one new facility a month in months 1–10 ({y1_fac} in all); school licences signed in "
        f"months 2, 4 and 6; subscriptions billed from the month after installation.",
        f"Costs of goods and services: {peso(UNIT_COST)} per device; {peso(CLOUD)} cloud and {peso(RESERVE)} "
        f"replacement reserve per billed facility-month; {peso(LIC_PLATFORM)} platform cost per licence-year.",
        f"Operating expenses: deployment and marketing of {peso(MARKETING)}, spread over the {N_CUST} first-year "
        "customers in the month each signs (assumption of this plan); no salaries. The seed's "
        f"{peso(CLOUD_OPS)} cloud operation line pays the cloud allowance already in the cost of services (concept "
        "note), so it is not counted again.",
        "Facility sales from M1 assume the FDA notification is granted by funding month "
        f"{M.OFFSET + 1}; any delay shifts facility revenue month for month (assumption of this plan).",
        "Cash basis, as in the revenue model: school licences are counted when paid (the accrual effect is in the "
        "note to the statement). No churn is assumed (the most optimistic assumption in the model). Income tax and "
        "percentage tax are not included (see the same note).",
    ], size=10)

    # landscape section for the twelve-month table
    land = doc.add_section(WD_SECTION.NEW_PAGE)
    _continue_numbering(land)
    land.orientation = WD_ORIENT.LANDSCAPE
    land.page_width, land.page_height = Inches(11), Inches(8.5)
    set_margins(land, 0.8, 0.7, 0.6, 0.6)
    keys = [("**Drivers**", None), ("New facilities", "new"), ("Facilities billed", "billed"),
            ("New school licences", "sch"),
            ("**Sales / Revenue**", None),
            (f"Device sales ({peso(PRICE)} each)", "rev_dev"),
            (f"Subscriptions ({peso(SUB_PRICE)} per facility)", "rev_sub"),
            (f"School licences ({peso(LIC_PRICE)})", "rev_lic"),
            ("Total Sales / Revenue", "rev"),
            ("**Less: Cost of Goods Sold / Cost of Services**", None),
            (f"Devices ({peso(UNIT_COST)} each)", "c_dev"),
            (f"Cloud allowance ({peso(CLOUD)} per facility)", "c_cloud"),
            (f"Replacement reserve ({peso(RESERVE)} per facility)", "c_res"),
            (f"School platform cost ({peso(LIC_PLATFORM)} per licence)", "c_lic"),
            ("Total Cost of Goods Sold / Services", "cogs"),
            ("Gross Profit", "gp"),
            ("**Less: Operating Expenses**", None),
            ("Deployment and marketing", "o_mkt"),
            ("Salaries", "o_sal"),
            ("Total Operating Expenses", "opex"),
            ("Net Profit / Loss", "net")]
    head = ["Financial Component"] + [f"M{m}" for m in range(1, 13)] + ["Annual Total"]
    rows, bolds, subs = [], [], []
    for label, k in keys:
        if k is None:
            subs.append(len(rows)); bolds.append(len(rows))
            rows.append([label.replace("**", "")] + [""] * 13)
            continue
        vals = [d[k] for d in ML]
        if k in ("new", "billed", "sch"):
            cells = [str(v) if v else "–" for v in vals] + [str(sum(vals)) if k != "billed" else
                                                              f"{sum(vals)} fac.-months"]
        else:
            cells = [num(v) for v in vals] + [num(sum(vals))]
        if label.startswith(("Total", "Gross", "Net")):
            bolds.append(len(rows))
        rows.append([label] + cells)
    table(head, rows, [2.45] + [0.5] * 12 + [0.9], size=7.5, title="Projected Income Statement, First Twelve "
          "Months of Commercial Operation (in pesos)", align_right=tuple(range(1, 14)), bold_rows=bolds,
          sub_rows=subs, note=f"Note. M1 = first month of commercial operation (month {M.OFFSET + 1} from funding). "
          f"Gross profit in each month equals the cash contribution of the team's revenue model. Development spending "
          f"from the seed (funding months 1–18) is shown under Uses of Funds and in the balance sheet, not here, "
          f"although its last four months overlap M1–M4. Under accrual, {peso(UNEARNED_LIC)} of licence revenue "
          f"would still be unearned at M12, less {peso(DEFERRED_LIC_COST)} of deferred platform cost, so Year 1 "
          f"profit would be {peso(ACCRUAL_DIFF)} lower. Income tax is not modelled: the {peso(DEV_SPEND)} "
          "pre-operating loss is expected to exceed Year 1 net profit; the tax position is to be confirmed with an "
          "accountant. The 3% percentage tax on gross sales of a non-VAT taxpayer (about "
          f"{peso(PCT_TAX)} on Year 1 revenue) is not included either.")

    port = doc.add_section(WD_SECTION.NEW_PAGE)
    _continue_numbering(port)
    port.orientation = WD_ORIENT.PORTRAIT
    port.page_width, port.page_height = Inches(8.5), Inches(11)
    set_margins(port)
    P("Beyond the first year the model continues for two more years. Operating expenses after Year 1 are not "
      "costed, because the first salaried roles (a field service technician at about 25 facilities and a support "
      "officer at about 50) have no recorded salary yet, so only gross profit is projected.", after=4)
    table(["Financial Component", "Commercial Year 1", "Commercial Year 2", "Commercial Year 3"], [
        ["New facilities / facilities at year end", f"{YR[0]['new']} / {y1_fac}", f"{YR[1]['new']} / {fac24}",
         f"{YR[2]['new']} / {fac36}"],
        ["Sales / Revenue", peso(YR[0]["rev"]), peso(YR[1]["rev"]), peso(YR[2]["rev"])],
        ["Less: Cost of goods sold / services", peso(YR[0]["cogs"]), peso(YR[1]["cogs"]), peso(YR[2]["cogs"])],
        ["Gross Profit", peso(YR[0]["gp"]), peso(YR[1]["gp"]), peso(YR[2]["gp"])],
        ["Less: Operating expenses", peso(Y1["opex"]), "not costed", "not costed"],
        ["Net Profit / Loss", peso(Y1["net"]), "not costed", "not costed"],
    ], [2.05, 1.5, 1.5, 1.45], title="Three-Year Summary", align_right=(1, 2, 3), bold_rows=(3, 5),
          note=f"Note. Cumulative gross profit: {peso(M.CUM24)} by month 24 and {peso(M.CUM36)} by month 36. "
               "Year 3 reaches the obtainable market of 50 facilities and 15 schools.")
    figure(os.path.join(FIG_DIR, "bp-cumulative-contribution.png"), 6.2,
           "Cumulative Gross Profit (Cash Contribution) Against the Seed",
           f"Note. From the team's revenue model. Cumulative gross profit passes the seed in commercial month "
           f"{M.X500}; net of operating costs it is later (Table {TCOUNT[0] + 1}). A twelve-month payback is not "
           "claimed.")
    inv = []
    for oh in sorted((0.0, 0.15, 0.25, 0.35, OH_SHARE)):
        m = M.investor_month(oh)
        lab = f"{oh:.1%} (this plan's Year 1)" if oh == OH_SHARE else f"{oh:.0%}"
        inv.append([lab, f"Month {m}" if m else "Beyond month 36", f"Month {m + M.OFFSET}" if m else "—"])
    assert M.investor_month(OH_SHARE) == INV_MONTH
    table(["Operating overhead (share of gross profit)", "Investor repaid in commercial month",
           "Measured from funding"], inv, [2.8, 2.0, 1.7], title="Investor Repayment at 40% of Net Earnings",
          note=f"Note. Overhead beyond Year 1 is not yet costed, so repayment is shown across a band of "
               f"assumptions. At this plan's Year 1 overhead ({peso(Y1['opex'])}, {OH_SHARE:.1%} of gross profit) "
               f"carried forward, cumulative net profit passes the {peso(SEED)} seed in commercial month {NET_X500} "
               f"(month {NET_X500 + M.OFFSET} from funding), and the investor's 40% returns it in commercial month "
               f"{INV_MONTH} (month {INV_MONTH + M.OFFSET} from funding). The 40% share returns the seed within three "
               "commercial years only if overhead stays at or below about 15% of gross profit.")

    H2("C. Pro Forma Balance Sheet")
    P(f"Position at the end of the first commercial year (month {M.OFFSET + 12} from funding), when the "
      "eighteen-month development programme is complete. Assumptions of this plan: all seed lines except the "
      "contingency are spent; development spending is expensed as a pre-operating loss carried in retained "
      "earnings; units are built to order, so no stock is held, and spare units are part of the unbudgeted pilot "
      "devices and are not shown; no replacement claims are made in Year 1, so the reserve is still held in "
      f"cash; and the investor's 40% share of Year 1 net profit ({peso(REPAID)}) is paid within the year.",
      size=10.5)
    table(["Financial Component", "Projected Amount"], [
        ["ASSETS", ""],
        [f"Cash (includes the unspent {peso(CONTINGENCY)} contingency and the {peso(RESERVE_HELD)} replacement "
         "reserve)", peso(CASH)],
        ["Inventory / Supplies (built to order)", peso(0)],
        ["Equipment (net of depreciation): school laboratory equipment is not owned; iteration units are expensed",
         peso(0)],
        ["Other assets", peso(0)],
        ["Total Assets", peso(CASH)],
        ["LIABILITIES", ""],
        ["Business loans: investor funding still to be returned from 40% of net earnings", peso(INVESTOR_LIAB)],
        ["Other liabilities: device replacement reserve (provision)", peso(RESERVE_HELD)],
        ["Total Liabilities", peso(TOT_LIAB)],
        ["OWNER'S EQUITY", ""],
        ["Owners' capital (cash)", peso(0)],
        [f"Retained earnings (deficit): pre-operating loss {peso(-DEV_SPEND)} plus Year 1 net profit "
         f"{peso(Y1['net'])}", peso(RETAINED)],
        ["Total Owner's Equity", peso(RETAINED)],
        ["Total Liabilities and Owner's Equity", peso(TOT_LIAB + RETAINED)],
    ], [4.8, 1.7], size=9.5, title="Pro Forma Balance Sheet, End of Commercial Year 1", align_right=(1,),
          bold_rows=(0, 5, 6, 9, 10, 13, 14), sub_rows=(0, 6, 10),
          note=f"Note. Total Assets of {peso(CASH)} = Total Liabilities of {peso(TOT_LIAB)} + Owner's Equity of "
               f"{peso(RETAINED)}. Equity is negative because {peso(DEV_SPEND)} of development (clinical "
               "validation, AI development, platform, IP and registration, documentation) is spent during the "
               "eighteen-month programme, almost all of it before the first sale (its last four months overlap "
               "M1–M4); it turns positive as later years' profits accumulate. The trademark and utility-model "
               f"filing fees ({peso(IP_FEES)}) are expensed with it, a conservative choice; they could instead be "
               "capitalised as intangible assets. Treating the seed as repayable funding is an assumption of this "
               "plan; the final terms are not recorded. Two alternative treatments, all else equal: if the seed is "
               "share capital and the investor's 40% is paid as a distribution, liabilities are the "
               f"{peso(RESERVE_HELD)} reserve and equity is {peso(ALT_EQ_EQUITY)} ({peso(SEED)} capital, less the "
               f"{peso(DEV_SPEND)} loss, plus {peso(Y1['net'])} profit, less the {peso(REPAID)} distribution); if "
               f"the seed is an unconditional grant, no 40% is paid, so cash is {peso(ALT_GRANT_CASH)}, liabilities "
               f"{peso(RESERVE_HELD)} and equity {peso(ALT_GRANT_EQUITY)}.")

    # ══ APPENDICES (guideline 1) ════════════════════════════════════════════════════════════════
    H1("APPENDICES")
    H2("Appendix A. Business Timeline")
    phases = cn_table("Phase", "Period")
    tl = [["Research study: IRB approval (16 July), SRC approval (17 July)", "July 2026 (done)",
           "Ahnycca Krish N. Malimban"],
          ["Data collection and field testing of the prototype", "20 July – 28 August 2026 (done)",
           "Team Wheezards"],
          ["Regional round of the Philippine Startup Challenge XI: won", "26 October 2026 (done)", "Team Wheezards"],
          ["Platform: fusion lung model and heart analysis published; phone Wi-Fi transfer page", "13–14 November "
           "2026 (done)", "Hared Ray A. Cabrera"],
          ["Platform redesign published; patient and practitioner screens rebuilt", "27 November – 2 December "
           "2026 (done)", "Hared Ray A. Cabrera"]]
    owners = {"CEO": "Ahnycca Krish N. Malimban", "COO": "Jarred Paul G. Llacuna", "CTO": "Hared Ray A. Cabrera"}
    for r in phases[1:]:
        lead = r[2].split("/")[0].strip()
        out = r[4].replace("Validated baseline performance report", "Baseline performance report on a patient-wise split")
        tl.append([f"Phase {r[0]}: {out}", f"{r[1]} after funding", f"{owners.get(lead, lead)} ({lead})"])
    table(["Business Activity / Milestone", "Target Date", "Person Responsible"], tl, [3.4, 1.65, 1.45], size=9,
          title="Business Timeline", note="Note. Planned phases from the concept note (Table 13); the funding date, and so the calendar "
               "dates of the phases, is not recorded. Part of Phase 2 was done without funding in November 2026 (patient-wise "
               "retraining, 40.0% balanced accuracy in cross-validation). Who did each completed task is credited to the team where "
               "no single owner is recorded.")
    H2("Appendix B. Market Research and Competitor Information")
    P("**Acceptance survey.** Twenty-seven respondents in Puerto Princesa City (13 patients, 13 general "
      "respondents, 1 practitioner) rated the earlier version of Resondi on a UTAUT-based questionnaire (Venkatesh "
      "et al., 2003). The current version has not been surveyed.", size=10.5)
    table(["Construct", "Weighted mean (of 5)"], [
        ["Performance expectancy", "4.09"], ["Effort expectancy", "4.09"], ["Facilitating conditions", "3.84"],
        ["Social influence", "3.63"], ["Overall acceptance", "3.95 (Agree)"]],
        [3.5, 2.0], title="Results of the Acceptance Survey", total_last=True, align_right=(1,),
          note="Note. Convenience sample; the overall figure is the item-weighted mean of 12 items, so it differs "
               "from the mean of the four construct means; 21 of 27 said peers encourage use, 20 of 27 that their institution would "
               "provide resources; training and technical support drew the least certain answers (8 yes, 12 unsure, "
               "7 no).")
    P("**Market size.** Total addressable market: about 30,000 public facilities that perform auscultation "
      "(26,504 barangay health stations, 2,682 rural health units and 836 municipal and city health centres in "
      "the DOH registry; counts to be re-checked). Serviceable market: the 3,518 rural health units and health centres, plus nursing and "
      "medical schools. Obtainable market in three years: 50 facilities and 15 schools.", size=10.5)
    dev_rows = []
    for name in ("Resondi", "Eko CORE 500", "Eko CORE 300", "3M Littmann CORE", "Thinklabs One", "StethoMe",
                 "Auscultate", "E-Steth", "Conventional"):
        r = row(T_DEVICES, name)
        ai, same, avail = r[2], r[4], r[6]
        if name == "Resondi":
            ai = ("Yes — four lung-sound patterns; 40.0% balanced accuracy in cross-validation (chance 25%); "
                  "not tested on device recordings")
            same = f"{same} (Clinical tier, {peso(TIER_PRICES[1])} a month, after the funded build)"
            avail = "Not yet: research prototype; sale after FDA notification"
        dev_rows.append([r[0], r[1], ai, same, avail])
    table(["Device", "List price", "AI on lung sounds", "Same-site comparison across visits",
           "Available to a Philippine buyer"], dev_rows, [1.3, 1.0, 1.55, 1.15, 1.5], size=8,
          title="Price and Feature Comparison of Existing Devices",
          note="Note. From the concept note (Table 10), prices as published in October 2026. Resondi's row is "
               "updated: its AI cell to the lung model in the app since 13 November 2026, and its last two cells to "
               "this plan's tiers and regulatory status.")
    H2("Appendix C. Supplier Prices and Product Information")
    spec = {
        "Acoustic stethoscope set": ("Standard chest piece, tubing and earpieces", "Collects heart and lung sounds"),
        "10,000 mAh Li-ion battery": ("Rechargeable, 3.7 V nominal", "Portable power"),
        "3D-printed PLA enclosure": ("Custom PLA print, 173 × 80 × 70 mm", "Holds and protects the parts"),
        "ESP32 30-pin board": ("Dual-core 32-bit, 240 MHz, Wi-Fi", "Records, stores, runs the display and web page"),
        "20 × 4 LCD with I²C adapter": ("Character display, I²C", "Shows site prompts and device state"),
        "32 GB microSD card": ("FAT32", "Stores the WAV recordings"),
        "INMP441 MEMS microphone": ("Digital, I²S, 24-bit output", "Captures the chest sound"),
        "LM2577 boost converter": ("Adjustable DC-DC step-up", "Raises battery voltage"),
        "Push buttons": ("Momentary, normally open", "Heart and Lungs recording buttons"),
        "7 × 9 cm FR4 circuit board": ("Double-sided fibreglass board", "Mounts and connects the parts"),
        "MicroSD card module": ("SPI card reader", "Connects the card to the ESP32"),
        "22 AWG stranded wires (lot)": ("Copper hookup wire", "Connections"),
        "Power rocker switch": ("Panel-mount ON/OFF", "Main power switch"),
        "M3 bolts and brass inserts (lot)": ("Machine screws, heat-set inserts", "Fixes parts to the case"),
        "5 mm LEDs": ("Through-hole indicator LEDs", "Power and recording status"),
        "220 Ω resistors": ("¼ W", "Limit LED current"),
    }
    brows = []
    for n, q, p_, _c in BOM.ITEMS:
        s, f = spec[n]
        brows.append([f"{n} (× {q})" if q > 1 else n, s, f, f"{q * p_:,.2f}"])
    brows.append(["Total", "", "", f"{BOM.TOTAL:,.2f}"])
    table(["Component", "Specification", "Function", "Price (₱)"], brows, [1.75, 1.85, 2.0, 0.9], size=8.5,
          title="Hardware Components of the Resondi Device and Their Prices", align_right=(3,), total_last=True,
          note="Note. Bill of materials of enclosure version 2.0 with the PLA casing (the team's bill of "
               "materials). Prices "
               "are preliminary Philippine-market estimates; battery protection and a charging circuit are not "
               "included (they are in the production allowance). The field-test unit of the research study used an "
               "electret microphone on a MAX4466 board instead of the INMP441.")
    P(f"Table {TCOUNT[0]} lists the hardware components of the Resondi device with their specifications and "
      "functions. The device uses non-medical-grade acoustic components, a limitation that affects recording "
      "quality and classification performance.", size=10.5)
    brow = [[r[0], r[1].replace("Institutional licence", "School licence"), r[2], r[3]] for r in T_BUNDLES[1:]]
    table(["Bundle", "Contents", "If bought separately", "Bundle price"], brow, [0.9, 2.9, 1.35, 1.35], size=9,
          title="Bundle Price List (12 Months Prepaid)", align_right=(2, 3),
          note="Note. From the concept note (Table 8); a proposal, not yet tested with buyers.")
    H2("Appendix D. Information Not Yet Recorded")
    P("The following items are needed for a complete plan and are not in the team's records; this plan writes "
      "\"not recorded\" wherever they would appear:", size=10.5)
    bullets([
        "Suppliers' names, locations and payment terms; the Base44 plan and its cost.",
        "Street address of the business; a location map.",
        "Official vision and mission statements (drafts are given in Section II).",
        "Share split among the founders; terms of the seed investment (repayable funding or equity).",
        "Funding date, and so the calendar months of the plan.",
        "Support-desk hours; payment channels; packaging design; device cleaning procedure.",
        "Salaries of the first hires, needed to cost operating expenses after Year 1.",
        "Founders' individual achievements; the Advisory Board's names, for publication.",
        "A signed letter of intent or purchase order from any customer.",
    ], size=10.5)
    P("References: Department of Health (2020), Philippine health facility development plan 2020–2040; "
      "Philippine Statistics Authority (2026), Registered deaths in the Philippines, 2024; Venkatesh, V., Morris, "
      "M. G., Davis, G. B., & Davis, F. D. (2003), User acceptance of information technology, MIS Quarterly, "
      "27(3), 425–478.", 9, color=GREY, align=WD_ALIGN_PARAGRAPH.LEFT, before=8)

    cp = doc.core_properties
    cp.title, cp.author, cp.last_modified_by = "Resondi Business Plan", "Team Wheezards", "Team Wheezards"
    cp.comments, cp.subject, cp.keywords, cp.category = "", "", "", ""
    os.makedirs(OUT_DIR, exist_ok=True)
    doc.save(DOCX)
    return DOCX


# ════════════════════════════════════════════════════════════════════════════════════════════════
def to_pdf():
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", WPS, DOCX, PDF],
                       capture_output=True, text=True, timeout=600)
    print(r.stdout.strip(), r.stderr.strip()[:300])
    return os.path.exists(PDF)


def find_pages():
    import fitz
    d = fitz.open(PDF)
    toc_i = next(i for i in range(d.page_count) if "TABLE OF CONTENTS" in d[i].get_text())
    want = ["I. INTRODUCTION", "II. EXECUTIVE SUMMARY", "III. ENVIRONMENTAL ANALYSIS", "IV. BUSINESS DESCRIPTION",
            "V. ORGANIZATIONAL PLAN", "VI. PRODUCTION PLAN", "VII. OPERATION PLAN", "VIII. MARKETING PLAN",
            "IX. FINANCIAL PLAN", "APPENDICES"]
    pages, start = {}, None
    for h in want:
        for i in range(toc_i + 1, d.page_count):
            lines = [ln.strip() for ln in d[i].get_text().splitlines()]
            if h in lines:
                if start is None:
                    start = i
                pages[h] = i - start + 1
                break
    return pages, d.page_count


if __name__ == "__main__":
    make_figures()
    build()
    print("wrote", DOCX)
    if "--pdf" in sys.argv:
        if to_pdf():
            pages, n = find_pages()
            print("toc pages", pages)
            build(pages)
            to_pdf()
            print("wrote", PDF, "pages:", n)
    print(f"Y1 revenue {Y1['rev']:,}  COGS {Y1['cogs']:,}  GP {Y1['gp']:,}  opex {Y1['opex']:,}  net {Y1['net']:,}")
    print(f"balance: cash {CASH:,} = liabilities {TOT_LIAB:,} + equity {RETAINED:,}")
