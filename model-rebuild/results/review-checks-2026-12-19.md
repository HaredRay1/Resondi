# Checks after the expert review (19 Dec 2026)

These three checks answer points raised in `papers-support/Resondi-Expert-Review-2026-12-19.md`. Each one first reproduces the published figure exactly, so it is scoring the same models in the same way. No model was retrained.

Scripts are in `scripts/review_checks/` and results in `results/review-check-*.json`.

## 1. Heart models without the CirCor "twin" patients

CirCor gives children who attended both collection campaigns a second ID. The split did not group the two IDs. There are 70 pairs, 37 of which were split across partitions, so 18 of the 189 test patients have their twin in train or validation.

| | All test patients (published) | Without the 18 |
|---|---|---|
| Murmur sensitivity | 24/36 = 66.7% (Wilson 50.3–79.8; exact 49.0–81.4) | 21/31 = 67.7% (Wilson 50.1–81.4) |
| Exact test against the 80% target (one-sided) | p = 0.042 | p = 0.075 |
| Specificity | 135/139 = 97.1% (Wilson 92.8–98.9) | 123/127 = 96.9% |
| Cohen's kappa / AUROC | 0.695 / 0.959 | 0.697 / 0.953 |
| PPV at the test prevalence (20.6%) | 85.7% | 84.0% |
| PPV if 5% / 2% of patients have a murmur | 54.9% / 32.1% | 53.1% / 30.5% |
| Heart-rate mean absolute error | 3.01 BPM (631 recordings, 189 patients) | 3.13 BPM (573 recordings, 171 patients) |

**Conclusion:** the overlap did not inflate the heart results. The method sentence "no patient's recordings fell on more than one side" is still inaccurate and should be corrected.

The Wilson interval for the published sensitivity (50.3–79.8) excludes 80%, while the papers say the interval "still includes 80 percent". That holds only for the bootstrap interval (50.0–81.8).

## 2. Children's result scored the way the app does it

The papers score SPRSound test children with SPRSound's own normalisation statistics (source 1). The app's ONNX model has ICBHI's statistics built in (source 0), so it cannot know a recording comes from a child.

| Model | Normalisation | Balanced accuracy | Crackles | Healthy | Wheezing | Wheezing with crackles |
|---|---|---|---|---|---|---|
| fdc3 seed 33 (papers' primary) | SPRSound (papers) | 57.2% | 53% | 70% | 55% | 51% |
| 3-seed ensemble (the app's model) | SPRSound (papers) | 56.3% | 55% | 69% | 52% | 49% |
| fdc3 seed 33 | ICBHI (app) | 40.4% | 54% | **4%** | 43% | 60% |
| **3-seed ensemble (the app's model)** | **ICBHI (app)** | **36.7%** | 37% | **3%** | 42% | 64% |

**Conclusion:** the 56–57% figure does not describe what the app does. Scored the app's way, the app's model reaches 36.7% balanced accuracy on held-out children. It calls only **3% of healthy children's breathing events Healthy**, flagging almost every healthy child as abnormal. The papers' "children 56 percent" needs a qualifier, and the app should not be used on children.

## 3. Kappa, the majority baseline and the screening view (5-fold cross-validation, all 126 ICBHI patients, 6,898 cycles)

| | Fusion (deployed design) | MFCC comparator |
|---|---|---|
| Plain accuracy | 43.0% | 36.6% |
| Plain accuracy of always answering Healthy | 52.8% | 52.8% |
| Balanced accuracy | 40.0% | 34.0% |
| Cohen's kappa (patient bootstrap 95% CI) | **0.185 (0.130–0.235)**, slight | 0.122 (0.075–0.168) |
| Abnormal vs Healthy: sensitivity | 77.2% | 77.9% |
| Abnormal vs Healthy: specificity | 40.1% | 32.9% |
| PPV / NPV | 53.5% / 66.3% | 50.9% / 62.4% |
