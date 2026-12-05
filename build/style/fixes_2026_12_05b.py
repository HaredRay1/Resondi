"""Second round of reviewer fixes (5 Dec 2026; user: "fix the paper findings too"). Three independent reviewers read the
IMRaD, the research plan and Chapters 1-5; every finding below was checked against the papers and the result files
before it was written here (numbers recomputed in this session are noted beside them).

Same shape as fixes_2026_12_05: IMRAD and PLAN are (old, new) pairs for final_fixes.apply, run right after the first
round, so each `old` is the finished text. CHAPTERS[n] pairs run after the first round's chapter pairs. Formatting
changes that are not text substitutions are the functions at the bottom.
"""
from docx.oxml.ns import qn

HEART_LIMITS = (" Three further limits apply: heart rate is read from the median interval between first heart sounds "
                "and has not been tested in irregular rhythms such as atrial fibrillation; CirCor's murmurs come mostly "
                "from children with congenital heart disease, unlike the valve disease more common in adults; and "
                "recording with the diaphragm alone under-captures low-pitched sounds such as S3 and S4.")

# SPRSound rebalancing (recomputed 5 Dec with fusion.sprs_balanced_rows on work-exp/raw_*.npz): ICBHI training set
# 22,919 windows, 11,574 healthy; SPRSound training set 49,417 windows, 40,401 healthy, 9,016 adventitious; kept 20,590
# = 9,016 + 11,574 healthy.
SPRS_OLD = "healthy windows were capped at the number in ICBHI (20,590 of 49,417),"
SPRS_NEW = ("healthy windows were capped at the number of healthy windows in the ICBHI training set (11,574), leaving "
            "20,590 of its 49,417 training windows,")

# Fold SDs: sample SDs (n - 1), as in plan Table 9 and in jamovi. cv-results.json per_fold: MFCC 2.96, fusion
# ensemble 3.10 (the tables printed the population SDs 2.65 and 2.77). Fusion validation, three seeds 48.9 / 47.4 /
# 49.9: sample SD 1.3 (population 1.0).
SD_PAIRS = [("34.1 ± 2.7", "34.1 ± 3.0"), ("39.9 ± 2.8", "39.9 ± 3.1")]

FOLD_NOTE = [("Points are fold means with 95% confidence intervals.",
              "Points are means of the five folds with 95% confidence intervals; squares are medians.")]

# ---------------------------------------------------------------- IMRaD (British spelling)
IMRAD = [
    # I2: the original classifier was trained on patient-level condition labels (see Dataset)
    ("Like the rebuilt models, it classified respiratory sound patterns and did not identify diseases.",
     "Its four outputs were trained on patient-level condition labels (asthma, bronchiolitis, pneumonia and healthy; "
     "see Dataset) and displayed in the application as the sound patterns normal, wheezing, crackles, and wheezing with "
     "crackles; the rebuilt models, by contrast, were trained on sound labels."),
    # I3: the Discussion contradicted the Results (final-test-log.csv: fdc3 ICBHI-only 0.3667, MFCC + SPRSound 0.3674,
    # MFCC ICBHI-only 0.3504)
    ("First, architecture alone did not help: on ICBHI data alone, the fusion network was not clearly better than the "
     "single MFCC network on the test patients, and a late-fusion average of three networks did no better. The gain "
     "came with adding a second training corpus to the fusion network.",
     "First, neither change alone moved the result far: on the 31 test patients the fusion network trained on ICBHI "
     "alone and the MFCC network trained with SPRSound each scored 36.7 percent, about two points above the MFCC "
     "network on ICBHI alone, and a late-fusion average of three networks did no better. The clear gain in "
     "cross-validation came with both changes together, and these runs cannot separate them."),
    # I4
    (SPRS_OLD, SPRS_NEW),
    # I5: noise was measured, not rated per setting
    ("performance across ambient noise conditions", "ambient noise in the three recording settings"),
    ("Signal acquisition, recording clarity, and operation across ambient conditions support the conclusion that the "
     "device captures usable respiratory audio in the settings it is intended for.",
     "Signal acquisition and recording clarity suggest that the device captures audio that raters judged usable; "
     "quality was not rated separately for each noise setting."),
    ("Taken together these findings indicate that acquisition is not the limiting component of the system.",
     "On these measures acquisition did not appear to be the weakest component, although whether the device's "
     "microphone limits classification has not been tested."),
    # I6: the application runs the three-seed ensemble (export_fusion_onnx.py); it was never scored on the test patients
    ("and the heart rows from Table 6. The murmur detector missed its pre-specified 80 percent sensitivity. None of "
     "these models has been tested on labelled Resondi device recordings.",
     "and the heart rows from Table 6. The murmur detector missed its pre-specified 80 percent sensitivity. None of "
     "these models has been tested on labelled Resondi device recordings. The network in the application combines "
     "three seeds trained on the 65 training patients; cross-validation estimates that design with models retrained "
     "in each fold, and the pre-specified test row is seed 33 alone. The combined network itself was not scored on "
     "the test patients."),
    ("+5.9 points (+1.0 to +10.3), p = .008", "+5.9 points (+1.0 to +10.3), one-sided p = .008"),
    # I8: heart recordings are recorded and filed; their processing was not part of the evaluation
    ("Resondi acquires, organises, and processes lung sound recordings at seven standardised sites and heart sound "
     "recordings at five, operates in the three ambient settings tested, and produces",
     "Resondi acquires, organises, and processes lung sound recordings at seven standardised sites; records and files "
     "heart sound recordings at five; operates in the three ambient settings tested; and produces"),
    # I9: the field build, in the past tense
    ("The device pairs a conventional acoustic chest piece", "The field build paired a conventional acoustic chest piece"),
    ("The assembly is housed in a 3D-printed polylactic acid casing.",
     "The assembly was housed in a 3D-printed polylactic acid casing."),
    ("the microcontroller samples the preamplified acoustic signal, writes the recording to MicroSD",
     "the microcontroller sampled the preamplified acoustic signal, wrote the recording to MicroSD"),
    ("in WAV format, and advertises over Bluetooth Low Energy. Two storage paths operate in parallel: recordings "
     "transfer to the paired mobile application where a phone is present, and are retained on MicroSD for later "
     "transfer where it is not. Capture therefore does not depend on connectivity.",
     "in WAV format, and advertised over Bluetooth Low Energy. Two storage paths operated in parallel: recordings "
     "transferred to the paired mobile application where a phone was present, and were retained on MicroSD for later "
     "transfer where it was not. Capture therefore did not depend on connectivity."),
    # I10
    ("the heart-rate error was 3.03 beats per minute against 3.01, and the murmur flag was the same on 99.7 percent of "
     "recordings, and murmur sensitivity",
     "the heart-rate error was 3.03 beats per minute against 3.01, the murmur flag was the same on 99.7 percent of "
     "recordings, and murmur sensitivity"),
    # I11 / C2: the jamovi plots show means (with 95% CI) and medians, not the individual folds
    ("Balanced Accuracy of the Two Architectures in Each of the Five Folds",
     "Mean and Median Balanced Accuracy of the Two Architectures Across the Five Folds"),
    ("Produced in jamovi (jmv, paired-samples comparison of 126 patients).",
     "Produced in jamovi (jmv, paired-samples comparison of 126 patients). Points are means of 126 patients with 95% "
     "confidence intervals; squares are medians."),
    # I12
    ("This is a weak result rather than a null one, but it rests on fifteen observations and no inference should be "
     "drawn from it.", "The result rests on fifteen observations, and no inference should be drawn from it."),
    # I13: Figure 3 was cited before Figures 1 and 2
    ("between examinations and between operators (Figure 3).", "between examinations and between operators."),
    ("Recordings are taken at seven standardised sites. A tracheal",
     "Recordings are taken at seven standardised sites (Figure 3). A tracheal"),
    # I14
    ("artifact", "artefact"),
    # I15
    ("the fusion network took a median of 2.0 seconds per recording in the application, including fetching the audio, "
     "and the heart-sound",
     "the fusion network took a median of 2.0 seconds per recording in the application, including fetching the audio "
     "(a median, whereas the original's 3.97 seconds is a mean), and the heart-sound"),
    # C13: the fusion network has not been tested under added noise
    ("Confirm on labelled device recordings that the fusion network now running in the application performs as it did "
     "on the public test patients.",
     "Confirm on labelled device recordings that the fusion network now running in the application performs as it did "
     "on the public test patients, and repeat the added-noise test (20, 10 and 5 dB) on it."),
] + SD_PAIRS + FOLD_NOTE

# ---------------------------------------------------------------- research plan (American spelling)
PLAN = [
    # P2: the tested device used an electret microphone
    ("while Resondi uses a digital MEMS microphone, device results will always be reported separately",
     "while Resondi uses a different microphone (an electret microphone on a MAX4466 board in the field build; an "
     "INMP441 digital MEMS microphone in version 2.0), device results will always be reported separately"),
    ("Values are from the VER 2.0 specification sheet and bill of materials.",
     "Values are from the VER 2.0 specification sheet and bill of materials. The results in this plan were obtained "
     "with the earlier field build, which used an electret microphone on a MAX4466 board and Bluetooth Low Energy."),
    # P3: the test patients were read three times, once per round (note to Table 15)
    ("The model was chosen on validation before the test patients were read, and the test subset was scored once.",
     "The model was chosen on validation before the test patients were read. This model was scored on the test subset "
     "once, in the first of three readings (see the note to Table 15)."),
    ("the testing subset will be used once, for the final model.",
     "the testing subset will be used once for each final model, fixed in advance (in this study it was read three "
     "times, once in each round of model development; see the note to Table 15)."),
    ("which justifies scoring the test subset once and reporting every test run",
     "which justifies scoring each model on the test subset only once and reporting every test run"),
    # P5: recording order (Figure 15 numbers Erb's point 3)
    ("it guides the operator through the aortic, pulmonic, tricuspid and mitral areas and Erb's point, in order from "
     "the base of the heart to the apex (Figure 15)",
     "it guides the operator through the aortic and pulmonic areas, Erb's point, and the tricuspid and mitral areas, in "
     "order from the base of the heart to the apex (Figure 15)"),
    # P7: the first bar is the deployed design retrained on the same split (Table 12 row of the same name)
    ("Test Balanced Accuracy of the Deployed, Individual, and Fusion Models",
     "Test Balanced Accuracy of the Retrained Deployed Design, the Individual Models, and the Fusion Models"),
    ("Grey bars are", "Gray bars are"),
    # P11: experiments-validation.csv logs seed 11 at 0.4550; retrained for testing it scored 0.4721 (final-test-log.csv)
    ("The jointly trained three-branch (46.9) and two-branch (43.9) fusion networks are reported in Table 12.",
     "The jointly trained three-branch (46.9) and two-branch (43.9) fusion networks are reported in Table 12. The "
     "configuration chosen on 11 November (MFCC, first rebuilt design, seed 11) was logged at 45.5 percent and scored "
     "47.2 percent when retrained for testing, because neural-network training is not fully deterministic even with a "
     "fixed seed (see the Discussion)."),
    # P12
    ("rather than by default.", "rather than by default; Table 6 lists the analysis planned for each research question."),
    # C3: the per-patient test
    ("McNemar's exact test; odds ratio", "McNemar's exact test; odds ratio; per-patient Wilcoxon signed-rank (Holm)"),
    # P13
    ("model analyses each 1-second window", "model analyzes each 1-second window"),
    ("validation form afterwards,", "validation form afterward,"),
    # P14: the majority-baseline point was made twice in one paragraph; the 17-minute sentence stays in RQ5
    ("with ROC-AUC included where appropriate to the classification design. Accuracy will be reported alongside the "
     "majority-class baseline, since the reference database is severely imbalanced and accuracy alone would overstate "
     "performance: a model that always predicted the most frequent class would achieve a high accuracy while "
     "detecting nothing. Balanced accuracy",
     "with ROC-AUC included where appropriate to the classification design. Balanced accuracy"),
    ("The recording-quality check was the slowest stage at 144.68 seconds, longer than the 15-second recording it "
     "assesses, so across the seven lung sites the quality check alone would add about 17 minutes to an examination, "
     "and more with Heart Mode.",
     "The recording-quality check was the slowest stage at 144.68 seconds, longer than the 15-second recording it "
     "assesses (see Research Question 5)."),
    # P15: the bootstrap p is one-sided (cv-paired.txt: one-sided p = 0.0082)
    ("one-sided p = 0.008)", "one-sided p = .008)"),
    ("CI 1.0 to 10.3, p = 0.008)", "CI 1.0 to 10.3, one-sided p = .008)"),
    ("+5.9 points (+1.0 to +10.3), p = .008", "+5.9 points (+1.0 to +10.3), one-sided p = .008"),
    # P16: noise reduced the single-branch model to near chance, not to nothing
    ("while a change of device or noise level erased the model's skill entirely",
     "while a change of device or noise level erased most of the single-branch model's skill"),
    # P17 and the "validated" scan
    ("unless technically connected and validated.",
     "unless technically connected and tested, and will be shown with the limits of that testing."),
    ("can be calibrated and validated.", "can be calibrated and tested."),
    # P18
    ("Research exports will exclude unnecessary personally identifiable information.",
     "Research exports will exclude unnecessary personally identifiable information. This dashboard was not built in "
     "this study."),
    # I4, I7, I11 / C2
    (SPRS_OLD, SPRS_NEW),
    ("(48.7 ± 1.0 percent)", "(48.7 ± 1.3 percent)"),
    ("Balanced Accuracy of the Two Designs in Each of the Five Folds",
     "Mean and Median Balanced Accuracy of the Two Designs Across the Five Folds"),
    ("Produced in jamovi (jmv 2.8, paired samples, 126 patients).",
     "Produced in jamovi (jmv 2.8, paired samples, 126 patients). Points are means of 126 patients with 95% confidence "
     "intervals; squares are medians."),
] + SD_PAIRS + FOLD_NOTE

# ---------------------------------------------------------------- chapters (American spelling)
CHAPTERS = {
    1: [
        ("The study was conducted from July to November 2026.", "The study was conducted from July to December 2026."),
        ("were trained and tested on public datasets, in November 2026.",
         "were trained and tested on public datasets, in November 2026. The application's review and safety functions "
         "were revised in late November and December 2026."),
    ],
    2: [
        ("and McNemar's exact test for clean versus noise-contaminated recordings,",
         "and McNemar's exact test and the Wilcoxon signed-rank test for clean versus noise-contaminated recordings,"),
        ("AI classifications , comment on them", "AI classifications, comment on them"),
        ("A practitioner-review workflow allows qualified reviewers to review each AI result, record their own "
         "interpretation, approve, disapprove, or return its recommended exercises.",
         "A practitioner-review workflow allows qualified practitioners to examine each AI result, record their own "
         "interpretation, and approve, disapprove, or return its recommended exercises."),
        ("suitable expert-validated reference information", "suitable expert-confirmed reference information"),
    ],
    3: [
        ("using McNemar's exact test with Holm adjustment at the 0.05 level of significance.",
         "using McNemar's exact test with Holm adjustment, and, because cycles from one patient are not independent, "
         "per patient with the Wilcoxon signed-rank test on each patient's share of cycles classified correctly, "
         "Holm-adjusted, at the 0.05 level of significance."),
    ],
    4: [
        ("Balanced Accuracy of the Two Architectures in Each of the Five Folds",
         "Mean and Median Balanced Accuracy of the Two Architectures Across the Five Folds"),
        ("and the fusion network scored higher in every fold (Figure 15).",
         "and the fusion network scored higher in each of the five folds (means and medians across folds in Figure 15)."),
        ("where the model it replaced had given", "where the interim Edge Impulse model it replaced had given"),
        ("had not been returned when the models were trained; and the murmur detector missed its pre-specified "
         "sensitivity.",
         "had not been returned when the models were trained; and the murmur detector missed its pre-specified "
         "sensitivity." + HEART_LIMITS),
    ],
    5: [
        ("trained on adult recordings alone", "trained on ICBHI alone"),
        ("Version 2.0 of the device can be built for ₱2,775 in materials,",
         "Version 2.0 of the device costs ₱2,775 in listed materials and ₱4,000 fully loaded, including the protection "
         "and charging parts the materials list leaves out,"),
        ("test the heart models on Resondi heart recordings labeled by a cardiologist.",
         "test the heart models on Resondi heart recordings labeled by a cardiologist. Repeat the added-noise test (20, "
         "10, and 5 dB) on the fusion network now in the application."),
    ],
}


# ---------------------------------------------------------------- research plan: layout fixes
def _text(el):
    return "".join(t.text or "" for t in el.iter(qn("w:t")))


def _is_blank(p):
    return (not _text(p).strip() and p.find(".//" + qn("w:drawing")) is None and p.find(".//" + qn("w:pict")) is None
            and p.find(".//" + qn("w:sectPr")) is None and p.find(".//" + qn("w:br")) is None
            and p.find(".//" + qn("w:object")) is None)


def plan_layout(doc):
    """P19: drop the empty Heading 2 and the blank paragraphs around the hypotheses; P20: put MDmaxx (n.d.) in its
    alphabetical place; P15: true minus signs for negative numbers. Returns counts for the log."""
    body = doc.element.body
    top = [e for e in body.iterchildren() if e.tag == qn("w:p")]
    style = lambda p: (p.find(qn("w:pPr") + "/" + qn("w:pStyle")).get(qn("w:val"))
                       if p.find(qn("w:pPr") + "/" + qn("w:pStyle")) is not None else "")
    drop = [p for p in top if _is_blank(p) and style(p).replace(" ", "").lower() in ("heading2",)]
    h0 = next(i for i, p in enumerate(top) if _text(p).startswith("H₀:"))
    i = h0 - 1
    while _is_blank(top[i]):
        drop.append(top[i]); i -= 1
    h1 = next(i for i, p in enumerate(top) if _text(p).startswith("H₁:"))
    i = h1 + 1
    while _is_blank(top[i]):
        drop.append(top[i]); i += 1
    assert len(drop) == 5, len(drop)
    for p in drop:
        body.remove(p)

    top = [e for e in body.iterchildren() if e.tag == qn("w:p")]
    md = [p for p in top if _text(p).startswith("MDmaxx. (n.d.)")]
    leng = [p for p in top if _text(p).startswith("Leng, S.")]
    assert len(md) == 1 and len(leng) == 1, (len(md), len(leng))
    leng[0].addnext(md[0])

    # a hyphen is a minus sign when a digit follows and it starts the cell or follows a space, "(" or "="
    minus, seen = 0, []
    for p in body.iter(qn("w:p")):
        before = ""                      # last character of the paragraph's text so far
        for t in p.iter(qn("w:t")):
            s = t.text or ""
            if not s:
                continue
            out = []
            for k, ch in enumerate(s):
                left = s[k - 1] if k else before
                right = s[k + 1] if k + 1 < len(s) else ""
                if ch == "-" and right.isdigit() and left in ("", " ", "(", "=", " "):
                    out.append("−")
                    minus += 1
                    seen.append((_text(p)[:0] + s[max(0, k - 15):k + 8]))
                else:
                    out.append(ch)
            t.text = "".join(out)
            before = s[-1]
    assert minus >= 10, minus
    return len(drop), 1, minus, seen


# ---------------------------------------------------------------- chapters: formatting fixes
def _italicize(p, sub):
    """Italicize `sub` inside paragraph p, splitting runs at its edges."""
    import copy
    text = "".join(r.text for r in p.runs)
    i = text.find(sub)
    assert i >= 0, sub
    j = i + len(sub)
    pos = 0
    for r in list(p.runs):
        a, b = pos, pos + len(r.text)
        pos = b
        if b <= i or a >= j:
            continue
        s, e = max(i, a) - a, min(j, b) - a
        pieces = [(r.text[:s], False), (r.text[s:e], True), (r.text[e:], False)]
        anchor = r._r
        first = True
        for txt, it in pieces:
            if not txt:
                continue
            if first:
                r.text = txt
                r.italic = it
                first = False
                prev = r._r
            else:
                el = copy.deepcopy(anchor)
                prev.addnext(el)
                from docx.text.run import Run
                nr = Run(el, p)
                nr.text = txt
                nr.italic = it
                prev = el


def chapters_layout(c, n):
    """Formatting the reviewers found (C7, C8, C14, C16). c is the engine2 chapter object."""
    import copy
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    ps = c.paras()
    done = []
    if n == 1:   # C16: Figure 1 is a Google Maps screenshot
        cap = [p for p in ps if p.text.strip().startswith("Figure 1. Location of Puerto Princesa City")]
        assert len(cap) == 1
        new = copy.deepcopy(cap[0]._p)
        cap[0]._p.addnext(new)
        from docx.text.paragraph import Paragraph
        np_ = Paragraph(new, cap[0]._parent)
        runs = np_.runs
        for r in runs[1:]:
            r._r.getparent().remove(r._r)
        runs[0].text = "Source: Google Maps"
        runs[0].bold = False
        runs[0].italic = False
        np_.alignment = WD_ALIGN_PARAGRAPH.CENTER
        c.log.append((c.section, "Added", "", "Source: Google Maps (below Figure 1)", WHY))
        done.append("source line")
    if n == 2:
        # C14: two sections were set entirely in italics (Themes 1 and 6); keep italics only for titles of works
        flat = 0
        for p in ps:
            t = p.text
            if len(t) < 60 or t.strip().startswith("Figure"):
                continue
            it = sum(len(r.text) for r in p.runs if r.italic)
            if it / len(t) > 0.9:
                for r in p.runs:
                    r.italic = False
                flat += 1
        title = "The CirCor DigiScope Dataset: From Murmur Detection to Murmur Classification"
        hit = [p for p in ps if title in p.text]
        assert len(hit) == 1
        _italicize(hit[0], title)
        assert flat >= 60, flat
        # C14: the paradigm description and Definition of Terms were in Times New Roman 12; the chapter is Arial 11
        tnr = 0
        for p in ps:
            for el in [p._p] + [r._r for r in p.runs]:
                for rpr in el.iter(qn("w:rPr")):
                    f = rpr.find(qn("w:rFonts"))
                    if f is not None and f.get(qn("w:ascii")) == "Times New Roman":
                        rpr.remove(f)
                        tnr += 1
                        for tag in ("w:sz", "w:szCs"):
                            s = rpr.find(qn(tag))
                            if s is not None and s.get(qn("w:val")) == "24":
                                rpr.remove(s)
        assert tnr >= 40, tnr
        # C8: the trailing empty paragraph made a blank last page
        last = ps[-1]
        assert not last.text.strip() and _is_blank(last._p), repr(last.text)
        last._p.getparent().remove(last._p)
        c.log.append((c.section, "Revised", "italic Themes 1 and 6; Times New Roman definitions; blank last page",
                      "roman body text; Arial throughout; no blank page", WHY))
        done.append(f"italics {flat}, fonts {tnr}, trailing paragraph")
    if n == 3:
        texts = [p.text.strip() for p in ps]
        fig4 = texts.index("Figure 4. Schematic Diagram for Data Analysis Procedures")
        eth = texts.index("Ethical Considerations")
        # C7: a keep-with-next chain from the diagram through the whole Data Analysis list was longer than a page, so
        # the caption was cut from its diagram; keep the diagram with its caption and release the rest
        assert ps[fig4 - 1]._p.find(".//" + qn("wp:inline")) is not None
        ps[fig4 - 1].paragraph_format.keep_with_next = True
        for p in ps[fig4:eth]:
            p.paragraph_format.keep_with_next = False
        # C14: the procedure paragraphs were italic; their underlined subheadings stay as they are
        start = texts.index("Reference Cardiopulmonary Sound Collection and Validation",
                            texts.index("Figure 3. Schematic Diagram of Procedures"))
        flat = 0
        for p in ps[start:fig4 - 1]:
            t = p.text
            if len(t) > 80 and sum(len(r.text) for r in p.runs if r.italic) / len(t) > 0.9:
                for r in p.runs:
                    r.italic = False
                flat += 1
        assert flat >= 8, flat
        c.log.append((c.section, "Revised", "Figure 4 caption on the page after its diagram; italic procedure text",
                      "caption kept with its diagram; roman body text", WHY))
        done.append(f"keep-with-next, italics {flat}")
    return done


WHY = "Reviewer check of 5 Dec 2026 (second round)."
