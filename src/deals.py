"""單筆交易公告：台灣公開資訊觀測站的設備取得公告、韓國 DART 的供貨合約公告。
每組買賣方只留金額最大的一則，n 是那組買賣方 2026 年查到的公告則數。只列單筆，不加總：同一筆可能出現在兩邊的累計期間裡。
deals_tw.txt、deals_kr.txt 的數字都從公告原文讀出。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
FX = dict(TWD=31.9926, KRW=1416.15, USD=1.0)  # 與 world.py 相同，只用來排順序
# 公告裡出現、relations.O 沒有的公司
X = dict(yx=("亞翔工程","L&K Engineering"), limk=("LIMK Engineering（亞翔集團）","LIMK Engineering (L&K group)"), lk=("L&K Engineering（亞翔子公司）","L&K Engineering Pte (L&K subsidiary)"), zl=("兆聯實業","Mega Union Technology"),
 honp=("鴻勁精密","Hon. Precision"), shib=("芝浦機械電子","Shibaura Mechatronics"), veeco=("Veeco","Veeco"), tazmo=("Tazmo","Tazmo"), suss=("SUSS MicroTec","SUSS MicroTec"), mic=("帆宣","Marketech"), semigear=("SemiGear","SemiGear"),
 ableprint=("印能科技","AblePrint"), pskh=("PSK Holdings","PSK Holdings"), csun=("志聖","C Sun"), gpt=("弘塑","Grand Process Technology"), mirle=("盟立自動化","Mirle Automation"), camtek=("Camtek","Camtek"), allring=("萬潤","All Ring Tech"), onto=("Onto Innovation","Onto Innovation"),
 ks=("庫力索法","Kulicke & Soffa"), ter=("泰瑞達","Teradyne"), muratam=("村田機械","Murata Machinery"), ebara=("荏原製作所","Ebara"), ulvac=("愛發科","ULVAC"), towa=("TOWA","TOWA"), nexx=("ASMPT NEXX","ASMPT NEXX"), toray=("東麗工程","Toray Engineering"), wintake=("Wintake International","Wintake International"),
 nikko=("Nikko-Materials","Nikko-Materials"), nidec=("尼得科精密檢測","Nidec Advance Technology"), jeol=("日本電子","JEOL"), bloom=("Bloom Energy","Bloom Energy"),
 semco=("三星電機","Samsung Electro-Mechanics"), tes=("TES","TES"), dit=("DIT","DIT"), yc=("YC","YC Corporation"), di=("DI","DI Corporation"), unitest=("UniTest","UniTest"), kctech=("KCTech","KCTech"), exicon=("Exicon","Exicon"), neosem=("Neosem","Neosem"), techwing=("Techwing","Techwing"),
 nextin=("Nextin","Nextin"), auros=("Auros Technology","Auros Technology"), sti=("STI","STI"), yest=("YEST","YEST"), shinsung=("Shinsung E&G","Shinsung E&G"), protec=("Protec","Protec"), pemtron=("Pemtron","Pemtron"), qualitas=("Qualitas Semiconductor","Qualitas Semiconductor"))
SUB = {"福雷電子":"ASE Test Taiwan","矽品":"SPIL","日月光半導體":"ASE Inc.","ASE Singapore":"ASE Singapore","MEMC LLC":"MEMC LLC","鄭州合晶":"Zhengzhou WaferWorks","AeternZ":"AeternZ","亞灣超算":"亞灣超算","QMN":"Quanta Manufacturing Nashville"}
IT = {"":("機器設備","Machinery"),"f":("廠務設備","Factory facility systems"),"t":("測試設備","Test equipment"),"p":("封裝設備","Packaging equipment"),"c":("算力叢集及相關設備","Computing cluster and related equipment"),"u":("燃料電池微電網系統","Fuel cell microgrid")}
CODE = {"聯電":2303,"日月光投控":3711,"力積電":6770,"南亞科":2408,"環球晶":6488,"合晶":6182,"力成":6239,"京元電子":2449,"欣興":3037,"景碩":3189,"winb":2344,"mxic":2337,"穩懋":3105,"鴻海":2317,"廣達":2382,"chipm":8150}
def iso(s): y,m,d=s.split("/"); return f"{int(y)+1911}-{int(m):02d}-{int(d):02d}"
def rows(f): return [l.rstrip("\n").split("|") for l in open(os.path.join(HERE,f),encoding="utf-8") if l.strip() and l[0]!="#"]
def load():
    o=[]
    for r in rows("deals_tw.txt"):
        b,sub,s,n,d,sn,a,z,c,v=r[:10]; it=IT[r[10] if len(r)>10 else ""]
        o.append((b,s,it[0]+(f"（子公司{sub}採購）" if sub else ""),it[1]+(f" (bought by {SUB[sub]})" if sub else ""),iso(d),iso(a),iso(z),c,float(v),int(n),
          f"公開資訊觀測站，代號 {CODE[b]}，{d} 第 {sn} 則",f"Taiwan MOPS, code {CODE[b]}, {iso(d)}, item {sn}","https://mops.twse.com.tw/mops/#/web/t05st01"))
    # 買方|賣方|則數|公告日|開始|結束|韓元|品項中|品項英|受理號
    if os.path.exists(os.path.join(HERE,"deals_kr.txt")):
        for b,s,n,d,a,z,v,iz,ie,no in rows("deals_kr.txt"):
            o.append((b,s,iz,ie,d,a,z,"KRW",float(v),int(n),f"韓國 DART，{d}，受理號 {no}",f"Korea DART, {d}, receipt no. {no}","https://dart.fss.or.kr/dsaf001/main.do?rcpNo="+no))
    assert len({q[:2] for q in o})==len(o); return o
def build(ref): return [[ref(b),ref(s),iz,ie,d,a,z,c,round(v/1e9,4),round(v/FX[c]/1e6,1),n,sz,se,u] for b,s,iz,ie,d,a,z,c,v,n,sz,se,u in sorted(load(),key=lambda q:-q[8]/FX[q[7]])]
