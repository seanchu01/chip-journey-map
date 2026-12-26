"""台灣大企業資料。營收：證交所／櫃買中心「每月營業收入彙總表」，2026 年 1 至 11 月累計，單位新台幣千元（今年, 去年同期）。
座標依公開地址估計，精度約 1 至 2 公里；執行本檔會檢查每個點是否落在地址所在的鄉鎮市區。
用法：python companies.py towns-10t.json counties-10t.json tw.json"""
import json, sys
import numpy as np
import relations
from shapely.geometry import shape, Polygon, MultiPolygon, Point
from shapely.ops import unary_union
S = "make design mat pack sys".split()
C = [
 ("台積電","TSMC","make","先進與成熟製程晶圓代工、先進封裝","Leading-edge and mature chips, advanced packaging",5047523834,3474050704,121.0125,24.774,"新竹科學園區",[
   ("晶圓二十廠（寶山）","Fab 20 (Baoshan)",121.0190,24.7600,"新竹縣寶山鄉"),("先進封測三廠（龍潭）","Backend Fab 3 (Longtan)",121.186,24.886,"桃園市龍潭區"),("先進封測六廠（竹南）","Backend Fab 6 (Zhunan)",120.908,24.705,"苗栗縣竹南鎮"),("晶圓十五廠（中科）","Fab 15 (Taichung)",120.617,24.213,"台中市大雅區"),("晶圓六、十四廠（南科）","Fabs 6 and 14 (Tainan)",120.273,23.113,"台南市善化區"),("晶圓十八廠（南科）","Fab 18 (Tainan)",120.258,23.118,"台南市安定區"),("晶圓二十二廠（楠梓）","Fab 22 (Kaohsiung)",120.303,22.713,"高雄市楠梓區")]),
 ("聯電","UMC","make","成熟製程晶圓代工","Mature-node foundry",254156783,218272475,121.005,24.7805,"新竹科學園區",[("12A 廠（南科）","Fab 12A (Tainan)",120.279,23.105,"台南市新市區")]),
 ("世界先進","Vanguard (VIS)","make","8 吋晶圓代工，電源與驅動晶片","8-inch foundry for power and driver chips",52491875,43661563,121.0085,24.7705,"新竹科學園區",[]),
 ("力積電","PSMC","make","晶圓代工、記憶體","Foundry and memory",68544358,42460931,121.0075,24.7785,"新竹科學園區",[]),
 ("南亞科","Nanya","make","DRAM 記憶體","DRAM memory",359089513,54569368,121.415,25.045,"新北市泰山區",[]),
 ("台灣美光","Micron Taiwan","make","DRAM 與 HBM 記憶體（美國公司）","DRAM and HBM memory (US-owned)",None,None,120.733,24.305,"台中市后里區",[("銅鑼廠（2026 年購入，尚未量產）","Tongluo (bought 2026, not yet in volume production)",120.785,24.460,"苗栗縣銅鑼鄉")]),
 ("穩懋","WIN Semi","make","砷化鎵晶圓代工，用於手機射頻","Gallium arsenide foundry for radio chips",19867149,15024075,121.383,25.044,"桃園市龜山區",[]),
 ("聯發科","MediaTek","design","手機與連網晶片、客製 AI 晶片","Phone, connectivity and custom AI chips",595921643,544699603,121.0150,24.7790,"新竹科學園區",[]),
 ("瑞昱","Realtek","design","網路與音訊晶片","Network and audio chips",137461890,114373497,121.0000,24.7760,"新竹科學園區",[]),
 ("聯詠","Novatek","design","螢幕驅動晶片","Display driver chips",102460735,93343422,121.0030,24.7735,"新竹科學園區",[]),
 ("環球晶","GlobalWafers","mat","矽晶圓","Silicon wafers",53869366,55092125,121.0020,24.7830,"新竹科學園區",[]),
 ("台勝科","Formosa Sumco","mat","8 吋與 12 吋矽晶圓","8- and 12-inch silicon wafers",13704830,11213710,120.235,23.785,"雲林縣麥寮鄉",[]),
 ("合晶","Wafer Works","mat","矽晶圓","Silicon wafers",10303172,9012644,121.193,24.880,"桃園市龍潭區",[]),
 ("默克（高雄）","Merck Kaohsiung","mat","薄膜材料、特殊氣體（德國公司）","Thin-film materials and specialty gases (German-owned)",None,None,120.262,22.845,"高雄市路竹區",[]),
 ("ASML 台灣","ASML Taiwan","mat","機台翻修、電子束檢測設備製造（荷蘭公司）","Tool refurbishment and e-beam inspection systems (Dutch-owned)",None,None,121.360,25.075,"新北市林口區",[("台南據點","Tainan site",120.292,23.100,"台南市新市區")]),
 ("日月光投控","ASE Holding","pack","封裝與測試","Packaging and testing",792531698,586523163,120.306,22.722,"高雄市楠梓區",[("矽品（台中）","SPIL (Taichung)",120.704,24.212,"台中市潭子區"),("矽品（二林）","SPIL (Erlin)",120.410,23.915,"彰化縣二林鎮"),("矽品（虎尾）","SPIL (Huwei)",120.430,23.715,"雲林縣虎尾鎮")]),
 ("力成","Powertech","pack","記憶體封裝與測試","Memory packaging and testing",87689053,67632791,121.020,24.870,"新竹縣湖口鄉",[]),
 ("京元電子","KYEC","pack","晶片測試，含 AI 晶片","Chip testing, including AI chips",42372311,31679282,120.990,24.806,"新竹市東區",[]),
 ("欣興","Unimicron","pack","IC 載板、電路板","Chip substrates and circuit boards",171723613,119418510,121.345,24.995,"桃園市龜山區",[]),
 ("南電","Nan Ya PCB","pack","IC 載板","Chip substrates",54107586,36249176,121.290,25.040,"桃園市蘆竹區",[]),
 ("景碩","Kinsus","pack","IC 載板","Chip substrates",48980578,35662263,121.090,24.970,"桃園市新屋區",[]),
 ("鴻海","Foxconn","sys","AI 伺服器、手機組裝","AI servers and phone assembly",10235889261,7236949256,121.445,24.970,"新北市土城區",[]),
 ("緯創","Wistron","sys","AI 伺服器、電腦","AI servers and computers",3854317351,1931267819,121.025,24.825,"新竹縣竹北市",[]),
 ("廣達","Quanta","sys","AI 伺服器、筆電","AI servers and laptops",3684852410,1851194627,121.375,25.052,"桃園市龜山區",[]),
 ("台達電","Delta","sys","電源與散熱","Power supplies and cooling",686292654,501199023,121.578,25.075,"台北市內湖區",[]),
]
def geo(path, key):
    T = json.load(open(path)); s, tr = T["transform"]["scale"], T["transform"]["translate"]
    A = [np.cumsum(np.array(a), 0)*s+tr for a in T["arcs"]]
    ring = lambda ids: np.vstack([A[i] if i >= 0 else A[~i][::-1] for i in ids])
    for g in T["objects"][key]["geometries"]:
        P = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]
        yield g["properties"], unary_union([Polygon(ring(p[0]), [ring(h) for h in p[1:]]).buffer(0) for p in P])
if __name__ == "__main__":
    towns = [(p["COUNTYNAME"].replace("臺","台")+p["TOWNNAME"], g) for p, g in geo(sys.argv[1], "towns")]
    bad = 0
    def chk(n, x, y, want):
        global bad
        got = [t for t, g in towns if g.contains(Point(x, y))]
        ok = ["新竹市東區", "新竹縣寶山鄉"] if want == "新竹科學園區" else [want]  # 竹科跨兩個行政區
        if len(got) != 1 or got[0] not in ok:
            bad += 1; w = next((g for t, g in towns if t == want), None)
            print("不符", n, "應在", want, "實際", got, "該區代表點", w and [round(v,3) for v in w.representative_point().coords[0]], w and [round(v,3) for v in w.bounds])
    out = []
    for z, e, st, pz, pe, r, r0, x, y, t, sites in C:
        chk(z, x, y, t); [chk(z+q[0], q[2], q[3], q[4]) for q in sites]
        out.append(dict(z=z, e=e, s=S.index(st), pz=pz, pe=pe, r=r and round(r/1e5), g=r and round((r/r0-1)*100), x=x, y=y, t=t, q=[q[:4]+(q[4],) for q in sites]))
    mil = lambda la: np.degrees(1.25*np.log(np.tan(np.pi/4+0.4*np.radians(la))))
    land, lab = [], []
    for p, g in geo(sys.argv[2], "counties"):
        big = max(g.geoms, key=lambda q: q.area) if isinstance(g, MultiPolygon) else g
        c0 = big.representative_point()
        if 119.4 < c0.x < 122.2 and c0.y < 25.8: lab.append([p["COUNTYNAME"].replace("臺","台"), p["COUNTYENG"].replace(" County","").replace(" City",""), round(c0.x,3), round(c0.y,3)])
        for poly in (g.geoms if isinstance(g, MultiPolygon) else [g]):
            if poly.area < 2e-4 or poly.centroid.y > 25.8 or poly.centroid.x < 119 or poly.centroid.x>122.2: continue
            c = np.array(poly.simplify(.0012).exterior.coords); land.append(np.round(np.column_stack([c[:,0], -mil(c[:,1])])*1000).astype(int).ravel().tolist())
    json.dump(dict(**relations.build([c['z'] for c in out]), co=out, land=land, lab=lab), open(sys.argv[3], "w"), ensure_ascii=False, separators=(",", ":"))
    print(len(out), "家；不符", bad, "；邊界", len(land), "段")
