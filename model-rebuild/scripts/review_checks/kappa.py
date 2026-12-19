import csv, numpy as np, json, os
R = list(csv.DictReader(open(r"C:/Users/Hared/Downloads/Resondi/model-rebuild/results/stats/jamovi_cv_cycles.csv")))
L = ["Crackles", "Healthy", "Wheezing", "Wheezing with Crackles"]
t = np.array([L.index(r["true_label"]) for r in R]); pats = np.array([r["patient"] for r in R])
def stats(p, t):
    cm = np.zeros((4, 4)); np.add.at(cm, (t, p), 1); n = cm.sum()
    po = np.trace(cm) / n; pe = (cm.sum(0) * cm.sum(1)).sum() / n**2
    bal = np.mean(np.diag(cm) / cm.sum(1))
    ab_t, ab_p = t != 1, p != 1
    sens = (ab_t & ab_p).sum() / ab_t.sum(); spec = (~ab_t & ~ab_p).sum() / (~ab_t).sum()
    ppv = (ab_t & ab_p).sum() / ab_p.sum(); npv = (~ab_t & ~ab_p).sum() / (~ab_p).sum()
    return dict(acc=po, kappa=(po - pe) / (1 - pe), bal=bal, sens=sens, spec=spec, ppv=ppv, npv=npv)
out = {"majority_healthy_share": float((t == 1).mean())}
rng = np.random.default_rng(1); up = np.unique(pats); idx = {p: np.where(pats == p)[0] for p in up}
for m in ("fusion", "mfcc"):
    p = np.array([L.index(r[f"pred_{m}"]) for r in R]); s = stats(p, t)
    ks = []
    for _ in range(2000):
        b = np.concatenate([idx[x] for x in rng.choice(up, len(up))]); ks.append(stats(p[b], t[b])["kappa"])
    s["kappa_ci"] = [float(np.percentile(ks, 2.5)), float(np.percentile(ks, 97.5))]
    out[m] = s
    print(m, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in s.items()})
print("always-Healthy plain accuracy:", round(out["majority_healthy_share"], 3))
json.dump(out, open("kappa.json", "w"), indent=1, default=float)
