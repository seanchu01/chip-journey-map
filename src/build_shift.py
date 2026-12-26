"""產生「2025 來源大搬家」畫面的資料。用法：python build_shift.py <試算資料夾> shift.json
年資料：中國申報的 HS 8542 進口，依原產地。2024 年用 UN Comtrade，2025 年用中國海關總署逐月資料加總。月資料：逐月_四國.csv（2024 年 UN Comtrade；2025 年中國海關總署）。單位十億美元（月資料為億美元）。
「製造為主／封裝為主」是依產業概況分的，不是官方分類。"""
import sys, json, csv, pathlib, collections
H = pathlib.Path(sys.argv[1])
P = {704:"VNM",458:"MYS",608:"PHL",188:"CRI",764:"THA",484:"MEX"}
W = {842:"USA",392:"JPN",376:"ISR",372:"IRL",276:"DEU",251:"FRA",380:"ITA"}
CN = {"VNM":"越南","MYS":"马来西亚","PHL":"菲律宾","CRI":"哥斯达黎加","THA":"泰国","MEX":"墨西哥","USA":"美国","JPN":"日本","ISR":"以色列","IRL":"爱尔兰","DEU":"德国","FRA":"法国","ITA":"意大利"}
customs = collections.defaultdict(float)
for r in csv.DictReader(open(H/"raw"/"中國海關"/"8542進口_2025_原始.csv", encoding="gb18030")):
    v = float(r["美元"].replace(",", ""))/1e9
    customs[0] += v; customs[r["贸易伙伴名称"]] += v
g = lambda n, y: json.load(open(H/"raw"/f"{n}_{y}.json"))["data"]
o = dict(pk=list(P.values()), y=[])
for y in (2024, 2025):
    m = {r["partnerCode"]: r["primaryValue"]/1e9 for r in g("cnall", y)}
    if y == 2025: m = {0: customs[0], **{c: customs[CN[z]] for c, z in {**P, **W}.items()}}
    us = {r["reporterCode"]: r["primaryValue"]/1e9 for r in g("tocn", y)}[842]
    o["y"].append(dict(t=round(m[0], 4), us=round(us, 4), f=sorted([[z, "CHN", round(m[c], 5)] for c, z in {**P, **W}.items()], key=lambda f: -f[2])))
r = list(csv.DictReader(open(H/"逐月_四國.csv", encoding="utf-8-sig")))
o["m"] = [[float(q[k]) for q in r] for k in ("美國", "馬來西亞")]
json.dump(o, open(sys.argv[2], "w"), separators=(",", ":"))
a, b = ({f[0]: f[2] for f in q["f"]} for q in o["y"])
print({k: f"{b[k]/a[k]-1:+.0%}" for k in a}, [q["t"] for q in o["y"]], [q["us"] for q in o["y"]], f'{b["USA"]/a["USA"]:.2f}', len(o["m"][0]))
