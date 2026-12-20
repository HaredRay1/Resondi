import json,sys,collections,glob
res=[r for f in glob.glob(sys.argv[1]+"/result_*.json") for r in json.load(open(f,encoding="utf-8"))]
tot=collections.Counter(); ex=collections.defaultdict(list)
for r in res:
    for a in r["axe"]:
        tot[(a["id"],a["impact"])]+=a["n"]
        for e in a["ex"]: ex[a["id"]].append((r["path"],r["v"],e["t"][:110],e["s"]))
print("pages",len(res),"script errors",[(r["path"],r["errs"][:1]) for r in res if r["errs"]][:8])
for k,n in tot.most_common(): print(n,k)
print("overflow",[(r["path"],r["v"],r["info"]["over"]) for r in res if r["info"].get("over",0)>0])
ph=[r for r in res if r["v"]=="phone"]
print("different titles",len({r["info"].get("title") for r in res}),"| text under 12px (phone)",sum(r["info"].get("small",0) for r in ph),"| fields that zoom on iPhone",sum(r["info"].get("zoom",0) for r in ph))
print("landed elsewhere",{r["path"]:r["info"].get("url") for r in res if r["info"].get("url")!=r["path"].split("?")[0]})
for p in("/welcome","/patient","/patient/history"):
    r=([x for x in ph if x["path"]==p] or [dict(seen=[])])[0]; print(p,"kB",round(sum(n for _,n in r["seen"])/1024),"font stylesheets",len([s for s,n in r["seen"] if "fonts.googleapis" in s]))
if len(sys.argv)>2:
    for k in ex:
        print("==",k)
        seen=set()
        for p,v,t,s in ex[k]:
            key=(t,s[:70])
            if key in seen: continue
            seen.add(key); print("  ",p,v,"|",t,"|",s[:130])
            if len(seen)>int(sys.argv[2]): break
