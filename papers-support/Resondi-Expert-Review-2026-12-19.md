# Resondi: review by seven expert reviewers (19 Dec 2026)

Seven AI reviewers each read the final papers from one field:
- a hardware and acoustics engineer;
- a machine-learning and audio engineer;
- a biostatistician;
- a clinician, regulator and ethics reviewer;
- a health-IT and security engineer;
- an academic adviser;
- a health economist.

They read the papers in `Final Papers/`, the model code and results in `model-rebuild/`, and the app snapshots in `app-changes/`. They changed nothing. They skipped limitations the papers already disclose (the 40% field agreement, the old leaky model, the missing gateway, the device-audio weakness, the survey run on the old model) and flagged them only where the disclosure is wrong somewhere.

Findings marked **[checked]** were re-checked against the files by the lead session.

## What held up

The reviewers found these sound:
- **Arithmetic:**
  - Every money figure in the business plan (`build/finpack/model.py`).
  - The bill of materials (₱2,775).
  - Every recomputed p-value and confidence interval: Wilson 19.8–64.3, p = .148, the cross-validation figures, and the noise-test McNemar and Holm values.
- **Numbers match across all seven papers:** sites, n = 27, acceptance scores, response times, cost, lung and heart results, and dates.
- **Splits:** the ICBHI and SPRSound splits are patient-wise, the cross-validation folds are disjoint, balanced accuracy is computed correctly, and the class mapping matches Table 1.
- **Browser and Python models agree:** 600 of 600 windows for the lung model, 25 of 25 recordings for the heart models.
- **Clean text:** no leftovers from other papers, no placeholders, no old project name, and the tense rules are respected.

## A. Fix or prepare before the defense (critical)

| # | Finding | Where | Fix |
|---|---|---|---|
| A1 **[checked]** | **The app sends patients' health data to a general AI language model, and no paper says so.** The `assessSeverity` function sends age, sex, symptoms, medical history and family history to Base44's `InvokeLLM`. That model returns the normal/mild/moderate/severe flag and the note the patient reads, and the flag also chooses the exercise plan. No paper mentions a language model. The research plan defines severity as a formula of model scores, and C3 says recordings were "accessed only by members of the research team". Health data is sensitive personal information under RA 10173, and this sends it to an unnamed processor, probably abroad. | `app-changes/app-fixes-2026-12-05/base44/functions/assessSeverity/entry.ts`; C3, C4, IMRaD, plan | In the app: stop sending medical and family history, or replace the language model with fixed template text and a formula. In the papers: disclose it in Methods and in the AI disclosure, or remove it from the app. |
| A2 **[checked]** | **The CirCor heart split is not fully patient-wise.** CirCor gives children who attended both campaigns a second ID ("Additional ID"). There are 70 such pairs, 37 were split across partitions, and **18 of the 189 test patients have their twin in train or validation**. Five of them are murmur-positive test patients. The IMRaD says "no patient's recordings fell on more than one side". | `model-rebuild/scripts/heart_data.py`; IMRaD Methods | Quick: re-score the saved heart models without the 18 test patients and report both results (about 15 min). Proper: group the two IDs together, re-split and retrain (about 2–3 h of CPU time). |
| A3 **[checked]** | **The fusion-vs-MFCC test is called "pre-specified one-sided", but it was set up on 12 Nov**, 48 minutes after a test reading that already favoured fusion. The fusion network did not exist when the plan was approved on 17 July. The papers also leave out three things: the abstract's p = 0.008 is one-sided; the folds share training data (corrected t gives p ≈ 0.044 two-sided); and the comparison sets a 3-seed ensemble against a 1-seed baseline. | Plan, Data Analysis; abstract; C4; C5 | Report it two-sided (p ≈ 0.016, or 0.044 with the correction) and as supporting, not confirmatory, evidence. Call the comparator "a wider MFCC network trained like the fusion network", not "the original design". Optional: run MFCC cross-validation with 2 more seeds (30–60 min). |
| A4 | **The ICBHI test set was read about 6 times (about 17 models), not "three times".** One read the papers do not report scored a wider MFCC network at 38.1%, close to fusion's 39.4%. Excluding the validation patients, the cross-validation gain still holds (+6.2 points). | IMRaD; C4 ("scored three times"); `results/final-test-log.csv` | Give the real count and list every read in a table, and name cross-validation as the primary estimate. |
| A5 | **Which microphone was in the tested unit?** The papers say electret + MAX4466. The 83-page report's cost table lists an INMP441 and a **MAX9814**, and the 3.1 mA current it gives is the MAX9814's. The 10 Nov device-test note credits an INMP441. A MAX9814 has automatic gain, which would make the 45 vs 32 dB comparison meaningless. | C3, C4, IMRaD vs `source-material/RIM-FULLPAPER-2026-9_1.pdf` pp. 8–9 | Open the field unit and photograph the board. Bring the photo to the defense. |
| A6 | **The signal and noise figures changed from the 83-page report without a note.** That report gave the signal as 32.49 vs 7.89 dB, and noise as ward 32.49, quiet room 27.88 and community 25.67 (community quietest). The finals give 45 vs 32 dB and 24/35/42 dB (community loudest). | IMRaD RQ1, C4 vs 83-page report pp. 9, 12–13 | Find the raw measurement sheet and bring it. If it is gone, prepare a one-line explanation (the value 32.49 appears twice in the old report, which looks like a copy error). |
| A7 | **The public live app does not match the safeguards the papers describe.** Hiding results until review is done only in the browser: the patient's browser creates the result and can read it (developer tools show it). Patients can set their own `submission_status`. One shared admin password turns any account into an admin. Two demo practitioners ("Dr. Ilaya Fictis", "Test Practitioner") are still verified and selectable. The History-PDF fix is saved but not published. | IMRaD RQ3, C4 "Role-Based Access" vs `app-changes/*` | Unverify the demo accounts. Move result release and the admin grant to the server. Publish the 05b fixes. Until then, reword the papers to "the interface withholds…". |
| A8 | **Chapter 2 misdescribes Tariq et al. (2022)**, the basis of the lung model. It says Tariq gave each representation "its own convolutional branch". In fact Tariq fused three CNNs and applied them to one representation at a time. The research plan has it right. | C2 lines 67 and 190 | Use the reworded sentences in section C. |
| A9 | **The chapters never say the original model was trained on diagnosis labels** (asthma, bronchiolitis, pneumonia, healthy), relabelled as sound patterns. The IMRaD and the plan say so. This changes what the 40% field figure means. | C3 line 24, C4 line 49 | Add one sentence: see section C. |

## B. Major

**Statistics and the evaluation**
1. **The plain accuracies in C4 are below the "always say Healthy" baseline:** 43.0% against 52.8% on ICBHI, and 66.2% against 77.3% on SPRSound. Cohen's kappa is promised but never given. Fusion kappa in cross-validation is **0.18 (CI 0.13–0.24), slight agreement**. As a healthy/abnormal screen, sensitivity is 77% and specificity 40%.
2. **The UTAUT "acceptance" score (3.95) does not measure acceptance.** The three behavioural-intention items came back empty; C3 and C4 do not say so. Facilitating conditions asks lay respondents about ISO 13485 and IEC 62304. Only 1 of the 27 respondents is a practitioner. The interpretation bands are never defined.
3. **RQ1 and RQ5 give single means with no n or SD, though the methods promise SDs.** There is no inter-rater agreement for the 3 clarity raters, and the clarity raters are not named under Participants. Noise was measured in the room, not in the recordings.
4. **RQ6 noise test:** under noise the model labels almost everything **Crackles** (91.5% at 20 dB). That means false crackles, not random answers. The noise was synthetic white noise across the whole 0–8 kHz band, and the test used the old MFCC network, not the deployed fusion network. The hypothesis should name the model that was actually tested.
5. **No sample-size or power justification.** At n = 15 the agreement test had about 21% power; about 62 recordings would be needed for 80% power.
6. **The 15 field recordings:** the researchers assigned the labels and the study's own consultants confirmed them without blinding. The papers say "reference labels" without that qualifier. Accounts of who set the labels differ between C3, the IMRaD and the business plan. The 25% chance level assumes uniform label marginals, which is unknown. The labels are no longer linked to the audio (say this in C3).
7. **Murmur threshold:** it was set at the edge of 80% on 36 validation positives, so a miss on test was likely. Wilson CI 50.3–79.8 excludes 80%; the papers say the interval "still includes 80 percent", which holds only for the bootstrap interval. PPV falls to about 55% at 5% prevalence. The 66.7% is per patient across about 4 sites, so one analysed recording is less sensitive. The models were trained on Brazilian children and are deployed to adults.
8. **What is evaluated is not what the app does.** Metrics are per annotated breathing cycle; the app gives one label per 15 s recording. The app-level accuracy is unmeasured. Running the app path on the 31 test patients would measure it (about 2 h).
9. **The children's result (56–57%) used SPRSound-specific normalisation the app does not apply.** Re-scoring with the app's normalisation would show the app-equivalent figure (about 10 min). It is also internal, not external, validation (same hospital and stethoscope). `accuracy-summary-lung-heart.md` says "126 adults", but 49 of the ICBHI patients are under 18.
10. **"Healthy" means "no crackle or wheeze annotated"**, and 75% of those cycles come from COPD patients. The model cannot detect absent breath sounds, bronchial breathing or stridor. Rename it "No crackle or wheeze detected".
11. **Heart-rate reference:** CirCor's segmentation is semi-automatic, so the 3.0 BPM error is agreement with that reference. Say "against CirCor's semi-automatic reference segmentation".

**Research-design consistency**

12. **A "removed" research question is still used.** The conventional-stethoscope comparison was removed (C1), yet C1, C3, C4 and C5 Conclusion 1 still claim "13 dB stronger". The conventional clarity ratings were not reported, and the one physician comparison favoured the conventional stethoscope. Call the questions untested, not removed, and report 13 dB as descriptive only. The IMRaD's "acquisition did not appear to be the weakest component" is contradicted by that same physician.
13. **RQ7's five aspects (including durability) are not what the UTAUT instrument measured.** The plan still promises them.
14. **C1's scope doesn't say the field results come from the field build plus the old classifier, while RQ2's cost is for the untested version 2.0.** The tested build's cost is never given.
15. **The automated quality check has a method but no result.** C3 says poor recordings were held back; C4 says they can reach the classifier. The 68/25/7% figures are human ratings, not the check's output.
16. **The plan reports a severity score that no other paper mentions** (R² 0.017, RMSE ≈ 43). The app's "severity" is actually the language model in A1.
17. **Literature gaps:** C2 rests on about 8 sources and cites Tzeng 2025 about 20 times, including for claims it does not support. There is no Philippine literature, and C4 has no citations at all. Arts 2020, Kim 2021, Park 2025, Bohadana 2014 and Gonzales 2023 are already in the plan's references.
18. **Ethics:** health research with human participants in the Philippines normally needs a PHREB-accredited ethics committee (RA 10532, NEGRIHP 2022) and the hospital's approval. The papers report only a school-level board. The papers do not say whose the 26 device recordings stored on the platform are, or whether consent covered cloud storage. Prepare the answer; commit to PHREB review for the next phase.

**Hardware**

19. **The 144.68 s quality check is not plausible** for a computation that takes milliseconds; it probably included a transfer or manual steps. The 83-page report's Figure 4.4 said 3.18 s. Say what the stage contained, or that this was not recorded.
20. **Decibel figures:** no instrument, weighting, reference or distance is stated, so "demonstrated" is too strong; say "indicated". A 35 dB ward is quieter than real wards. Subtracting gives a signal-to-noise headroom of 3 dB in the community. A test that needs no external reference: compare breath segments against a breath-hold segment in dBFS.
21. **Safety:** the plan says the battery has "protection circuitry" (line 56) but also that the cost leaves it out (line 300). No IEC 60601 or 62133 note and no cleaning protocol; the physicians' safety ratings (3/5 and 2/5) get no response. A point in the team's favour: the air tube means there is no electrical path to the patient.
22. **Repeatability is never mentioned**, though comparing the same site over time is the core claim. The MAX4466 rationale (that the same amplifier makes units comparable) is wrong: trimmer gain varies by about 14 dB. One morning of 5 sites × 3 repeats × 3–5 people would measure it.
23. **Domain shift:** play labelled ICBHI cycles through the chest piece and re-record them. That gives a labelled accuracy on device audio for one afternoon's work. "More decisive on device audio" is not evidence of anything; networks are overconfident on unfamiliar input.

**App and business plan**

24. The practitioner cannot confirm or correct the AI label; "Reviewed" only approves exercises. The business plan says the practitioner "confirms, changes or asks for a repeat".
25. The app is built for patients to use themselves, while the papers describe a health worker recording patients. No midwife or health worker usability test has been done.
26. The business plan sells a quality gate the app does not have.
27. The app builds cardio and jogging plans automatically when no murmur is flagged, which contradicts the plan's "will not prescribe rehabilitation". A missed aortic stenosis plus exertion is the dangerous case.
28. Device transfer: files carry no device, patient or site ID, sites are assigned by file order, and the date is the file's download time. The device Wi-Fi page is plain HTTP; its password setup cannot be checked because the firmware is not on this PC.
29. **Regulatory:** under the ASEAN rules (AMDD Rule 10), the device is likely **Class B (registration, CMDR)**, not Class A notification. A licence to operate and a quality system are needed. The business plan budgets ₱5,000 and rates the risk "low".
30. **Who pays** is never named; PhilHealth YAKAP does not appear. The model has zero churn, no sales lag, no staff and Year 2–3 operating costs "not costed". 44% of gross profit comes from untested school licences. About ₱36k of the seed pays for work already done.
31. Base44 at scale: about 42,000–57,000 uploads a month in Year 3 exceeds the top self-serve plan's credits. Data is stored abroad. There is no exit plan.

## C. Suggested replacement wording (papers are final: apply only if the team decides)

- **C2 line 67 (Tariq):** "Tariq et al. (2022) converted ICBHI clips into MFCC, spectrogram and chromagram images, trained three CNN architectures separately and fused them into one network (FDC-FS), which they applied to one representation at a time. Resondi adapts this idea: it fuses the three representations themselves, each in its own CNN branch, joined before a four-class output."
- **After C3 line 24:** "Its four outputs were trained on patient-level condition labels (asthma, bronchiolitis, pneumonia and healthy) applied to every segment and displayed as the four sound patterns; how the 793 COPD recordings were labelled was not recorded. The rebuilt models use per-cycle sound labels instead."
- **C3 line 26:** "The reference labels of the fifteen field recordings were not kept linked to the stored audio files, so the rebuilt classifier could not be scored on them."
- **C4 Table 2 note:** "Plain accuracy is below the share of healthy cycles (52.8 percent ICBHI, 77.3 percent SPRSound) that a model answering Healthy every time would reach, which is why balanced accuracy is primary. Cohen's kappa for the fusion network in cross-validation was 0.18 (95% CI 0.13–0.24), slight agreement."
- **C4 RQ6:** "Under added noise the network labelled almost every cycle Crackles (91.5 percent at 20 dB, 98.8 percent at 5 dB), so noise produces false crackle results rather than random ones. The noise was synthetic white Gaussian noise, and the signal-to-noise ratios tested have not been related to the ambient levels measured under Problem 1."
- **C4 RQ7:** "The three behavioural-intention items returned no responses, so intention to use, the UTAUT measure of acceptance, was not measured; 3.95 is the mean of the twelve determinant items."
- **C5 Conclusion 1:** "…it recorded in all three ambient settings tested. Its signal read about 13 dB higher than a conventional stethoscope's, but without a common reference or a recorded number of measurements, and one physician judged the conventional stethoscope clearer; whether Resondi records better than a conventional stethoscope remains unanswered."
- **Plan, Data Analysis:** delete "pre-specified" for the paired bootstrap, and report it two-sided.
- **Abstract, C1, C5:** "agreed on 6 of 15 recordings with labels assigned by the researchers and confirmed, unblinded, by the study's consulting physicians."

## D. Experiments the team can still run (cheapest first)

| Experiment | Cost | Answers |
|---|---|---|
| Re-score the heart models without the 18 twin-affected test patients | ~15 min | A2 |
| Re-score SPRSound children with the app's normalisation | ~10 min | B9 |
| Wilson CIs, kappa, PPV at 5% prevalence: add to the tables | ~30 min | B1, B7 |
| Run the app path on silence and room noise; compare device class shares with the training shares | ~30 min | B23 |
| MFCC cross-validation with 2 more seeds (ensemble vs ensemble) | 30–60 min CPU | A3 |
| App path on the 31 test patients' full recordings (recording-level accuracy) | ~2 h | B8 |
| Re-split CirCor grouping the twin IDs, retrain | 2–3 h CPU | A2 |
| Photograph the field unit's board | 10 min (team) | A5 |
| Test–retest: 5 sites × 3 repeats × 3–5 volunteers | one morning (team) | B22 |
| Play ICBHI cycles through the chest piece and re-record | one afternoon (team) | B23 |

## E. Hardest panel questions, with honest answers

1. **"Does an AI chatbot see patient data?"** Yes. A general-purpose language model through Base44 writes the patient note and the severity flag from age, sex, symptoms and history. The papers do not describe it; we will disclose it or replace it.
2. **"How many times did you look at the test set?"** About six times, roughly 17 models, not three. That is why cross-validation over all 126 patients is the primary estimate, and the gain holds without the validation patients (+6.2).
3. **"Always saying Healthy gets 53%. Your model gets 43%. Why use it?"** Plain accuracy rewards the majority class; balanced accuracy is 40% against 25% chance, but kappa is 0.18, slight. It catches 77% of abnormal cycles and flags 60% of healthy ones. That is why a practitioner reviews every result and why we never say "validated".
4. **"Which microphone did you test? Your earlier report lists an INMP441 and a MAX9814."** Answer with the board photo.
5. **"What FDA class are you?"** Probably Class B under the ASEAN rule for active diagnostic devices: registration, a licence to operate and a quality system. A CDRRHR classification request comes first.
6. **"Who labelled the 15 recordings, blinded?"** The researchers did, and the consulting physicians confirmed them without blinding, so the 40% is not agreement with independent clinicians.
7. **"Can the public use your app today, and who reviews?"** Answer with the current state; commit to closing sign-up and removing demo practitioners.
8. **"Who pays, from which budget, and when?"** The LGU's health fund, fed by PhilHealth YAKAP capitation. It must be in their plan the year before, so the first public sale is 6–12 months after we are ready.
