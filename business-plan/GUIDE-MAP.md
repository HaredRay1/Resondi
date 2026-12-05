# Business plan: guideline pages and where the plan implements them

The user supplied 14 photographs (`.jfif`, in `Downloads\`) as "guidelines on how every page will look like".
Thirteen are pages of a printed school business-plan template (a cover, a brand page, a table of contents, sections
I to IX and the appendices, each with instructions and suggested tables); one (11) is a screenshot of a table format.
The plan follows the template's order, headings, sub-headings (A, B, C ...) and suggested tables, in plain black
Arial with ruled tables as printed. Figures use the Resondi rose theme, since the template shows none.

Plan: `Resondi-Business-Plan-2026-12-05.docx` / `.pdf` (27 pages: 3 unnumbered front pages, then pages 1-24).
Builder: `build/business_plan/build_business_plan.py --pdf`.
"p." below is the printed page number; front pages are given as PDF pages.

Order of the files as supplied (01-14): b41b9362, b9a144ed, b1cbbfb8, ac69453b, 56927472, 1395a403, 69ea88cb,
9a2db256, 7b053f21, 3d9bfe9b, e7a63a9d, ce98d29b, bfd0ad4c, bb5a09cd.

| Img | Page in the template | What it requires | Implemented in the plan |
|---|---|---|---|
| 10 (3d9bfe9b) | **Cover** | LOGO and Brand Name at the top; "BUSINESS PLAN" in large type; "Address of Your Proposed Business" with business name, street, town and web/e-mail; "Prepared by: (Your Names as the Owners)" | PDF p. 1. R logo mark (the app's logo), RESONDI, BUSINESS PLAN, address block (team, school, city; street address not recorded; the web address is the app's; no e-mail by the privacy rule), the three founders, date |
| 06 (1395a403) | **Brand page** (photographed upside down) | LOGO, Brand Name and Tagline, centred | PDF p. 2. Wordmark logo, "Resondi", tagline "Every breath, every heartbeat carries information." (the closing line of the team's pitch script; the team has no recorded official tagline) |
| 14 (bb5a09cd) | **Table of Content** | Sections I-IX and Appendices with dotted leaders and page numbers | PDF p. 3. Page numbers filled from the exported PDF (two-pass build) |
| 03 (b1cbbfb8) | **I. Introduction** | A. Business Introduction, one paragraph of 5-7 sentences: name and location, owners, nature of business, products/services, target customers and purpose, start-up capital and source | p. 1. One paragraph covering all six items (₱500,000 seed, requested, not yet secured), plus a one-line note that Resondi is an unregistered research prototype and not a diagnostic device |
| 12 (ce98d29b) | **II. Executive Summary** | A. Business Overview (3-5 sentences); B. VMGO (vision, mission, goal, two measurable objectives); C. Competitive Advantage (2-3 sentences); D. Profitability and Business Support (3-5 sentences) | p. 2. VMGO drafted from the concept note and labelled as a draft (no official statements are recorded) |
| 05 (56927472) | **III. Environmental Analysis** | A. Industry trends (3-5 sentences) + PESTEL table (Factor / Example / Possible Impact); B. SWOT, at least two per category; C. Competitive matrix against at least two competitors (name, customers, product and price, quality, strength, weakness, selling method); D. at least three business strategies, table or paragraph | pp. 3-5. Table 1 (PESTEL), SWOT in two tables as in the template (Tables 2-3), Table 4 (competitive matrix: Eko, 3M Littmann CORE and the acoustic stethoscope; it may break across a page with its head repeated), Table 5 (four strategies) |
| 13 (bfd0ad4c) | **IV. Business Description** | A. Product or service description (3-5 sentences; may include pictures); B. Business location (2-3 sentences; may include a map); C. At least three core values with how each is practised | pp. 6-7. Figure 1 (labelled device render, captioned as a concept render; its note says all field results came from the earlier field build), Table 6 (products, tiers and prices); location without a map (no map recorded); four core values |
| 04 (ac69453b) | **V. Organizational Plan** | A. Business ownership (2-3 sentences: form, who owns, how shared); B. organizational chart and a table Name / Position / Relevant Skills / Main Responsibilities; include all members | pp. 8-9. Planned corporation (SEC, adult trustee for minor founders), three sentences; Figure 2 (org chart, black and white with rose accents, no fills); Table 7. The Advisory Board is a row without names, with the same roles as Figure 2 (privacy rule: only the founders are named) |
| 09 (7b053f21) | **VI. Production Plan** | A. Step-by-step process (numbered list or flowchart); B. Production schedule (table or paragraph); C. Table 1 Equipment / Quantity / Estimated Total Cost, and Table 2 Supplier / Materials / Location / Payment Terms; D. Table 3 Estimated Production Cost (raw materials, direct labour, packaging, other, total), recurring costs only | pp. 10-11. Seven numbered steps plus a one-line flow; Table 8 (units per year from model.py); Table 9 (hardware refinement lines of the seed + school equipment, not budgeted); Table 10 (suppliers: names, locations and terms not recorded); Table 11 (₱2,775 parts + ₱625 allowance + ₱400 direct labour + ₱200 packaging and delivery = ₱4,000; the labour/packaging split is the seed's production line, ₱4,000 and ₱2,000 for ten units) |
| 07 (69ea88cb) | **VII. Operation Plan** | A. Daily operations (3-5 sentences: days and hours, daily activities, orders and payments; paragraph, numbered list or flowchart); B. Inventory, quality and safety (3-5 sentences); C. Customer service and risk management, at least two risks with prevention, table "Possible Business Risk / Prevention or Solution", and how complaints are handled | pp. 12-13. Numbered day; Table 12 (six risks from the concept note's risk register, CMDR/CMDN/CDRRHR spelled out, plus a seventh added by this plan: false reassurance from an unreviewed result) |
| 02 (b9a144ed) | **VIII. Marketing Plan** | A. Target market and customer needs (3-5 sentences); B. at least two specific, measurable marketing goals; C. 7Ps table (Marketing Element / Guide Question / Proposed Strategy or Activity); D. Marketing budget table (Activity / Quantity / Estimated Total Cost / Total), consistent with the Financial Plan | pp. 14-15. Three goals (the third is labelled as this plan's assumption); Table 13 (7Ps); Table 14 = the ₱15,000 deployment and marketing line, the same figure used as an operating expense in IX |
| 08 (9a2db256) | **IX. Financial Plan** | A. Table 1 Sources of Funds and Table 2 Uses of Funds (Equipment / Initial Materials or Inventory / Other Start-up Expenses / Initial Cash Reserve / Total), totals equal and matching the Introduction; B. Projected income statement, monthly columns plus annual total, Sales, COGS, Gross Profit, Operating Expenses, Net Profit, with stated assumptions; C. Pro forma balance sheet (Cash, Inventory, Equipment, Other Assets, Business Loans, Other Liabilities, Owner's Equity) that balances | pp. 16-21. Tables 15-16 in the template's rows, Table 17 (all line items), Figure 3; Table 18 is the 12-month statement on a landscape page (columns M1-M12 because the funding date, and so January-December, is not recorded); Table 19 (three-year summary), Figure 4, Table 20 (investor repayment band, including this plan's Year 1 overhead of 8.5%); Table 21 balance sheet, which balances, with the two alternative treatments of the seed in its note |
| 01 (b41b9362) | **Appendices** | A. Business timeline, table Business Activity / Target Date / Person Responsible, at least five activities; B. market research and competitor information (survey results, price comparisons); C. supplier prices and product information (price lists, quotations, pictures); optional documents; only relevant items, consistent with the plan | pp. 22-24. Appendix A (Table 22: 5 completed milestones with dates + 6 planned phases); B (acceptance survey Table 23, market size, Table 24 device comparison); C (Table 25 hardware components, with the sentence under it, Table 26 bundles); D lists what is not recorded |
| 11 (e7a63a9d) | **Screenshot of a table format** ("Table 3.6 - Hardware components", columns Component / Specification / Function / Price, with a caption and a sentence under it) | A hardware-components table in that column layout | Appendix C, Table 25 (pp. 23-24), same four columns, from `build/fig/bom_v2.py`, followed by the sentence "Table 25 lists the hardware components ... recording quality and classification performance." The screenshot names the old product name and carries a personal remark; neither is reproduced |

## What could not be followed, and why

- **January-December columns** (img 08): the funding date is not recorded, so the twelve months are numbered M1-M12
  (commercial operation starts in month 15 after funding).
- **Location map** (img 13) and **street address** (img 10): not recorded.
- **Supplier names, locations, payment terms** (img 09): not recorded; the table says so.
- **E-mail on the cover** (img 10): left out by the project's privacy rule; the app's web address is used.
- **All members in the org table** (img 04): the Advisory Board is listed without names (privacy rule).
- **Monthly operating expenses beyond Year 1** (img 08): salaries of the first hires are not recorded, so Years 2-3
  show gross profit only.

## Questions for the team

1. Is "Every breath, every heartbeat carries information." the tagline you want (it is the pitch script's closing line)?
2. Vision and mission: adopt the drafts in Section II or supply your own.
3. Business street address; supplier names, locations and payment terms; Base44 plan cost.
4. Share split among the founders; terms of the seed (repayable funding, as the plan assumes, or equity).
5. Support-desk hours, payment channels, packaging design, device cleaning procedure.
6. Founders' individual achievements for the management table.
7. Same-site comparison: Essential or Clinical tier? (User decision of 2 Nov says Essential; the 6 Nov concept note,
   followed here, says Clinical: every mention reads "Clinical tier, ₱2,900 a month, after the funded build".)
   **DECIDED 5 Dec 2026: Essential.** The plan now lists it in the Essential tier ("already in the app"); prices and
   the money figures are unchanged.
8. The ₱38,000 mobile-application line also builds the device-to-platform link (the one tier not built), so the plan
   says it should not be reallocated. Two AI lines, patient-wise evaluation (₱7,000) and feature-fusion training and
   ablation (₱5,000), were done unfunded in November: keep the ₱12,000 for repeating them on Filipino recordings, or move it?
9. Check the DOH facility counts (26,504 / 2,682 / 836) as in the papers' to-do list (the plan says "counts to be re-checked").
10. Seed terms: repayable from 40% of net earnings (as the plan assumes), share capital, or an unconditional grant? The
    balance-sheet note gives all three.
11. Tax: confirm with an accountant that the ₱377,000 pre-operating loss covers Year 1 income tax, and whether the 3%
    percentage tax (about ₱8,025 on Year 1 revenue, not included) applies.
12. Training four workers per facility while Essential carries two user accounts: the plan says a facility needing more
    users moves to Clinical (not in the revenue model). Agree?
13. Risk 7 (false reassurance from an unreviewed result) is graded medium likelihood, high impact by this plan; confirm.

## Settings and assumptions to keep in step

- **App safety gating.** `GATING_LIVE = True` at the top of the builder since the gating change was published on 5 Dec
  (14:24 PHT); the plan was rebuilt with `--pdf`. With `True`, the Overview, IV.A, the patient-safety
  core value, VII.A step 3, VII.B and risk 7 read "a patient sees a result, labelled as a screening aid, only after a
  practitioner has reviewed it; a flagged murmur gets no automatic activity plan".
- **Cloud cost counted once.** The ₱18,000 cloud operation line of the seed pays the ₱350 per facility cloud allowance in
  cost of services (concept note); there is no separate hosting expense. Year 1: opex ₱15,000, net profit ₱160,900,
  investor 40% ₱64,360; balance sheet cash ₱235,790 = liabilities ₱451,890 + equity (₱216,100).
- **Recovery.** Cumulative gross profit passes ₱500,000 in commercial month 21 (month 35 from funding); at the Year 1
  overhead share (8.5%) carried forward, cumulative net profit passes it in commercial month 22 (month 36) and the
  investor's 40% returns it in commercial month 35 (month 49).
- **Assumptions labelled in the plan:** FDA notification granted by funding month 15 (facility sales from M1); cash basis
  for licences (accrual would lower Year 1 profit by ₱19,350); development and the IP filing fees (₱17,000) expensed;
  marketing spread over the 13 first-year customers; no churn.
