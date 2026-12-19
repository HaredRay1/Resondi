"""Re-score the saved heart models without test patients whose CirCor twin ID sits in train/validation."""
import csv, json, os, sys
import numpy as np
S = r"C:/Users/Hared/Downloads/Resondi/model-rebuild/scripts"
sys.path.insert(0, S)
import heart_murmur as HM
from heart_data import WORK
from scipy.stats import binomtest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ci import pc

rows = list(csv.DictReader(open(r"C:/Users/Hared/Downloads/circor/training_data.csv", encoding="utf-8")))
part = json.load(open(os.path.join(WORK, "split.json")))["part"]
leak = set()
for r in rows:
    a, b = r["Patient ID"], r["Additional ID"].strip()
    if b and b != "nan" and a in part and b in part and part[a] != part[b]:
        for x, y in ((a, b), (b, a)):
            if part[x] == "test":
                leak.add(x)
print("test patients with twin elsewhere:", len(leak), sorted(leak))

# --- murmur
import torch
d = HM.load()
models = []
for s in HM.SEEDS:
    m = HM.build(); m.load_state_dict(torch.load(os.path.join(WORK, f"mur_s{s}.pt"))); m.eval(); models.append(m)
va = np.where(d["part"] == "validation")[0]; te = np.where(d["part"] == "test")[0]
vp, vs, vl = HM.patient_scores(d, va, HM.rec_scores(models, d["F"][va]))
k = vl != "Unknown"; vy = (vl[k] == "Present").astype(int); vsk = vs[k]
thr = next(t for t in sorted(set(vsk), reverse=True) if ((vsk >= t) & (vy == 1)).sum() / vy.sum() >= HM.TARGET_SENS)
tp_, ts, tl = HM.patient_scores(d, te, HM.rec_scores(models, d["F"][te]))
tp_ = np.array(tp_)
out = {"threshold": float(thr), "excluded_test_patients": sorted(leak)}
for name, keep in (("all", np.ones(len(tp_), bool)), ("without_twins", ~np.isin(tp_, sorted(leak)))):
    k = (tl != "Unknown") & keep
    y = (tl[k] == "Present").astype(int); s = ts[k]
    m = HM.metrics(y, s, thr)
    pos, neg = int(y.sum()), int((y == 0).sum())
    m["n_present"], m["n_absent"] = pos, neg
    m["sens_wilson"] = list(pc(m["tp"], pos, method="wilson")); m["sens_exact"] = list(pc(m["tp"], pos, method="beta"))
    m["spec_wilson"] = list(pc(m["tn"], neg, method="wilson"))
    m["p_vs_80_exact_lower"] = binomtest(m["tp"], pos, 0.8, alternative="less").pvalue
    for prev in (0.05, 0.02):
        se, sp = m["sensitivity"], m["specificity"]
        m[f"ppv_at_{prev}"] = se * prev / (se * prev + (1 - sp) * (1 - prev))
    out[name] = m
# --- heart rate (rows saved by heart_seg.report)
z = np.load(os.path.join(WORK, "seg_test_rows.npz"), allow_pickle=True)
ref, est, pat = z["ref"], z["est"], z["patient"].astype(str)
for name, keep in (("all", np.ones(len(pat), bool)), ("without_twins", ~np.isin(pat, sorted(leak)))):
    e = np.abs(est[keep] - ref[keep]); e = e[~np.isnan(e)]
    out[name]["hr_mae_bpm"] = float(e.mean()); out[name]["hr_recordings"] = int(keep.sum()); out[name]["hr_patients"] = int(len(set(pat[keep])))
json.dump(out, open(os.path.join(os.path.dirname(__file__), "heart_twins.json"), "w"), indent=1, default=float)
for name in ("all", "without_twins"):
    m = out[name]
    print(f"{name}: murmur sens {m['tp']}/{m['n_present']} = {100*m['sensitivity']:.1f}% (Wilson {100*m['sens_wilson'][0]:.1f}-{100*m['sens_wilson'][1]:.1f}; exact {100*m['sens_exact'][0]:.1f}-{100*m['sens_exact'][1]:.1f}; p vs 80% {m['p_vs_80_exact_lower']:.3f}), "
          f"spec {m['tn']}/{m['n_absent']} = {100*m['specificity']:.1f}% (Wilson {100*m['spec_wilson'][0]:.1f}-{100*m['spec_wilson'][1]:.1f}), kappa {m['kappa']:.3f}, AUROC {m['auroc']:.3f}, "
          f"PPV {100*m['ppv']:.1f}% (5% prev {100*m['ppv_at_0.05']:.1f}%, 2% {100*m['ppv_at_0.02']:.1f}%); HR MAE {m['hr_mae_bpm']:.2f} BPM on {m['hr_recordings']} rec / {m['hr_patients']} pts")
