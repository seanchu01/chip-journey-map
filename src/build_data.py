"""產生動畫地圖的資料。用法：python build_data.py flows.csv(.gz) countries-110m.json data.json"""
import sys, json
import numpy as np, pandas as pd
flows, topo, out = sys.argv[1:4]
d = pd.read_csv(flows, dtype={"k": str})
EA = ["TWN","CHN","HKG","KOR","JPN","SGP","MYS","VNM","PHL","THA"]
IC = ["854231","854232","854233","854239","854290"]
ST = [["250610"],["280461"],["381800"],["370790"],["848610","848620","848640","848690"],IC]
def pack(g, n=15, vals=1e6, dec=3):
    t = g.v.sum(); f = g.groupby(["i","j"]).v.sum().sort_values(ascending=False).head(n)
    return dict(t=round(t/vals, dec), f=[[a, b, round(v/vals, dec)] for (a, b), v in f.items()],
                e=round(g[g.i.isin(EA) & g.j.isin(EA)].v.sum()/t*100, 1),
                w=round(g[(g.i == "TWN") | (g.j == "TWN")].v.sum()/t*100, 1))
o = dict(st=[pack(d[(d.t == 2024) & d.k.isin(c)]) for c in ST], ic={}, ru={})
for y in range(2017, 2025):
    g = d[(d.t == y) & d.k.isin(IC)]; o["ic"][y] = pack(g)
    r = g[g.j == "RUS"]; p = pack(r, 10, 1e3, 1); p["h"] = round(r[r.i.isin(["CHN","HKG"])].v.sum()/r.v.sum()*100, 1); o["ru"][y] = p
T = json.load(open(topo)); s, tr = T["transform"]["scale"], T["transform"]["translate"]
arcs = [np.cumsum(np.array(a), 0)*s+tr for a in T["arcs"]]
mil = lambda la: np.degrees(1.25*np.log(np.tan(np.pi/4+0.4*np.radians(np.clip(la, -85, 85)))))
land = []
for g in T["objects"]["countries"]["geometries"]:
    if str(g.get("id")) == "010": continue
    for poly in ([g["arcs"]] if g["type"] == "Polygon" else g["arcs"]):
        r = np.vstack([arcs[i] if i >= 0 else arcs[~i][::-1] for i in poly[0]])
        x = np.unwrap(r[:, 0], period=360)
        land.append(np.round(np.column_stack([x, -mil(r[:, 1])])*10).astype(int).ravel().tolist())
o["land"] = land                                    # 米勒投影座標 ×10，y 向下
json.dump(o, open(out, "w"), separators=(",", ":"))
for k in ("ic", "ru"):
    for y, p in o[k].items(): print(k, y, p["t"], "EA", p["e"], "TW", p["w"], "HK+CN", p.get("h"), p["f"][:3])
print([ (p["t"], p["e"], p["w"]) for p in o["st"]]); print(sorted({c for p in o["st"]+list(o["ic"].values())+list(o["ru"].values()) for f in p["f"] for c in f[:2]}))
