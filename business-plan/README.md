# Business plan

**What it is.** `Resondi-Business-Plan-2026-12-05.docx` / `.pdf` (27 pages: 3 unnumbered front pages, then pages
1-24) is Resondi's business plan (user, 5 Dec 2026), laid out after the 14 photographed pages of a school
business-plan template the user supplied: cover, brand page, table of contents, sections I-IX and appendices. It was
drafted by an AI agent, checked by two AI reviewer agents (numbers; claims and template fidelity) and corrected
(about 40 fixes, user: "fix the fixes in the business plan"). The final copy is in `../Final Papers/`.

- Every peso figure is imported from `build/finpack/model.py`, the bill of materials (₱2,775) from
  `build/fig/bom_v2.py`; prices, tiers, bundles and the risk register are read from the concept note at build time.
- AI drafts, marked as such in the plan: vision, mission, tagline, Year 1 operating assumptions, the balance-sheet
  treatment of the seed. Anything the project has no record of is written "not recorded".
- Same-site comparison stays in the Clinical tier, as in the 6 Nov concept note, pending the team's confirmation.

**Builder.** `build/business_plan/build_business_plan.py`

```
python build/business_plan/build_business_plan.py          # docx only
python build/business_plan/build_business_plan.py --pdf    # docx, then PDF through WPS (two passes, so the
                                                           # table of contents gets real page numbers)
```

After a rebuild, copy both files to `../Final Papers/` under the same names.

**`GATING_LIVE` switch** (top of the builder). It chooses how the plan describes who sees a result before practitioner
review. `True` since the app's safety gating was published on 5 Dec (14:24 PHT): "a patient sees a result, labelled as a
screening aid, only after a practitioner has reviewed it; a flagged murmur gets no automatic activity plan". `False`
gives the pre-publish wording. Rebuild with `--pdf` after changing it. (The comment above the switch still says the
change is not yet published; the value is what counts.)

**`GUIDE-MAP.md`.** Maps every template page to the plan page that implements it, lists what could not be followed
and why, the 13 questions for the team, and the settings and assumptions to keep in step (cloud cost counted once,
recovery months, labelled assumptions).
