# Proposed paper fixes after the expert review (19 Dec 2026): for approval

The papers are final, so **nothing below has been applied.** Reply with the numbers to apply, for example "apply 1–8" or "apply all except 12". Each approved fix goes into the builders (`build/chapters/`, `build/imrad/`, `build/research-plan/`). Then the school copies, the fair copies and the compiled PDF are rebuilt, and the records are updated.

Sources: `papers-support/Resondi-Expert-Review-2026-12-19.md` and `model-rebuild/results/review-checks-2026-12-19.md`.

"Current" quotes are shortened with "…". Each fix applies everywhere the same sentence appears.

## Must fix: a statement is wrong

**1. Tariq et al. (2022) is described wrongly (C2 lines 67 and 190).**
- Current (C2 line 67): "…processed each with its own convolutional branch, and joined the three branches before classification. Their design is the basis of Resondi's lung model…"
- Proposed: "…converted ICBHI clips into MFCC, spectrogram and chromagram images, trained three CNN architectures separately and fused them into one network (FDC-FS), which they applied to one representation at a time. Resondi adapts this idea: it fuses the three representations themselves, each in its own CNN branch, joined before a four-class output."
- Line 190: make the matching change ("…showed that MFCCs, spectrograms and chromagrams each carry usable information and fused three CNNs; Resondi's lung model adapts this by giving each representation its own branch").

**2. The heart split sentence (IMRaD Methods; plan, same sentence).**
- Current: "…balanced by murmur label and by the dataset's two collection campaigns, so that no patient's recordings fell on more than one side."
- Proposed: "…balanced by murmur label and by the dataset's two collection campaigns. CirCor gives a second identifier to 70 children who attended both campaigns, and the split did not join the two, so 18 of the 189 test patients also appear in the training or validation set under their other identifier. Without those 18, murmur sensitivity was 67.7 percent (21 of 31) and specificity 96.9 percent, and the heart-rate error 3.1 beats per minute, against 66.7 percent, 97.1 percent and 3.0 with them, so the overlap did not raise the results."

**3. "Pre-specified one-sided" is wrong for the fusion comparison (plan, Data Analysis; C4, C5, IMRaD abstract and Results).**
- Current (plan): "…except two pre-specified one-sided tests: the exact binomial test of field agreement against chance and the paired bootstrap comparing the fusion network with the MFCC network."
- Proposed (plan): "…except the exact binomial test of field agreement against chance, which was pre-specified as one-sided. The paired bootstrap comparing the fusion network with the MFCC network was set up after the third reading of the test patients, which already favoured the fusion network, and is reported two-sided."
- Everywhere "p = 0.008" or "one-sided p = 0.008" appears (C4, C5, IMRaD abstract and Results, plan): change it to "two-sided p = 0.016".
- Add once, after the IMRaD and C4 results: "Because the fusion design was chosen using validation and test patients who are among the 126, the 40.0 percent may be slightly optimistic, and the comparison is supporting rather than confirmatory evidence. The comparator was a wider MFCC network trained like the fusion network, and it was a single model against a three-seed ensemble; single fusion models scored 39.0 to 39.5 percent."
- In the IMRaD abstract, change "34.0 percent for the original design" to "34.0 percent for a single-branch MFCC network".

**4. "Scored three times" (C4; IMRaD Results and Limitations; plan, four places).**
- Proposed: "The 31 ICBHI test patients were scored on six occasions during development, about 17 model versions in all, not once; the three round results reported here each had their primary version fixed in advance, and one other version, a wider MFCC network trained on ICBHI alone, scored 38.1 percent. Cross-validation across all 126 patients is therefore the primary estimate; leaving out the 30 validation patients used for selection, the gain stayed at 6.2 points."

**5. The children's result is not what the app does (C4, C5, IMRaD abstract and Results, plan).**
- Current: "…56.3 percent on held-out children."
- Proposed: add after it: "That figure used normalisation fitted to the children's own dataset. The application's model has the ICBHI normalisation built in; scored that way, it reached 36.7 percent on the same children and labelled only 3 percent of healthy children's breathing events Healthy, so the application should not be used on children. The test children also come from the same hospital and stethoscope as the SPRSound training children, so this is an internal, not an external, estimate."

**6. The original model's labels (C3 after line 24; short version in C4 line 49).**
- Proposed: "Its four outputs were trained on patient-level condition labels (asthma, bronchiolitis, pneumonia and healthy) applied to every segment and displayed as the four sound patterns; how the 793 COPD recordings were labelled was not recorded. The rebuilt models use per-cycle sound labels instead."

**7. Row-level security (IMRaD RQ3; plan, same sentence).**
- Current: "…can read only the cases a patient has sent to them, which row-level security on each record enforces."
- Proposed: "…can read only the cases a patient has sent to them, which row-level security on each record enforces. The classifier runs in the patient's browser, so holding a result until a practitioner has reviewed it is done by the interface, not by the server."

**8. The murmur interval (IMRaD Discussion; plan).**
- Current: "…the 95 percent interval (50.0 to 81.8 percent) still includes 80 percent."
- Proposed: "…the bootstrap 95 percent interval (50.0 to 81.8 percent) includes 80 percent, but the Wilson interval (50.3 to 79.8 percent) does not, and an exact test against 80 percent gives p = 0.042. Setting the threshold at the edge of the validation target made a shortfall likely. If 5 percent of patients examined had a murmur, about 55 percent of flags would be real."

## Should fix: important missing context

**9. Kappa and the "always say Healthy" baseline (C4 Table 2 note; IMRaD Table 7 note).**
- Proposed: "Plain accuracy is below the share of healthy cycles (52.8 percent ICBHI, 77.3 percent SPRSound) that a model answering Healthy every time would reach, which is why balanced accuracy is primary. Cohen's kappa for the fusion network in cross-validation was 0.18 (95% CI 0.13 to 0.24), slight agreement. Treated as a healthy-versus-abnormal screen, it caught 77 percent of abnormal cycles and passed 40 percent of healthy ones."

**10. The noise test (C4 RQ6; IMRaD RQ6).**
- Proposed: add: "Under added noise the network labelled almost every cycle Crackles (91.5 percent at 20 dB, 98.8 percent at 5 dB), so noise produces false crackle results rather than random ones. The noise was synthetic white Gaussian noise, the network tested was the single-branch MFCC network rather than the fusion network now in the application, and the signal-to-noise ratios tested have not been related to the ambient levels measured under Problem 1."

**11. Acceptance (C4 RQ7; IMRaD).**
- Current: "Across the twelve five-point Likert items, overall acceptance was 3.95, interpreted as Agree."
- Proposed: "Across the twelve five-point Likert items, the overall mean was 3.95, interpreted as Agree. The three behavioural-intention items returned no responses, so intention to use, which UTAUT treats as the measure of acceptance, was not measured; the 3.95 is the mean of its four determinants."

**12. 13 dB (C5 Conclusion 1; IMRaD Conclusion).**
- Proposed: "…it recorded in all three ambient settings tested. Its signal read about 13 dB higher than a conventional stethoscope's, but without a common reference or a recorded number of measurements, and one physician judged the conventional stethoscope clearer for lung sounds; whether Resondi records better than a conventional stethoscope remains unanswered." In the IMRaD, change "These capabilities are demonstrated" to "These capabilities are indicated".

**13. The 15 field recordings (abstract, C1, C3, C5).**
- Proposed: wherever "agreed with reference labels on 6 of 15" appears, use "agreed on 6 of 15 recordings with labels assigned by the researchers and confirmed, unblinded, by the study's consulting physicians". In C3, add: "The reference labels of the fifteen recordings were not kept linked to the stored audio files, so the rebuilt classifier could not be scored on them."

**14. What "Healthy" means (Table 1 notes in the IMRaD, C3 and the plan).**
- Proposed: "'Healthy' means that no crackle or wheeze was annotated in the cycle; 75 percent of these cycles come from patients with COPD. The model does not assess other abnormal findings, such as absent or bronchial breath sounds, rhonchi or stridor."

**15. The "removed" research questions (C1; IMRaD and plan, same sentence).**
- Proposed: change "were removed" to "were not tested", and add: "Signal strength relative to a conventional stethoscope is reported descriptively under Research Question 1."

**16. The noise hypothesis (C1 line 23; IMRaD and plan).**
- Proposed: "There is no significant difference in the classification performance of the single-branch MFCC CNN baseline between clean and noise-contaminated lung sound recordings." Add to the scope: "The deployed fusion network has not been tested under noise."

## Also update (not a paper)

**17. AI disclosure:** record the 19 Dec work. That covers the seven-reviewer review, the three checks, and the app change that removed the language model and stopped sending patient data. Record it in the papers-support disclosure as well as the copy in `Final Papers/`.

**18. `model-rebuild/results/accuracy-summary-lung-heart.md`:** "126 adults" should read "126 patients (49 under 18)", and add the app-normalisation figure for children.
