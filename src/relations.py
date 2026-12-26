"""公司之間的供應關係。每筆：(賣方, 買方, 品項中文, 品項英文, 來源代號)。只收得到具名公開來源的關係，查不到的不推測。
來源等級 o＝當事公司自己的文件、公告或名單；r＝媒體或研究文章報導，當事公司未必證實。"""
KRW = (1486.0132+1403.2186+1359.2090)/3
JPY = (162.3295+158.8476+156.4171)/3  # 每 1 美元，聯準會 G.5，2026 年 7 到 9 月平均，和 world.py 相同
SRC = {  # 代號: (等級, 年份, 中文名稱, 英文名稱, 網址)
 "nv10k": ("o","2026","輝達年報（10-K，2026 會計年度）","NVIDIA 10-K, fiscal 2026","https://sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm"),
 "nvnov": ("o","2026","輝達擴大供應鏈合作公告（2026 年 11 月）","NVIDIA supply chain announcement, November 2026","https://www.techpowerup.com/354985/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout"),
 "nv800": ("o","2025","輝達 800V 電源架構合作名單","NVIDIA 800 V power partner list","https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/"),
 "amd": ("o","2026","AMD 年報（10-K，2025 會計年度）","AMD 10-K, fiscal 2025","https://www.sec.gov/Archives/edgar/data/0000002488/000000248826000018/amd-20251227.htm"),
 "qcom": ("o","2026","高通年報（10-K，2026 會計年度）","Qualcomm 10-K, fiscal 2026","https://s204.q4cdn.com/645488518/files/content_files/QCOM-09-27-26-10-K_Final-v2-IR.pdf"),
 "dell": ("o","2025","戴爾供應商名單（2025 年 12 月）","Dell public supplier list, December 2025","https://www.delltechnologies.com/asset/it-it/solutions/business-solutions/briefs-summaries/dell-public-supplier-list.pdf"),
 "aapl": ("o","2023","蘋果供應商名單（2023 會計年度）","Apple supplier list, fiscal 2023","https://s203.q4cdn.com/367071867/files/doc_downloads/2024/04/Apple-Supplier-List.pdf"),
 "tsm25": ("o","2025","台積電 2025 年優良供應商名單","TSMC supplier awards 2025","https://pr.tsmc.com/chinese/news/3274"),
 "tsm26": ("r","2026","台積電 2026 年優良供應商名單（104 整理）","TSMC supplier awards 2026, compiled by 104","https://blog.104.com.tw/tsmc-2026-excellent-supplier-awards-35/"),
 "ase25": ("o","2026","日月光投控 2025 年供應商獎名單","ASE supplier awards 2025","https://uanalyze.com.tw/articles/9936551236"),
 "mtk2n": ("o","2025","聯發科 2 奈米晶片新聞稿","MediaTek 2 nm press release","https://www.mediatek.com/press-room/mediatek-develops-chip-utilizing-tsmcs-2nm-process-achieving-milestones-in-performance-andpower-efficiency"),
 "ifx": ("o","2023","英飛凌與聯電長約新聞稿","Infineon and UMC press release","https://www.businesswire.com/news/home/20230306005902/en"),
 "gwmu": ("o","2026","美光與環球晶十年供應協議（數位時代報導美光公告）","Micron and GlobalWafers supply plan, via Business Next","https://www.bnext.com.tw/article/91475/micron-globalwafers-texas-10-year-supply-deal"),
 "gwgf": ("o","2021","格羅方德與環球晶供應協議（密蘇里州政府公告）","GlobalFoundries and GlobalWafers agreement, State of Missouri","https://ded.mo.gov/press-room/globalfoundries-and-globalwafers-partnering-expand-semiconductor-wafer-supply"),
 "psmu": ("o","2026","力積電與美光銅鑼廠交易（聯合新聞網報導雙方公告）","PSMC and Micron Tongluo deal, via UDN","https://udn.com/news/story/7240/9382157"),
 "ptimu": ("o","2019","美光季報（10-Q，2019 年 11 月）","Micron 10-Q, November 2019","https://www.sec.gov/Archives/edgar/data/723125/000072312519000174/mu-20191128.htm"),
 "asml": ("o","2026","ASML 2025 年報","ASML annual report 2025","https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf"),
 "ptiamd": ("r","2026","Taipei Times：力成面板級封裝","Taipei Times on Powertech panel-level packaging","https://www.taipeitimes.com/News/biz/archives/2026/10/28/2003866719"),
 "tpu": ("r","2026","聯合新聞網：Google TPU 供應鏈","UDN on the Google TPU supply chain","https://udn.com/news/story/6851/9599746"),
 "umcs": ("r","2025","聯合新聞網：聯電與三星驅動晶片","UDN on UMC and Samsung display chips","https://udn.com/news/story/7240/8940561"),
 "rtk": ("r","—","優分析：瑞昱","UAnalyze on Realtek","https://uanalyze.com.tw/articles/527036742"),
 "nvt": ("r","2024","科技新報：聯詠進入 iPhone 供應鏈","TechNews on Novatek and iPhone","https://technews.tw/?p=1246211"),
 "mtkp": ("r","2026","聯合新聞網：聯發科手機晶片","UDN on MediaTek phone chips","https://udn.com/news/story/7253/9268207"),
 "ky": ("r","2026","科技新報：京元電 AI 測試需求","TechNews on KYEC AI testing","https://technews.tw/?p=1646380"),
 "visq": ("r","—","工商時報：世界先進轉單","Commercial Times on VIS orders","https://ctee.com.tw/news/tech/793954.html"),
 "vist": ("r","2026","旺得富：世界先進與台積電","Wantrich on VIS and TSMC","https://wantrich.chinatimes.com/news/20260924900378-420101"),
 "nany": ("r","2026","聯合新聞網：南亞科供貨輝達（公司未點名）","UDN on Nanya and NVIDIA (not confirmed by Nanya)","https://udn.com/news/story/7240/9518061"),
 "fst": ("r","—","理財周刊：台勝科","Money Weekly on Formosa Sumco","https://www.moneyweekly.com.tw/ArticleData/Info/Article/204031"),
 "wwx": ("r","2024","工商時報：合晶","Commercial Times on Wafer Works","https://www.ctee.com.tw/news/20241107700612-431202"),
 "win": ("r","2020","科技新報：穩懋與 iPhone 供應鏈","TechNews on WIN Semi","https://technews.tw/2020/07/17/iphone-new-gaas-supply-chain-win-semiconductor-benefits-more/"),
 "psap": ("r","2026","科技新報：力積電與愛普","TechNews on PSMC and AP Memory","https://technews.tw/?p=1561424"),
 "abf": ("r","2026","Tom's Hardware：ABF 載板供應","Tom's Hardware on ABF substrates","https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator"),
 "qta": ("r","2024","TweakTown：廣達 AI 伺服器客戶","TweakTown on Quanta AI server customers","https://www.tweaktown.com/news/97169/quanta-computer-to-make-nvidia-gb200-based-ai-servers-for-google-amazon-and-meta/"),
 "dlt": ("r","2026","聯合新聞網：台達電與英飛凌（市場傳聞，台達電未回應）","UDN on Delta and Infineon (rumour, Delta did not comment)","https://udn.com/news/story/7240/9652364"),
}
O = {  # 不在地圖上的公司：中文, 英文
 "nvda":("輝達","NVIDIA"),"amd":("AMD","AMD"),"qcom":("高通","Qualcomm"),"aapl":("蘋果","Apple"),"dell":("戴爾","Dell"),"avgo":("博通","Broadcom"),
 "amat":("應用材料","Applied Materials"),"lam":("科林研發","Lam Research"),"kla":("科磊","KLA"),"seh":("信越半導體","Shin-Etsu Handotai"),"sumco":("SUMCO","SUMCO"),
 "advt":("愛德萬測試","Advantest"),"mgc":("三菱瓦斯化學","Mitsubishi Gas Chemical"),"kyo":("京瓷","Kyocera"),"murata":("村田製作所","Murata"),"samsung":("三星","Samsung"),
 "ifx":("英飛凌","Infineon"),"on":("安森美","onsemi"),"gf":("格羅方德","GlobalFoundries"),"zeiss":("蔡司半導體","Carl Zeiss SMT"),"xiaomi":("小米","Xiaomi"),"oppo":("OPPO","OPPO"),"vivo":("vivo","vivo"),
 "goog":("Google","Google"),"amzn":("亞馬遜","Amazon"),"meta":("Meta","Meta"),"msft":("微軟","Microsoft"),"guc":("創意電子","GUC"),"winb":("華邦電","Winbond"),"mxic":("旺宏","Macronix"),
 "vpec":("全新光電","VPEC"),"apm":("愛普","AP Memory"),"ajino":("味之素","Ajinomoto"),"chipb":("頎邦","Chipbond"),"chipm":("南茂","ChipMOS"),
}
E = [
 ("台積電","nvda","晶圓代工、先進封裝","Foundry, advanced packaging","nv10k"),("台積電","amd","晶圓代工","Foundry","amd"),("台積電","qcom","晶圓代工","Foundry","qcom"),("台積電","aapl","名單未列品項","Item not listed","aapl"),
 ("台積電","聯發科","2 奈米晶圓代工","2 nm foundry","mtk2n"),("台積電","avgo","先進封裝產能（Google TPU）","Advanced packaging for Google TPU","tpu"),("台積電","瑞昱","晶圓代工","Foundry","rtk"),("台積電","聯詠","28 奈米晶圓代工","28 nm foundry","nvt"),
 ("台積電","世界先進","製程技術授權","Process licensing","vist"),
 ("ASML 台灣","台積電","微影設備（母公司 ASML）","Lithography tools (parent ASML)","tsm25"),("默克（高雄）","台積電","材料（母公司默克集團）","Materials (parent Merck Group)","tsm25"),("seh","台積電","矽晶圓","Silicon wafers","tsm25"),("sumco","台積電","矽晶圓","Silicon wafers","tsm25"),
 ("amat","台積電","製造設備","Chipmaking tools","amt24",("占營收 11%（2024 會計年度）","11% of revenue, FY2024",11)),("lam","台積電","製造設備","Chipmaking tools","tsm25"),("kla","台積電","檢測設備","Inspection tools","kla26",("占營收超過 10%（至 2026 年 6 月止年度）","More than 10% of revenue, year to June 2026",10)),
 ("日月光投控","台積電","先進封測（矽品）","Packaging and testing (SPIL)","tsm26"),("世界先進","台積電","中介層代工","Interposer production","vist"),("合晶","台積電","矽晶圓","Silicon wafers","wwx"),
 ("聯電","amd","晶圓代工","Foundry","amd"),("聯電","ifx","車用微控制器代工（新加坡廠）","Automotive microcontrollers (Singapore fab)","ifx"),("聯電","samsung","螢幕驅動晶片代工","Display driver foundry","umcs"),("聯電","瑞昱","晶圓代工","Foundry","rtk"),("合晶","聯電","矽晶圓","Silicon wafers","wwx"),
 ("世界先進","qcom","電源管理晶片代工","Power chip foundry","visq"),
 ("力積電","台灣美光","HBM 後段晶圓製造（美光集團）","HBM back-end wafer work (Micron group)","psmu"),("力積電","apm","矽電容代工","Silicon capacitor foundry","psap"),
 ("南亞科","nvda","低功耗記憶體","Low-power memory","nany"),("台勝科","南亞科","矽晶圓","Silicon wafers","fst"),
 ("台灣美光","nvda","記憶體（美光集團）","Memory (Micron group)","nv10k"),("台灣美光","dell","名單未列品項（美光集團）","Item not listed (Micron group)","dell"),("台灣美光","aapl","名單未列品項（美光集團）","Item not listed (Micron group)","aapl"),
 ("環球晶","台灣美光","矽晶圓十年協議，規畫簽訂中（美光集團）","Planned 10-year wafer deal (Micron group)","gwmu"),("台勝科","台灣美光","矽晶圓","Silicon wafers","fst"),("力成","台灣美光","封裝（中國西安廠，美光集團）","Packaging at Xi'an, China (Micron group)","ptimu"),
 ("穩懋","avgo","射頻晶片代工","Radio chip foundry","win"),("穩懋","murata","射頻晶片代工","Radio chip foundry","win"),("vpec","穩懋","磊晶圓（長好晶體層的晶圓）","Epitaxial wafers","win"),
 ("聯發科","xiaomi","手機晶片","Phone chips","mtkp"),("聯發科","oppo","手機晶片","Phone chips","mtkp"),("聯發科","vivo","手機晶片","Phone chips","mtkp"),("聯發科","goog","AI 晶片設計","AI chip design","tpu"),("京元電子","聯發科","AI 晶片測試","AI chip testing","ky"),
 ("聯詠","aapl","iPhone 螢幕驅動晶片","iPhone display drivers","nvt"),("chipb","聯詠","封測","Packaging and testing","nvt"),("chipm","聯詠","封測","Packaging and testing","nvt"),
 ("環球晶","gf","矽晶圓（美國廠）","Silicon wafers (US plant)","gwgf"),("台勝科","winb","矽晶圓","Silicon wafers","fst"),("台勝科","mxic","矽晶圓","Silicon wafers","fst"),
 ("合晶","ifx","矽晶圓","Silicon wafers","wwx"),("合晶","on","矽晶圓","Silicon wafers","wwx"),("zeiss","ASML 台灣","光學鏡組（供應母公司）","Optics (to parent ASML)","asml"),
 ("日月光投控","nvda","先進封測（矽品）","Advanced packaging and testing (SPIL)","nvnov"),("日月光投控","amd","封測（矽品）","Packaging and testing (SPIL)","amd"),("日月光投控","qcom","封測","Packaging and testing","qcom"),("日月光投控","aapl","名單未列品項","Item not listed","aapl"),
 ("advt","日月光投控","測試設備","Test equipment","ase25"),("lam","日月光投控","設備","Equipment","ase25"),("mgc","日月光投控","封裝材料","Packaging materials","ase25"),("kyo","日月光投控","名單未列品項","Item not listed","ase25"),("murata","日月光投控","名單未列品項","Item not listed","ase25"),
 ("力成","amd","面板級封裝","Panel-level packaging","ptiamd"),
 ("京元電子","nvda","晶片測試","Chip testing","nvnov"),("京元電子","amd","封測","Assembly and testing","amd"),("京元電子","avgo","AI 晶片測試","AI chip testing","ky"),("京元電子","guc","AI 晶片測試","AI chip testing","ky"),
 ("欣興","nvda","高階載板產能","Advanced substrates","nvnov"),("欣興","aapl","名單未列品項","Item not listed","aapl"),("南電","aapl","名單未列品項","Item not listed","aapl"),("景碩","nvda","ABF 載板","ABF substrates","nvnov"),
 ("ajino","欣興","ABF 絕緣膜","ABF insulating film","abf"),("ajino","南電","ABF 絕緣膜","ABF insulating film","abf"),("ajino","景碩","ABF 絕緣膜","ABF insulating film","abf"),
 ("鴻海","nvda","組裝、測試","Assembly and testing","nv10k"),("鴻海","aapl","名單未列品項","Item not listed","aapl"),("鴻海","dell","名單未列品項","Item not listed","dell"),
 ("緯創","nvda","組裝、測試","Assembly and testing","nv10k"),("緯創","dell","名單未列品項","Item not listed","dell"),("緯創","aapl","名單未列品項","Item not listed","aapl"),
 ("廣達","goog","AI 伺服器","AI servers","qta"),("廣達","amzn","AI 伺服器","AI servers","qta"),("廣達","meta","AI 伺服器","AI servers","qta"),("廣達","msft","AI 伺服器","AI servers","qta"),("廣達","aapl","名單未列品項","Item not listed","aapl"),
 ("台達電","nvda","電源系統零組件（合作名單）","Power components (partner list)","nv800"),("台達電","dell","名單未列品項","Item not listed","dell"),("台達電","aapl","名單未列品項","Item not listed","aapl"),("ifx","台達電","碳化矽功率晶片","Silicon carbide power chips","dlt"),
]

# ---- 世界地圖公司圖層用的來源（2026-12-26 查核；日本有價證券報告書經 EDINET DB 整理頁讀取） ----
SRC.update({
 "ss3q":("o","2026","三星電子 2026 年第三季報告","Samsung Electronics 3Q 2026 report","https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_3Q_Interim_Report.pdf"),
 "tel26":("o","2026","東京威力科創有價證券報告書（至 2026 年 3 月）","Tokyo Electron securities report, year to March 2026","https://edinetdb.jp/company/E02652/text?fy=2026"),
 "adv25":("o","2026","愛德萬測試有價證券報告書（至 2026 年 3 月）","Advantest securities report, year to March 2026","https://edinetdb.jp/company/E01950/text?fy=2026"),
 "scr25":("o","2026","SCREEN有價證券報告書（至 2026 年 3 月）","SCREEN securities report, year to March 2026","https://edinetdb.jp/company/E02288/text?fy=2026"),
 "kok24":("o","2026","國際電氣有價證券報告書（至 2026 年 3 月）","Kokusai Electric securities report, year to March 2026","https://edinetdb.jp/company/E37488/text?fy=2026"),
 "kokold":("o","2024","國際電氣有價證券報告書（2024 會計年度）","Kokusai Electric securities report, FY2024","https://edinetdb.jp/company/E37488/main-customers"),
 "tok25":("o","2026","東京應化工業有價證券報告書（2025 年）","Tokyo Ohka Kogyo securities report, 2025","https://edinetdb.jp/company/E00854/text?fy=2025"),
 "sum25":("o","2026","SUMCO 有價證券報告書（2025 年）","SUMCO securities report, 2025","https://edinetdb.jp/company/E02103/text?fy=2025"),
 "kio26":("o","2026","鎧俠有價證券報告書（至 2026 年 3 月）","Kioxia securities report, year to March 2026","https://edinetdb.jp/company/E35948/text?fy=2026"),
 "wafar":("o","2026","Siltronic 2025 年報","Siltronic annual report 2025","https://www.siltronic.com/fileadmin/investorrelations/2025/Q4/260420_Siltronic_Annual_Report_2025_safe.pdf"),
 "lam26":("o","2026","科林研發年報（10-K，至 2026 年 6 月）","Lam Research 10-K, year to June 2026","https://www.sec.gov/Archives/edgar/data/0000707549/000070754926000037/lrcx-20260628.htm"),
 "kla26":("r","2026","Autobound 整理的科磊年報（10-K，至 2026 年 6 月）","KLA 10-K, year to June 2026, via Autobound","https://www.autobound.ai/companies/kla/10-k/taiwan-semiconductor-manufacturing-company-tsmc-remains-a-10-d40a0a47"),
 "amt24":("r","2026","sec-api.io 整理的應用材料年報（2024 會計年度）","Applied Materials FY2024 filing, via sec-api.io","https://sec-api.io/insights/applied-materials-amat-financial-analysis-q3-fy2026-china-revenue-share-export-control-settlement-wafer-equipment-peers-and-scenarios-to-fy2029"),
 "euv":("r","2026","Tom's Hardware：SK 海力士向 ASML 採購公告","Tom's Hardware on SK hynix's ASML order filing","https://tomshardware.com/tech-industry/semiconductors/sk-hynix-places-record-8-billion-order-for-asml-euv-lithography-machines"),
 "intel26":("o","2026","英特爾 2026 年 EPIC 供應商獎","Intel EPIC supplier awards 2026","https://newsroom.intel.com/corporate/intel-announces-2026-epic-supplier-award-recipients"),
 "oci":("r","2026","韓國時報：OCI 與 SK Siltron 合約","Korea Times on the OCI and SK Siltron deal","https://www.koreatimes.co.kr/business/companies/20261202/oci-signs-608-mil-polysilicon-supply-deal-with-sk-siltron"),
 "sup":("r","2026","Digital Today：至上電子與三星","Digital Today on Supreme Electronics and Samsung","https://www.digitaltoday.co.kr/en/view/47116/samsung-electronics-57-trillion-won-earnings-clue-emerges-in-taiwan-as-memory-distributor-posts-record-sales"),
 "cxm":("r","2025","快科技：長鑫科技招股書整理（多經通路商銷售）","MyDrivers on the CXMT prospectus (mostly sold via distributors)","https://news.mydrivers.com/1/1095/1095844.htm"),
 "pio":("r","2026","TrendForce：中國設備商 2026 年第三季","TrendForce on Chinese toolmakers, 3Q 2026","https://www.trendforce.com/news/2026/11/04/news-chinas-chip-tool-3q26-earnings-diverge-naura-sales-up-just-1-acm-profit-sinks-86-whats-behind-the-divide/"),
 "jsr":("r","2026","TrendForce：JSR 台灣與南韓設廠","TrendForce on JSR plants in Taiwan and Korea","https://www.trendforce.com/news/2026/05/05/news-jsr-reportedly-plans-first-taiwan-production-plant-to-supply-advanced-euv-photoresists-to-tsmc/"),
 "pr":("r","—","SemiconductorX：光阻供應鏈","SemiconductorX on photoresist","https://semiconductorx.com/semiconductor-photoresist.html"),
})
O.update({
 "mu":("美光","Micron"),"asmlg":("ASML","ASML"),"hynix":("SK 海力士","SK hynix"),"kioxia":("鎧俠","Kioxia"),"sony":("索尼","Sony"),"renesas":("瑞薩","Renesas"),"intel":("英特爾","Intel"),"ti":("德州儀器","Texas Instruments"),
 "smic":("中芯國際","SMIC"),"huahong":("華虹半導體","Hua Hong"),"cxmt":("長鑫科技","CXMT"),"ymtc":("長江存儲","YMTC"),"jcet":("長電科技","JCET"),"amkor":("艾克爾","Amkor"),
 "tel":("東京威力科創","Tokyo Electron"),"screen":("SCREEN","SCREEN"),"kokusai":("國際電氣","Kokusai Electric"),"disco":("迪思科","Disco"),"lasertec":("Lasertec","Lasertec"),"asmi":("ASM 國際","ASM International"),"hanmi":("韓美半導體","Hanmi Semiconductor"),"naura":("北方華創","NAURA"),"amec":("中微公司","AMEC"),"piotech":("拓荊科技","Piotech"),
 "tok":("東京應化工業","Tokyo Ohka Kogyo"),"jsr":("JSR","JSR"),"fuji":("富士軟片","Fujifilm"),"dongjin":("東進世美肯","Dongjin Semichem"),"qnity":("Qnity","Qnity"),
 "siltronic":("世創","Siltronic"),"skt":("SK Siltron","SK Siltron"),"nsig":("滬矽產業","NSIG"),"wacker":("瓦克化學","Wacker Chemie"),"hemlock":("Hemlock","Hemlock"),"ocih":("OCI","OCI"),"tokuyama":("德山","Tokuyama"),
 "sibelco":("Sibelco","Sibelco"),"tqc":("The Quartz Corp","The Quartz Corp"),"pq":("石英股份","Pacific Quartz"),"tosohq":("東曹石英","Tosoh Quartz"),"seq":("信越石英","Shin-Etsu Quartz"),"heraeus":("賀利氏","Heraeus"),
 "lenovo":("聯想","Lenovo"),"byd":("比亞迪","BYD"),"luxshare":("立訊精密","Luxshare"),"wpg":("大聯大","WPG Holdings"),"wt":("文曄","WT Microelectronics"),"supreme":("至上電子","Supreme"),"hktt":("Hong Kong Techtronics","Hong Kong Techtronics"),
 "soulbrain":("Soulbrain","Soulbrain"),"dongwoo":("東友精細化工","Dongwoo Fine-Chem"),"sumitomo":("住友商事","Sumitomo Corporation"),"sndk":("Sandisk","Sandisk"),"alib":("阿里雲","Alibaba Cloud"),"byte":("字節跳動","ByteDance"),"tenc":("騰訊","Tencent"),
})
# 有公布金額或占比的關係，多兩欄：(顯示文字中文, 英文, 排序值)。排序值是占比或金額，只在同一家公司內比較
def _y(z,e,v,amt=0): return (z,e,v,amt/JPY*1000)  # amt＝十億日圓，公司自己公布；換成百萬美元後用來排供應商先後
def _c(pct,rev,z,e): return (f"占營收 {pct}%（{z}）",f"{pct}% of revenue, {e}",pct,pct/100*rev*1000,1)  # 計算值：占比 × 揭露方同期營收（十億美元）
E += [
 ("samsung","goog","前五大客戶之一","One of its five largest customers","ss3q",_y("2026 年第三季報告，五家合計約 24%","3Q 2026 report, about 24% for all five",0)),
 ("samsung","amzn","前五大客戶之一","One of its five largest customers","ss3q",_y("2026 年第三季報告，五家合計約 24%","3Q 2026 report, about 24% for all five",0)),
 ("samsung","aapl","前五大客戶之一","One of its five largest customers","ss3q",_y("2026 年第三季報告，五家合計約 24%","3Q 2026 report, about 24% for all five",0)),
 ("samsung","hktt","前五大客戶之一","One of its five largest customers","ss3q",_y("2026 年第三季報告，五家合計約 24%","3Q 2026 report, about 24% for all five",0)),
 ("samsung","supreme","記憶體代理","Memory distribution","ss3q",_y("2026 年第三季報告，五家合計約 24%","3Q 2026 report, about 24% for all five",0)),
 ("samsung","nvda","晶圓代工、記憶體","Foundry and memory","nv10k"),("samsung","dell","名單未列品項","Item not listed","dell"),
 ("soulbrain","samsung","化學品","Chemicals","ss3q"),("dongwoo","samsung","化學品","Chemicals","ss3q"),("siltronic","samsung","矽晶圓","Silicon wafers","wafar",_y("前三大客戶之一（2025 年）","One of its three largest customers, 2025",0)),("skt","samsung","矽晶圓","Silicon wafers","ss3q"),
 ("qcom","samsung","手機處理器","Phone processors","ss3q"),("聯發科","samsung","手機處理器","Phone processors","ss3q"),("mu","samsung","手機用記憶體","Mobile memory","ss3q"),("kioxia","samsung","手機用記憶體","Mobile memory","ss3q"),
 ("hynix","nvda","記憶體","Memory","nv10k"),("hynix","aapl","名單未列品項","Item not listed","aapl"),("hynix","dell","名單未列品項","Item not listed","dell"),
 ("asmlg","hynix","EUV 微影設備","EUV lithography tools","euv",_y("採購公告 11.9 兆韓元，至 2027 年底","Filed order of KRW 11.9T, through 2027",0)),
 ("lam","hynix","製造設備","Chipmaking tools","lam26"),("lam","samsung","製造設備","Chipmaking tools","lam26"),("lam","mu","製造設備","Chipmaking tools","lam26"),
 ("tel","samsung","製造設備","Chipmaking tools","tel26",_y("3,681 億日圓，占營收 15.1%（至 2026 年 3 月止年度）","¥368.1B, 15.1% of sales, year to March 2026",15.1,368.1)),
 ("tel","台積電","製造設備","Chipmaking tools","tel26",_y("3,158 億日圓，占營收 12.9%（至 2026 年 3 月止年度）","¥315.8B, 12.9% of sales, year to March 2026",12.9,315.8)),
 ("advt","台積電","測試設備","Test equipment","adv25",_y("1,249 億日圓，占營收 11.1%（至 2026 年 3 月止年度）","¥124.9B, 11.1% of sales, year to March 2026",11.1,124.9)),
 ("advt","nvda","測試設備","Test equipment","adv25",_y("2,283 億日圓，占營收 20.2%（至 2026 年 3 月止年度）","¥228.3B, 20.2% of sales, year to March 2026",20.2,228.3)),
 ("advt","samsung","測試設備","Test equipment","adv25",_y("828 億日圓，占營收 10.6%（至 2025 年 3 月止年度）","¥82.8B, 10.6% of sales, year to March 2025",10.6,82.8)),
 ("screen","台積電","清洗等製造設備","Cleaning and other tools","scr25",_y("885 億日圓，占營收 14.6%（至 2026 年 3 月止年度）","¥88.5B, 14.6% of sales, year to March 2026",14.6,88.5)),
 ("kokusai","cxmt","成膜設備","Deposition tools","kokold",_y("487.6 億日圓（2024 會計年度；最近一年已低於 10%）","¥48.8B in FY2024; below 10% in the latest year",1,48.8)),
 ("kokusai","samsung","成膜設備","Deposition tools","kok24",_y("513 億日圓，占營收 21.8%（至 2026 年 3 月止年度）","¥51.3B, 21.8% of sales, year to March 2026",21.8,51.3)),
 ("kokusai","台積電","成膜設備","Deposition tools","kok24",_y("315 億日圓，占營收 13.4%（至 2026 年 3 月止年度）","¥31.5B, 13.4% of sales, year to March 2026",13.4,31.5)),
 ("kla","intel","製造設備","Chipmaking tools","intel26"),("amat","intel","製造設備","Chipmaking tools","intel26"),("lam","intel","製造設備","Chipmaking tools","intel26"),("tel","intel","製造設備","Chipmaking tools","intel26"),("asmlg","intel","微影設備","Lithography tools","intel26"),
 ("disco","intel","切割研磨設備","Dicing and grinding tools","intel26"),("kokusai","intel","成膜設備","Deposition tools","intel26"),("lasertec","intel","光罩檢測設備","Mask inspection tools","intel26"),("asmi","intel","成膜設備","Deposition tools","intel26"),("tosohq","intel","石英零件","Quartz parts","intel26"),
 ("amat","samsung","製造設備","Chipmaking tools","amt24",_y("占營收 12%（2024 會計年度）","12% of revenue, FY2024",12)),
 ("piotech","ymtc","成膜設備","Deposition tools","pio"),("piotech","cxmt","成膜設備","Deposition tools","pio"),
 ("tok","台積電","光阻等材料","Photoresist and related materials","tok25",_y("796 億日圓，占營收 33.6%（2025 年）","¥79.6B, 33.6% of sales, 2025",33.6,79.6)),
 ("jsr","台積電","光阻（台灣廠計畫中）","Photoresist (Taiwan plant planned)","jsr"),("jsr","samsung","金屬氧化物光阻（南韓廠）","Metal oxide resist (Korea plant)","jsr"),("jsr","hynix","金屬氧化物光阻（南韓廠）","Metal oxide resist (Korea plant)","jsr"),
 ("fuji","台積電","EUV 光阻","EUV photoresist","pr"),("dongjin","samsung","光阻","Photoresist","pr"),
 ("sumco","sumitomo","矽晶圓（經商社銷售）","Silicon wafers, sold through a trading house","sum25",_y("占營收 27.0%（2025 年）","27.0% of sales, 2025",27)),
 ("siltronic","intel","矽晶圓","Silicon wafers","wafar",_y("前三大客戶之一（2025 年）","One of its three largest customers, 2025",0)),
 ("siltronic","台積電","矽晶圓","Silicon wafers","wafar",_y("前三大客戶之一（2025 年）","One of its three largest customers, 2025",0)),
 ("wacker","siltronic","多晶矽（長約，主要來源）","Polysilicon (long-term contract, main source)","wafar"),
 ("ocih","skt","半導體級多晶矽","Semiconductor-grade polysilicon","oci",_y("8,065 億韓元（2029 至 2034 年）","KRW 806.5B, 2029–2034",0)),
 ("kioxia","aapl","快閃記憶體","Flash memory","kio26",_y("占營收 20.4%（至 2026 年 3 月止年度）","20.4% of sales, year to March 2026",20.4)),
 ("kioxia","sndk","快閃記憶體","Flash memory","kio26",_y("占營收 11.6%（至 2025 年 3 月止年度）","11.6% of sales, year to March 2025",11.6)),
 ("kioxia","dell","快閃記憶體","Flash memory","kio26",_y("占營收 10.0%（至 2025 年 3 月止年度）","10.0% of sales, year to March 2025",10)),
 ("cxmt","alib","終端客戶","End customer","cxm"),("cxmt","byte","終端客戶","End customer","cxm"),("cxmt","tenc","終端客戶","End customer","cxm"),("cxmt","lenovo","終端客戶","End customer","cxm"),("cxmt","xiaomi","終端客戶","End customer","cxm"),
]
E += [(a,"aapl","名單未列品項","Item not listed","aapl") for a in ("sony","ti","ifx","renesas","intel","qcom","avgo","luxshare","byd","amkor","jcet")]
E += [(a,"dell","名單未列品項","Item not listed","dell") for a in ("intel","amd","nvda","avgo","luxshare","byd")]
E += [("聯電","intel","名單未列品項","Item not listed","intel26"),("日月光投控","intel","封裝（矽品）","Packaging (SPIL)","intel26")]
# ---- 反查：交易對方的文件點名了它（2026-12-26） ----
def _s(z,e): return (z,e,0,0)  # 有說明文字、沒有可比的數字
def _sup(d):  # 供應商獎名單：買方自己公布，沒有金額
    return [(k,d[0],"獲供應商獎，名單未列品項","Supplier award; item not listed",d[1]) for k in d[2].split()]
SRC.update({
 "amkr":("o","2026","艾克爾年報（10-K，2025 年）","Amkor 10-K, 2025","https://ir.amkor.com/static-files/ab60f0aa-e0e8-433f-9a27-191c6ff48b5b"),
 "fn":("o","2026","Fabrinet 年報（10-K，至 2026 年 6 月）","Fabrinet 10-K, year to June 2026","https://www.sec.gov/Archives/edgar/data/0001408710/000140871026000028/fn-20260626.htm"),
 "entg":("o","2026","Entegris 年報（10-K，2025 年）","Entegris 10-K, 2025","https://pdf.dfcfw.com/pdf/H2_AN202603241820711602_1.pdf"),
 "qn":("o","2026","Qnity 年報（10-K，2025 年）","Qnity 10-K, 2025","https://www.boardroomalpha.com/sec/q-10-k-2026-02-26-0002058873-26-000010"),
 "form":("o","2026","FormFactor 季報（10-Q，2026 年 9 月）","FormFactor 10-Q, September 2026","https://www.sec.gov/Archives/edgar/data/1039399/000103939926000043/R29.htm"),
 "form25":("o","2026","FormFactor 年報（10-K，2025 年）","FormFactor 10-K, 2025","https://investors.formfactor.com/static-files/f533947f-8aa6-4043-9dde-35c31aac81f0"),
 "qrvo":("o","2026","Qorvo 年報（10-K，至 2026 年 3 月）","Qorvo 10-K, year to March 2026","https://ir.qorvo.com/static-files/d147c42c-62f7-4b18-a57a-8436708d0f5e"),
 "crus":("o","2026","Cirrus Logic 年報（至 2026 年 3 月）","Cirrus Logic annual report, year to March 2026","https://s21.q4cdn.com/307563939/files/doc_financials/2026/ar/2026-Annual-Report.pdf"),
 "swks":("o","2025","Skyworks 年報（10-K，2025 會計年度）","Skyworks 10-K, fiscal 2025","https://investors.skyworksinc.com/static-files/58b91ff0-62ab-46df-9f2b-576b02f06914"),
 "ferro":("o","2026","Ferrotec 有價證券報告書（至 2026 年 3 月）","Ferrotec securities report, year to March 2026","https://edinetdb.jp/company/E02024/text?fy=2026"),
 "ichr":("o","2026","Ichor 年報（10-K，2025 年）","Ichor 10-K, 2025","https://www.boardroomalpha.com/sec/ichr-10-k-2026-02-20-0001652535-26-000012"),
 "uctt":("o","2026","Ultra Clean 年報（10-K，2025 年）","Ultra Clean 10-K, 2025","https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm"),
 "crwv":("o","2026","CoreWeave 年報（10-K，2025 年）","CoreWeave 10-K, 2025","https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf"),
 "hpq":("o","2025","惠普年報（10-K，2025 會計年度）","HP 10-K, fiscal 2025","https://www.boardroomalpha.com/sec/hpq-10-k-2025-12-10-0000047217-25-000071"),
 "acls":("o","2026","Axcelis 年報（10-K，2025 年）","Axcelis 10-K, 2025","https://axcelis.gcs-web.com/static-files/9f76ac4c-8f65-472d-ac88-1ebceeb9de2c"),
 "intc25":("r","2026","sec-api.io 整理的英特爾年報（2025 年）","Intel 2025 annual filing, via sec-api.io","https://sec-api.io/insights/financial-analysis-of-intel-q2-2026-filings-and-scenarios-to-2029"),
 "intc10k":("o","2026","英特爾年報（10-K，2025 年）","Intel 10-K, 2025","https://www.intc.com/filings-reports/annual-reports/content/0000050863-26-000011/intc-20251227.htm"),
 "amatsup":("o","2026","應用材料供應商獎名單（2026 年 2 月）","Applied Materials supplier awards, February 2026","https://www.appliedmaterials.com/us/en/newsroom/press-releases/022426-applied-materials-awards-suppliers-outstanding-performance.html"),
 "lamsup":("o","2024","科林研發供應商獎名單（2024 年）","Lam Research supplier awards 2024","https://prnewswire.com/news-releases/lam-research-honors-global-suppliers-with-2024-excellence-awards-302254769.html"),
 "tisup":("o","2026","東京精密公告：獲德州儀器供應商獎","Tokyo Seimitsu on its Texas Instruments supplier award","https://www.accretech.com/en/news/20260403.html"),
 "ti19":("o","2019","德州儀器供應商獎名單（2019 年）","Texas Instruments supplier awards 2019","https://www.ti.com/en-us/about-ti/newsroom/news-releases/2019/2019-04-11-texas-instruments-recognizes-11-suppliers-for-excellence"),
 "bizl":("o","2026","貿聯公告：獲科林研發供應商獎","BizLink on its Lam Research supplier award","https://www.bizlinktech.com/news/lam-research-2026-supplier-excellence-award"),
 "qnase":("o","2026","Qnity 公告：獲日月光供應商獎","Qnity on its ASE supplier award","https://www.businesswire.com/news/home/20260528492481/en/Qnity-Named-ASE-2025-Best-Supplier-in-Advanced-Packaging-Materials/"),
 "plxs":("o","2019","Plexus 公告：獲科磊供應商獎","Plexus on its KLA supplier award","https://www.plexus.com/en-us/plexus-kla-supplier-of-the-year-award"),
 "hsc":("o","2023","Hemlock 公告：獲 SUMCO 2022 年供應商獎","Hemlock on its SUMCO supplier award for 2022","https://www.hscpoly.com/hemlock-semiconductor-wins-2022-supplier-of-the-year-award-from-sumco-japan/"),
 "skhs":("r","2026","VLSI.kr 整理的 SK 海力士公告（2026 年 12 月）","SK hynix filing of December 2026, via VLSI.kr","https://www.vlsi.kr/en/sk-hynix-siltron-wafer-purchase-2027-flash-en/"),
 "szb":("r","2026","36 氪整理的神州半導體上市文件","Shenzhou Semiconductor listing file, via 36Kr","https://www.36kr.com/p/3888226217114374"),
 "jieli":("r","2026","同花順整理的杰理科技上市文件","JieLi listing file, via 10jqka","https://stock.10jqka.com.cn/20260731/c678587448.shtml"),
 "guanli":("r","2026","網易：冠禮科技上市文件整理","Guanli listing file, via NetEase","https://www.163.com/dy/article/L3GTPITT0519QIKK.html"),
})
O.update({
 "fabrinet":("Fabrinet","Fabrinet"),"entg":("Entegris","Entegris"),"form":("FormFactor","FormFactor"),"qrvo":("Qorvo","Qorvo"),"crus":("Cirrus Logic","Cirrus Logic"),"swks":("Skyworks","Skyworks"),
 "ferro":("Ferrotec","Ferrotec"),"ichr":("Ichor","Ichor"),"uctt":("Ultra Clean","Ultra Clean"),"crwv":("CoreWeave","CoreWeave"),"hpq":("惠普","HP"),"acls":("Axcelis","Axcelis"),
 "aes":("Applied Energy Systems","Applied Energy Systems"),"coredux":("CoreDux","CoreDux"),"cortec":("Cortec","Cortec"),"frencken":("Frencken","Frencken"),"fujikin":("Fujikin","Fujikin"),"gltechno":("GLTechno","GLTechno"),"jabil":("捷普","Jabil"),"khi":("川崎重工","Kawasaki Heavy Industries"),"rockwell":("洛克威爾自動化","Rockwell Automation"),"sam":("新加坡航太製造","Singapore Aerospace Manufacturing"),
 "celestica":("Celestica","Celestica"),"texon":("Texon","Texon"),"toto":("TOTO","TOTO"),"easys":("Easys","Easys"),"cryowest":("CryoWest","CryoWest"),"venture":("Venture","Venture"),"inficon":("INFICON","INFICON"),"tck":("Tokai Carbon Korea","Tokai Carbon Korea"),"times":("Times Microwave","Times Microwave"),
 "aue":("亞聯電子化學","Asia Union Electronic Chemical"),"jx":("JX 金屬","JX Nippon Mining & Metals"),"shinko":("新光電氣","Shinko Electric"),"spt":("SPT","Small Precision Tools"),"toppan":("凸版光罩","Toppan Photomasks"),"bizl":("貿聯","BizLink"),
 "accretech":("東京精密","Tokyo Seimitsu"),"plxs":("Plexus","Plexus"),"szb":("神州半導體","Shenzhou Semiconductor"),"jieli":("杰理科技","JieLi"),"guanli":("冠禮科技","Guanli"),
})
_RV = [
 ("amkor","aapl","封裝與測試","Packaging and testing","amkr",_c(29.8,6.708,"2025 年","2025")),("amkor","qcom","封裝與測試","Packaging and testing","amkr",_c(11.1,6.708,"2025 年","2025")),
 ("fabrinet","nvda","光通訊等零組件代工","Contract manufacturing of optical and other parts","fn",_c(16.3,4.64,"至 2026 年 6 月止年度","year to June 2026")),("fabrinet","amzn","代工製造","Contract manufacturing","fn",_c(10.5,4.64,"至 2026 年 6 月止年度","year to June 2026")),
 ("entg","台積電","材料與過濾、運送耗材","Materials, filtration and handling","entg",_c(16,3.1966,"2025 年","2025")),
 ("qnity","samsung","光阻、研磨等材料","Photoresist, polishing and other materials","qn",_c(11,4.754,"2025 年，全公司","2025, company-wide")),("qnity","台積電","光阻、研磨等材料","Photoresist, polishing and other materials","qn",_c(8,4.754,"2025 年，全公司","2025, company-wide")),
 ("form","hynix","探針卡（測晶圓用的接觸針）","Probe cards for wafer testing","form",_c(24.5,.7649,"2026 年 1–9 月","Jan–Sep 2026")),("form","台積電","探針卡（測晶圓用的接觸針）","Probe cards for wafer testing","form",_c(11.2,.7649,"2026 年 1–9 月","Jan–Sep 2026")),
 ("form","intel","探針卡（測晶圓用的接觸針）","Probe cards for wafer testing","form25",_y("2025 年第二季占營收 12.4%，之後低於 10%","12.4% of revenue in 2Q 2025, below 10% since",12.4)),
 ("form","samsung","探針卡（測晶圓用的接觸針）","Probe cards for wafer testing","form25",_y("2024 年第一季占營收 12.4%，之後低於 10%","12.4% of revenue in 1Q 2024, below 10% since",12.4)),
 ("qrvo","aapl","射頻晶片（經代工廠出貨）","Radio chips, via contract manufacturers","qrvo",_c(50,3.6785,"至 2026 年 3 月止年度","year to March 2026")),("qrvo","samsung","射頻晶片","Radio chips","qrvo",_c(10,3.6785,"至 2026 年 3 月止年度","year to March 2026")),
 ("crus","aapl","音訊等晶片","Audio and other chips","crus",_c(91,2.0,"至 2026 年 3 月止年度","year to March 2026")),("swks","aapl","射頻晶片","Radio chips","swks",_s("占營收超過 10%（2025 會計年度）","More than 10% of revenue, fiscal 2025")),
 ("台積電","crus","晶圓代工","Foundry","crus"),("gf","crus","晶圓代工","Foundry","crus"),("日月光投控","crus","封裝與測試（含矽品）","Packaging and testing (with SPIL)","crus"),("amkor","crus","封裝與測試","Packaging and testing","crus"),
 ("ferro","lam","設備零件與材料","Tool parts and materials","ferro",_y("373 億日圓，占營收 12.9%（至 2026 年 3 月止年度）","¥37.3B, 12.9% of sales, year to March 2026",12.9,37.332)),
 ("ichr","lam","氣體輸送系統","Gas delivery systems","ichr",_s("和應用材料合計占 Ichor 2025 年銷售 76%，沒有各家占比","With Applied Materials, 76% of Ichor’s 2025 sales; no split given")),("ichr","amat","氣體輸送系統","Gas delivery systems","ichr",_s("和科林研發合計占 Ichor 2025 年銷售 76%，沒有各家占比","With Lam Research, 76% of Ichor’s 2025 sales; no split given")),
 ("ichr","asmlg","氣體輸送系統","Gas delivery systems","ichr",_s("Ichor 2025 年三大客戶之一","One of Ichor’s three largest customers, 2025")),
 ("uctt","lam","設備次系統","Tool subsystems","uctt",_s("和應用材料合計占 Ultra Clean 2025 年銷售 58.7%，沒有各家占比","With Applied Materials, 58.7% of Ultra Clean’s 2025 sales; no split given")),("uctt","amat","設備次系統","Tool subsystems","uctt",_s("和科林研發合計占 Ultra Clean 2025 年銷售 58.7%，沒有各家占比","With Lam Research, 58.7% of Ultra Clean’s 2025 sales; no split given")),
 ("nvda","crwv","AI 晶片","AI chips","crwv",_s("CoreWeave 說它用的 AI 晶片目前全部來自輝達","CoreWeave says all its GPUs today are NVIDIA’s")),
 ("nvda","hpq","電腦與工作站處理器","PC and workstation processors","hpq"),("amd","hpq","電腦與工作站處理器","PC and workstation processors","hpq"),
 ("intel","dell","處理器","Processors","intc25",_y("占營收 19%（2025 年）","19% of revenue, 2025",19)),("intel","lenovo","處理器","Processors","intc25",_y("占營收 12%（2025 年）","12% of revenue, 2025",12)),("intel","hpq","處理器","Processors","intc25",_y("占營收 12%（2025 年）","12% of revenue, 2025",12)),
 ("台積電","intel","部分產品的晶圓代工","Foundry for some products","intc10k"),
 ("acls","smic","離子植入設備","Ion implant tools","acls",_s("Axcelis 點名的主要中國客戶之一，沒有占比","Named as a major Chinese customer; no share given")),
 ("accretech","ti","獲供應商獎，未列品項","Supplier award; item not listed","tisup"),("plxs","kla","獲供應商獎（電子代工類）","Supplier award (electronics manufacturing)","plxs"),
 ("tok","ti","顯影液與光阻","Developer and photoresist","ti19"),("jx","ti","濺鍍靶材","Sputtering targets","ti19"),("shinko","ti","捲帶基板","Tape substrate","ti19"),("toppan","ti","光罩","Photomasks","ti19"),("aue","ti","化學品","Chemicals","ti19"),("spt","ti","打線工具","Bonding tools","ti19"),("jcet","ti","凸塊與晶圓級封裝（江陰長電先進）","Bumping and wafer-level packaging","ti19"),
 ("bizl","lam","獲供應商獎，未列品項","Supplier award; item not listed","bizl"),("qnity","日月光投控","先進封裝材料","Advanced packaging materials","qnase"),
 ("hemlock","sumco","多晶矽","Polysilicon","hsc"),
 ("skt","hynix","矽晶圓","Silicon wafers","skhs",("SK 海力士公告 2026 年採購計畫 3,280 億韓元（2027 年 4,470 億）","SK hynix filed a 2026 purchase plan of KRW 328B (KRW 447B for 2027)",0,328/KRW*1000)),
 ("szb","amat","設備零件（遠端電漿源等）","Tool parts","szb"),("szb","naura","設備零件","Tool parts","szb"),("szb","intel","設備零件","Tool parts","szb"),("szb","hynix","設備零件","Tool parts","szb"),("szb","piotech","設備零件","Tool parts","szb"),
 ("huahong","jieli","晶圓代工","Foundry","jieli",_s("杰理科技前五大供應商之一（華虹集團）","One of JieLi’s five largest suppliers (Hua Hong Group)")),
 ("guanli","smic","化學品供應系統","Chemical supply systems","guanli"),("guanli","cxmt","化學品供應系統","Chemical supply systems","guanli"),
 # 公司自己公布占比，補上金額
 ("amat","台積電","製造設備","Chipmaking tools","amt24",_c(11,27.18,"2024 會計年度","FY2024")),("amat","samsung","製造設備","Chipmaking tools","amt24",_c(12,27.18,"2024 會計年度","FY2024")),
 ("kioxia","aapl","快閃記憶體","Flash memory","kio26",_y("4,760 億日圓，占營收 20.4%（至 2026 年 3 月止年度）","¥476.0B, 20.4% of sales, year to March 2026",20.4,476)),
 ("kioxia","sndk","快閃記憶體","Flash memory","kio26",_y("1,986 億日圓，占營收 11.6%（至 2025 年 3 月止年度）","¥198.6B, 11.6% of sales, year to March 2025",11.6,198.6)),
 ("kioxia","dell","快閃記憶體","Flash memory","kio26",_y("1,712 億日圓，占營收 10.0%（至 2025 年 3 月止年度）","¥171.2B, 10.0% of sales, year to March 2025",10,171.2)),
]+_sup(("amat","amatsup","aes coredux cortec frencken fujikin gltechno jabil khi kyo msft rockwell sam"))+_sup(("lam","lamsup","celestica texon toto easys cryowest venture inficon tck times"))
_p = {(a,b) for a,b,*_ in _RV}
E = [q for q in E if q[:2] not in _p] + _RV  # 新資料取代同一對公司的舊資料
N = {  # 補充說明：中文, 英文
 "台積電":("最大客戶占 2025 年營收約 19%，但財報只寫「客戶 A」；媒體推測是輝達。","The largest customer made up about 19% of 2025 revenue. The filing says only “Customer A”; the press infers NVIDIA."),
 "聯電":("2023 到 2025 年，前十大客戶占營收 56% 到 62%，財報沒有具名。","The top ten customers made up 56% to 62% of revenue in 2023–2025. The filing does not name them."),
 "日月光投控":("最大客戶約占 2025 年營收 25%，公司沒有公布名稱。","The largest customer made up about 25% of 2025 revenue and is not named."),
 "南亞科":("公司只說國際 AI 客戶不只一家，沒有點名。鎧俠、Sandisk、SK 海力士集團與思科在 2026 年入股，是投資人，不等於已證實的客戶。","Nanya says it has several global AI customers but names none. Kioxia, Sandisk, the SK hynix group and Cisco bought shares in 2026; they are investors, not confirmed customers."),
 "聯發科":("公司沒有證實 Google 是客戶。","MediaTek has not confirmed Google as a customer."),
 "瑞昱":("報導指出它的晶片經由模組廠間接用在輝達交換器裡，不是直接客戶。","Its chips reportedly reach NVIDIA switches through module makers, so NVIDIA is not a direct customer."),
 "世界先進":("恩智浦是它新加坡 12 吋廠的合資夥伴。","NXP is its joint-venture partner in a Singapore fab."),
 "南電":("公司只說拿到一家美國大客戶的伺服器處理器訂單，沒有點名。","The company cites a server processor order from a major US customer it does not name."),
}
# ---- 分析師或研究機構的估計。不和 E 混排，畫面另開一區 ----
# (公司, 0=它的買方／1=它的賣方, 誰估的 中/英, 占比的分母與期間 中/英, 網址, [(對方, 數字 中, 英)])
EST = [
 ("台積電",0,"摩根大通（科技新報轉述）","JPMorgan, via TechNews","占台積電 2026 年營收","of TSMC’s 2026 revenue","https://finance.technews.tw/2026/12/24/about-70-of-tsmcs-revenue-comes-from-u-s-clients",
  [("nvda","22%","22%"),("aapl","16%","16%"),("amd","11%","11%"),("avgo","約 7%","about 7%"),("qcom","約 7%","about 7%"),("intel","約 7%","about 7%"),("聯發科","約 7%","about 7%")]),
 ("nvda",0,"Epoch AI（綜合彭博、Omdia 等估計）","Epoch AI, combining Bloomberg, Omdia and other estimates","占輝達 2025 年資料中心營收","of NVIDIA’s 2025 data center revenue","https://epoch.ai/data/ai-chip-owners-documentation/methodology",
  [("msft","約 21%","about 21%"),("meta","約 13%","about 13%"),("amzn","約 9%","about 9%"),("goog","約 9%","about 9%"),("orcl","7% 到 8%，可信度較低","7–8%, low confidence")]),
 ("hynix",0,"業界推測（韓國經濟日報報導）","Industry inference, via Hankyung","占 SK 海力士 2026 年 1–9 月營收；占比是公司公布的「客戶 A」，認定是輝達則是推測","of SK hynix’s Jan–Sep 2026 revenue. The share is the company’s “Customer A”; that it is NVIDIA is inferred","https://www.hankyung.com/article/2026111603647",[("nvda","14.8%","14.8%")]),
 ("hynix",0,"里昂證券（韓國 Global Economic 報導）","CLSA, via Global Economic","占 SK 海力士 2026 年 HBM（AI 用高頻寬記憶體）營收","of SK hynix’s 2026 HBM revenue","https://www.g-enews.com/article/World/2026/12/2026120621080257129a1f309431_1",[("nvda","最高約 70%","up to about 70%")]),
 ("nvda",1,"瑞銀（SiliconAnalysts 轉述）","UBS, via SiliconAnalysts","占輝達 Rubin 平台所用 HBM4 記憶體","of the HBM4 memory for NVIDIA’s Rubin platform","https://siliconanalysts.com/analysis/hbm4-market-share-race-2026",[("hynix","約 70%","about 70%")]),
]
O["orcl"] = ("甲骨文","Oracle")
# 來源沒寫交易品項時，改列賣方的主要業務，畫面會註明。地圖上的公司直接用地圖裡的業務說明，這裡只補其他公司
PM = {
 "qcom":("手機與連網晶片","Phone and connectivity chips"),"avgo":("網路與無線通訊晶片","Networking and wireless chips"),"amd":("處理器","Processors"),"kyo":("陶瓷零件與封裝材料","Ceramic parts and packages"),
 "accretech":("晶圓切割與測試設備","Wafer dicing and probing machines"),"bizl":("線材、連接器與設備組裝","Cables, connectors and equipment assembly"),"szb":("設備零件（遠端電漿源等）","Tool parts such as remote plasma sources"),
 "aes":("高純度氣體輸送系統","High-purity gas delivery systems"),"coredux":("氣體、液體與真空輸送零件","Gas, liquid and vacuum transfer parts"),"cortec":("金屬加工、機架與無塵室組裝","Metal fabrication, frames and cleanroom assembly"),"frencken":("精密機械模組代工","Precision mechanical modules"),
 "fujikin":("閥門與氣體控制零件","Valves and gas control parts"),"gltechno":("石英零件與分析儀器","Quartz parts and analytical instruments"),"jabil":("電子代工","Electronics manufacturing"),"khi":("晶圓搬運機器人等機械","Wafer-handling robots and other machinery"),"msft":("軟體與雲端服務","Software and cloud services"),
 "rockwell":("工業自動化控制設備","Industrial automation controls"),"sam":("精密零件與設備組裝","Precision parts and equipment assembly"),"celestica":("電子代工","Electronics manufacturing"),"texon":("半導體自動化設備","Semiconductor automation equipment"),"toto":("靜電吸盤（固定晶圓的陶瓷零件）","Electrostatic chucks, ceramic parts that hold wafers"),
 "easys":("控制櫃的機械與電氣安裝","Mechanical and electrical assembly of control cabinets"),"cryowest":("低溫輸送設備與不鏽鋼焊接件","Cryogenic transfer equipment and stainless-steel weldments"),"venture":("電子代工","Electronics manufacturing"),"inficon":("真空量測與氣體分析儀器","Vacuum gauges and gas analysers"),
 "tck":("碳化矽與石墨零件","Silicon carbide and graphite parts"),"times":("射頻同軸電纜","Radio-frequency coaxial cables"),
}
# 每份來源是哪家公司寫的（或整理自哪家公司的文件）。不在這裡的是媒體報導或政府文件
AU = dict(nv10k="nvda",nvnov="nvda",nv800="nvda",amd="amd",qcom="qcom",dell="dell",aapl="aapl",tsm25="台積電",tsm26="台積電",ase25="日月光投控",mtk2n="聯發科",ifx="ifx",gwmu="mu",ptimu="mu",asml="asmlg",ss3q="samsung",
 tel26="tel",adv25="advt",scr25="screen",kok24="kokusai",kokold="kokusai",tok25="tok",sum25="sumco",kio26="kioxia",wafar="siltronic",lam26="lam",kla26="kla",amt24="amat",euv="hynix",intel26="intel",cxm="cxmt",
 amkr="amkor",fn="fabrinet",entg="entg",qn="qnity",form="form",form25="form",qrvo="qrvo",crus="crus",swks="swks",ferro="ferro",ichr="ichr",uctt="uctt",crwv="crwv",hpq="hpq",acls="acls",intc25="intel",intc10k="intel",
 amatsup="amat",lamsup="lam",tisup="accretech",plxs="plxs",ti19="ti",bizl="bizl",qnase="qnity",hsc="hemlock",skhs="hynix",szb="szb",jieli="jieli",guanli="guanli")
def build(names):
    import deals; O.update(deals.X)
    ks = {n: i for i, n in enumerate(names)}; ok = list(O); sk = list(SRC); out = []
    def ref(k): return ks[k] if k in ks else len(names) + ok.index(k)
    assert len({(a, b) for a, b, *_ in E}) == len(E), "重複關係"
    for a, b, z, e, s, *q in E: out.append([ref(a), ref(b), z, e, sk.index(s)] + list(q[0] if q else []))
    used = {x for a, b, *_ in E for x in (a, b)}; assert used <= set(O) | set(names)
    assert {q[4] for q in E} <= set(SRC); assert set(N) <= set(names)
    return dict(o=[O[k] for k in ok], rs=[list(SRC[k])+[ref(AU[k]) if k in AU else -1] for k in sk], rel=out, pm={ref(k): v for k, v in PM.items()}, est=[[ref(a),k,z,e,dz,de,u,[[ref(c),x,y] for c,x,y in it]] for a,k,z,e,dz,de,u,it in EST], deal=deals.build(ref), note={ks[k]: v for k, v in N.items()})
