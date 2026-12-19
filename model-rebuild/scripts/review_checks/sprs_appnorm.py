"""Score SPRSound test children with the app's normalisation (ICBHI statistics, source 0) vs the papers' (source 1)."""
import os, sys, json
import numpy as np
S = r"C:/Users/Hared/Downloads/Resondi/model-rebuild/scripts"
sys.path.insert(0, os.path.join(S, "..")); sys.path.insert(0, S)
import fusion as Fu
import test_saved as TS
Fu.BANDLIMIT = True
raw = np.load(os.path.join(Fu.EXP, "raw_sprs_test.npz"))
out = {}
for g in (1, 0):
    P = {s: TS.probs("fdc3", s, "sprs_test", g) for s in (11, 22, 33)}
    for tag, p in (("seed33", P[33]), ("ensemble3", np.mean([P[11], P[22], P[33]], 0))):
        r = Fu.score(p, raw["y"], raw["cycle"])["cycle"]
        out[f"g{g}_{tag}"] = {"balanced": r["balanced_accuracy"], "per_class": {c["label"]: c["recall"] for c in r["per_class"]}}
        print(f"norm source {g} ({'SPRSound stats, as in papers' if g else 'ICBHI stats, as in app'}) {tag}: balanced {100*r['balanced_accuracy']:.1f}%  " +
              "  ".join(f"{c['label'][:10]}={100*c['recall']:.0f}" for c in r["per_class"]), flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sprs_appnorm.json"), "w"), indent=1)
