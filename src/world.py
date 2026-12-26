"""世界地圖的公司圖層。產生 world.json：每個階段、每個國家兩端列哪些公司，以及營收和各期揭露的大客戶占比。
用法：先跑 companies.py 產生 tw.json，再 python3 world.py tw.json data.json world.json
排序依據：各公司最近一期公開營收，除以該期月數，再換成美元。這不是公司的進出口金額，各國沒有公布那種資料。
匯率：聯準會 G.5 月均價，2026 年 7 到 9 月三個月簡單平均。"""
import json, sys
import relations as R
FX = {"USD":1, "TWD":(32.2168+32.0229+31.7381)/3, "KRW":(1486.0132+1403.2186+1359.2090)/3, "JPY":(162.3295+158.8476+156.4171)/3, "CNY":(6.7757+6.7361+6.7084)/3, "EUR":3/(1.1423+1.1594+1.1505)}  # 每 1 美元
Q="2026 年 7–9 月","Jul–Sep 2026"
# 公司: 業務中文, 英文, 營收(幣別, 十億, 月數, 期間中文, 英文, 口徑中文, 英文, 來源網址)
def r(c,v,m=3,p=Q,k=("全公司","company-wide"),u=""): return dict(c=c,v=v,m=m,p=p,k=k,u=u)
W = {
 "台積電":("晶圓代工、先進封裝","Foundry and advanced packaging",r("TWD",1494.24,u="https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm")),
 "聯電":("成熟製程晶圓代工","Mature-node foundry",r("TWD",74.24,u="https://finance.technews.tw/2026/10/28/umcs-third-quarter-revenue-hit-a-record-high-of-nt74-24-billion/")),
 "日月光投控":("封裝與測試","Packaging and testing",r("TWD",244.161,u="https://finance.technews.tw/2026/10/29/ase-technology-holding-co-ltd-reported-a-record-high-third-quarter-profit-with-eps-of-nt6-13/")),
 "聯發科":("手機與連網晶片設計","Phone and connectivity chip design",r("TWD",168.0,u="https://statementdog.com/news/17861")),
 "鴻海":("AI 伺服器、手機組裝","AI servers and phone assembly",r("TWD",3015.634,u="https://statementdog.com/news/18049")),
 "環球晶":("矽晶圓","Silicon wafers",r("TWD",14.87,u="https://wantrich.chinatimes.com/news/20261104900031-420101")),
 "台勝科":("矽晶圓","Silicon wafers",r("TWD",3.984,u="https://ec.ltn.com.tw/article/breakingnews/5638591")),
 **{k:(z,e,None) for k,z,e in [("南亞科","DRAM 記憶體","DRAM memory"),("力積電","晶圓代工、記憶體","Foundry and memory"),("合晶","矽晶圓","Silicon wafers"),("廣達","AI 伺服器、筆電","AI servers and laptops"),("緯創","AI 伺服器、電腦","AI servers and computers"),("台達電","電源與散熱","Power supplies and cooling")]},
 "wpg":("半導體通路商","Chip distributor",r("TWD",507.93,u="https://www.wpgholdings.com/news/detail/zhtw/revenue/26049")),
 "wt":("半導體通路商","Chip distributor",r("TWD",597.3,u="https://ec.ltn.com.tw/article/breakingnews/5630705")),
 "supreme":("記憶體通路商","Memory distributor",r("TWD",183.649,u="https://uanalyze.com.tw/articles/5649556757")),
 "hktt":("三星公布的前五大客戶之一","One of Samsung’s five largest customers",None),
 "samsung":("記憶體、代工、手機","Memory, foundry and phones",r("KRW",356335.8,9,("2026 年 1–9 月","Jan–Sep 2026"),("半導體事業","chip division"),"https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_3Q_Interim_Report.pdf")),
 "hynix":("DRAM、HBM、快閃記憶體","DRAM, HBM and flash memory",r("KRW",104615.5,u="https://www.sec.gov/Archives/edgar/data/0002120882/000119312526461909/d166755d6k.htm")),
 "mu":("DRAM、HBM、快閃記憶體","DRAM, HBM and flash memory",r("USD",63.613,3,("2026 年 9 月至 12 月 3 日","September to December 3, 2026"),u="https://last10k.com/sec-filings/mu/0000723125-26-000044.htm")),
 "smic":("晶圓代工","Foundry",r("USD",3.19,u="https://hao.cnyes.com/post/282573")),
 "huahong":("成熟製程晶圓代工","Mature-node foundry",r("USD",.987,u="https://www.thestandard.com.hk/innovation/article/347641/Hua-Hong-Q3-profit-jumps-147pc-on-AI-driven-demand")),
 "cxmt":("DRAM 記憶體","DRAM memory",r("CNY",118.71,u="https://www.storagenewsletter.com/2026/12/02/cxmt-fiscal-3q26-financial-results/")),
 "ymtc":("快閃記憶體","Flash memory",r("CNY",47.042,3,("2026 年 1–3 月","Jan–Mar 2026"),u="https://pdf.dfcfw.com/pdf/H2_AN202608211828282178_1.pdf")),
 "jcet":("封裝與測試","Packaging and testing",None),
 "amkor":("封裝與測試","Packaging and testing",None),
 "kioxia":("快閃記憶體","Flash memory",r("JPY",2480,u="https://xenospectrum.com/en/nand-top5-revenue-price-driven/")),
 "renesas":("車用與工業晶片","Automotive and industrial chips",r("JPY",435.2,u="https://www.renesas.com/en/about/newsroom/renesas-reports-financial-results-third-quarter-ended-september-30-2026")),
 "sony":("影像感測器、電子產品","Image sensors and electronics",None),
 "murata":("電子零件","Electronic components",None),
 "intel":("處理器、晶圓代工","Processors and foundry",r("USD",16.513,u="https://www.intc.com/news-events/press-releases/detail/1786/intel-reports-third-quarter-2026-financial-results")),
 "ti":("類比晶片","Analog chips",r("USD",6.055,u="https://www.shacknews.com/article/151104/texas-instruments-txn-q3-2026-earnings-results")),
 "nvda":("AI 晶片設計","AI chip design",r("USD",115.8,3,("2026 年 8–10 月","Aug–Oct 2026"),u="https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027")),
 "aapl":("手機、電腦","Phones and computers",r("USD",114.5,u="https://www.mactrast.com/2026/11/apple-posts-fiscal-q4-2026-results-30-7b-profit-on-114-5b-revenue/")),
 "ifx":("車用與功率晶片","Automotive and power chips",r("EUR",4.71,u="https://www.newsquawk.com/headlines/infineon-ifx-gy-q4-2026-eur-revenue-471bln-exp-471bln-adj-eps-060-prev-034-yy")),
 "lenovo":("電腦、伺服器","Computers and servers",r("USD",30.2,u="https://news.lenovo.com/pressroom/press-releases/q2-fy-2026-27/")),
 "xiaomi":("手機、汽車","Phones and cars",r("CNY",107.2,u="https://thenextweb.com/news/xiaomi-q3-2026-earnings-profit-falls-memory-costs-ev-ai-loss")),
 "byd":("電動車、電子代工","Electric cars and contract manufacturing",r("CNY",221.5,u="https://www.newsquawk.com/headlines/byd-1211-hk-q3-2026-cny-net-profit-1002bln-exp-1208bln")),
 "luxshare":("電子組裝","Electronics assembly",None),
 "asmlg":("微影設備","Lithography tools",r("EUR",11.7,u="https://techpowerup.com/353702/asml-shipments-to-china-surge-to-23-of-system-sales-in-q3-2026")),
 "asmi":("成膜設備","Deposition tools",None),
 "amat":("成膜、蝕刻等設備","Deposition, etch and other tools",r("USD",10.409,3,("2026 年 8–10 月","Aug–Oct 2026"),u="https://fourweekmba.com/ai-applied-materials-china-share-falls-to-25-as-taiwan-leads/")),
 "lam":("蝕刻、成膜設備","Etch and deposition tools",r("USD",8.219,u="https://www.trivano.com/persbericht/lam-research-corporation-reports-financial-results-for-the-quarter-ended-september-27-2026-769362.html")),
 "kla":("檢測設備","Inspection tools",r("USD",4.14,u="https://iconnect007.com/article/152197/kla-reports-q1-fy2027-revenue-of-414-billion-exceeding-guidance/152194/milaero")),
 "tel":("塗布顯影、蝕刻等設備","Coater, etch and other tools",r("JPY",1667.455,6,("2026 年 4–9 月","Apr–Sep 2026"),u="https://xenospectrum.com/en/chip-equipment-q3-2026-china-share/")),
 "advt":("測試設備","Test equipment",r("JPY",477.7,u="https://fourweekmba.com/ai-advantest-raises-profit-forecast-14-after-a-record-quarter/")),
 "screen":("清洗設備","Cleaning tools",r("JPY",186.6,u="https://quartr.com/events/screen-holdings-co-ltd-7735-q2-2027_F9tkqQ5L")),
 "kokusai":("成膜設備","Deposition tools",None),"disco":("切割研磨設備","Dicing and grinding tools",None),"lasertec":("光罩檢測設備","Mask inspection tools",None),
 "hanmi":("HBM 接合設備","HBM bonding tools",r("KRW",181.014,u="https://stockhub.kr/en/insights/view_1793321705501_cll9by284-hanmi-semiconductor-2026-q3-earnings")),
 "naura":("蝕刻、成膜設備","Etch and deposition tools",r("CNY",11.31,u="https://www.trendforce.com/news/2026/11/04/news-chinas-chip-tool-3q26-earnings-diverge-naura-sales-up-just-1-acm-profit-sinks-86-whats-behind-the-divide/")),
 "seh":("矽晶圓（信越化學集團）","Silicon wafers (Shin-Etsu Chemical group)",r("JPY",279.2,3,("2026 年 4–6 月","Apr–Jun 2026"),("信越化學電子材料部門","Shin-Etsu Chemical electronics materials"),"https://finance.technews.tw/2026/07/27/shin-etsu-chemical-electronic-materials-profit-hits-record-high/")),
 "sumco":("矽晶圓","Silicon wafers",r("JPY",117.5,u="https://quartr.com/events/sumco-corporation-3436-q3-2026_F9MgabgZ")),
 "siltronic":("矽晶圓","Silicon wafers",r("EUR",.3554,u="https://quartr.com/events/siltronic-ag-waf-q3-2026_oqdaFd8i")),
 "skt":("矽晶圓","Silicon wafers",None),
 "nsig":("矽晶圓","Silicon wafers",r("CNY",1.319,u="https://stock.10jqka.com.cn/20261031/c681321206.shtml")),
 "tok":("光阻","Photoresist",r("JPY",217.524,9,("2026 年 1–9 月","Jan–Sep 2026"),u="https://quartr.com/events/tokyo-ohka-kogyo-co-ltd-4186-q3-2026_Feyfdz0a")),
 "jsr":("光阻","Photoresist",None),"fuji":("光阻、影像","Photoresist and imaging",None),"dongjin":("光阻","Photoresist",None),
 "qnity":("光阻、研磨材料（原杜邦電子事業）","Photoresist and polishing materials (formerly DuPont electronics)",r("USD",.797,k=("半導體部門","semiconductor segment"),u="https://www.morningstar.com/news/business-wire/20261104146751/qnity-reports-third-quarter-2026-results-raises-full-year-financial-guidance")),
 "wacker":("多晶矽、化學品","Polysilicon and chemicals",r("EUR",.225,k=("多晶矽部門","polysilicon division"),u="https://www.indianchemicalnews.com/general/lite/wacker-nearly-doubles-q3-earnings-as-cost-cutting-drive-delivers-217-million-ebitda-32450")),
 "hemlock":("多晶矽","Polysilicon",None),"ocih":("多晶矽","Polysilicon",None),"tokuyama":("多晶矽","Polysilicon",None),
 "sibelco":("高純度石英砂","High-purity quartz sand",None),"tqc":("高純度石英砂","High-purity quartz sand",None),"pq":("石英砂、坩堝","Quartz sand and crucibles",None),
 "tosohq":("石英零件","Quartz parts",None),"seq":("石英坩堝與零件","Quartz crucibles and parts",None),"heraeus":("石英玻璃","Quartz glass",None),
}
# 各期揭露的買方或賣方占比：公司 -> [期間中, 英, 內容中, 英, 來源網址]。最新的在前
_ss="https://images.samsung.com/is/content/samsung/assets/global/ir/docs/"
_mt="https://www.mt.co.kr/en/industry/2026/11/16/2026111616522964804"
_mu="https://fourweekmba.com/ai-microns-top-customer-was-17-of-sales-now-none-tops-10/"
_am="https://www.autobound.ai/companies/applied-materials/10-k"
_ts="https://investor.tsmc.com/static/annualReports/2025/english/pdf/2025_tsmc_ar_e_ch5.pdf"
five=lambda a,b:(a,b)
H = {
 'advt':[('至 2026 年 3 月止年度', 'Year to March 2026', '輝達 20.2%、台積電 11.1%，三星低於 10%', 'NVIDIA 20.2%, TSMC 11.1%; Samsung fell below 10%', 'https://edinetdb.jp/company/E01950/text?fy=2026'), ('至 2025 年 3 月止年度', 'Year to March 2025', '台積電 12.3%、三星 10.6%', 'TSMC 12.3%, Samsung 10.6%', 'https://edinetdb.jp/company/E01950/text?fy=2026')],
 'screen':[('至 2026 年 3 月止年度', 'Year to March 2026', '台積電 14.6%', 'TSMC 14.6%', 'https://edinetdb.jp/company/E02288/text?fy=2026'), ('至 2025 年 3 月止年度', 'Year to March 2025', '台積電 14.3%', 'TSMC 14.3%', 'https://edinetdb.jp/company/E02288/text?fy=2026')],
 'kokusai':[('至 2026 年 3 月止年度', 'Year to March 2026', '三星 21.8%、台積電 13.4%，長鑫低於 10%', 'Samsung 21.8%, TSMC 13.4%; CXMT fell below 10%', 'https://edinetdb.jp/company/E37488/text?fy=2026')],
 "samsung":[("2026 年第三季報告","3Q 2026 report","Alphabet、亞馬遜、蘋果、Hong Kong Techtronics、至上電子，合計約 24%（依字母排列，沒有各家占比）","Alphabet, Amazon, Apple, Hong Kong Techtronics, Supreme Electronics: about 24% together, listed alphabetically without individual shares",_ss+"2026_3Q_Interim_Report.pdf"),
   ("2026 年上半年","First half of 2026","同樣五家，合計約 25%","The same five, about 25% together","https://www.trendforce.com/news/2026/08/17/news-samsung-sk-hynix-1h26-chip-facility-investment-up-35-nvidia-not-among-samsungs-top-five-customers/"),
   ("2026 年第一季","1Q 2026","同樣五家，合計約 23%","The same five, about 23% together",_ss+"2026_1Q_Interim_Report.pdf"),
   ("2025 年全年","2025","Alphabet、蘋果、德國電信、一家香港公司、至上電子，合計約 15%","Alphabet, Apple, Deutsche Telekom, a Hong Kong firm, Supreme Electronics: about 15% together","https://www.trendforce.com/news/2026/03/12/news-google-makes-first-appearance-in-samsungs-top-five-clients-in-2025-amid-soaring-tpu-demand/")],
 "hynix":[("2026 年第三季","3Q 2026","客戶 A 約 16.6%，客戶 B 約 6.4%（媒體用累計數相減算出，公司沒有具名）","Customer A about 16.6%, customer B about 6.4%. The press derived these from cumulative figures; the company names neither",_mt),
   ("2026 年 1–9 月","Jan–Sep 2026","客戶 A 14.79%，客戶 B 10.08%。業界認為 A 是輝達","Customer A 14.79%, customer B 10.08%. The industry believes A is NVIDIA",_mt),
   ("2025 年 1–9 月","Jan–Sep 2025","客戶 A 26.98%","Customer A 26.98%","https://fourweekmba.com/ai-sk-hynixs-top-buyer-seen-as-nvidia-paid-35-trillion-won/"),
   ("2025 年上半年","First half of 2025","一家客戶約 27%","One customer, about 27%","https://www.trendforce.com/news/2025/08/18/news-nvidia-reportedly-drives-27-of-sk-hynix-revenue-in-1h25")],
 "nvda":[("2026 年 8–10 月","Aug–Oct 2026","三家直接客戶各占 14%、11%、11%，沒有具名","Three direct customers: 14%, 11%, 11%, not named","https://fourweekmba.com/ai-nvidia-top-3-direct-customers-36-percent-q3-revenue/")],
 "mu":[("2026 年 9 月至 12 月 3 日","September to December 3, 2026","沒有客戶達到 10%","No customer reached 10%",_mu),("至 2026 年 5 月的九個月","Nine months to May 2026","一家客戶 10%，沒有具名","One customer 10%, not named",_mu),("至 2026 年 2 月的六個月","Six months to February 2026","一家客戶 13%","One customer 13%",_mu),("2025 年 9–11 月","Sep–Nov 2025","一家客戶 17%","One customer 17%",_mu)],
 "台積電":[("2025 年","2025","客戶 A 19%、客戶 B 17%；三家供應商占採購 26%、19%、10%，都沒有具名","Customer A 19%, customer B 17%. Three suppliers took 26%, 19% and 10% of purchases. None is named",_ts),("2024 年","2024","客戶 B 22%、客戶 A 12%","Customer B 22%, customer A 12%",_ts)],
 "smic":[("2025 年","2025","最大客戶 8.0%，前五大客戶合計 35.8%；前五大原料供應商占原料採購 25.7%，都沒有具名","Largest customer 8.0%, top five 35.8%. Top five material suppliers took 25.7% of material purchases. None is named","https://www.hkexnews.hk/listedco/listconews/sehk/2026/0326/2026032601294.pdf")],
 "cxmt":[("2025 年上半年","First half of 2025","前五大客戶合計 59.99%，多為通路商，沒有具名；前五大原料供應商合計 24.42%","Top five customers 59.99%, mostly unnamed distributors. Top five material suppliers 24.42%","https://news.mydrivers.com/1/1095/1095844.htm")],
 "ymtc":[("2026 年第一季","1Q 2026","前五大客戶合計 54.34%，沒有具名；最大供應商（代號 B）占採購 23.04%","Top five customers 54.34%, not named. The largest supplier, coded B, took 23.04% of purchases","https://pdf.dfcfw.com/pdf/H2_AN202608211828282178_1.pdf"),("2025 年","2025","前五大客戶合計 51.65%；前五大供應商合計 24.01%","Top five customers 51.65%, top five suppliers 24.01%","https://pdf.dfcfw.com/pdf/H2_AN202608211828282178_1.pdf")],
 "amat":[("2026 會計年度","Fiscal 2026","三家客戶各占約 20%、15%、11%，查到的資料沒有具名","Three customers: about 20%, 15%, 11%, not named in the sources read",_am),("2025 會計年度","Fiscal 2025","兩家客戶各占 19%、15%","Two customers: 19%, 15%",_am)],
 "lam":[("至 2026 年 6 月止年度","Year to June 2026","四家客戶各占約 16%、15%、12%、12%。公司點名美光、三星、SK 海力士、台積電為最主要客戶，但沒有說明哪家對應哪個比例","Four customers: about 16%, 15%, 12%, 12%. Lam names Micron, Samsung, SK hynix and TSMC as its main customers but does not match names to shares","https://tickerscout.ai/lrcx/fy26/")],
 "tel":[("至 2026 年 3 月止年度","Year to March 2026","三星 15.1%、台積電 12.9%","Samsung 15.1%, TSMC 12.9%","https://edinetdb.jp/company/E02652/text?fy=2026"),("至 2025 年 3 月止年度","Year to March 2025","三星 11.8%、台積電 11.5%","Samsung 11.8%, TSMC 11.5%","https://edinetdb.jp/company/E02652/text?fy=2026")],
 "tok":[("2025 年","2025","台積電 33.6%","TSMC 33.6%","https://edinetdb.jp/company/E00854/text?fy=2025"),("2024 年","2024","台積電 30.4%","TSMC 30.4%","https://edinetdb.jp/company/E00854/text?fy=2025")],
 "kioxia":[("至 2026 年 3 月止年度","Year to March 2026","蘋果 20.4%，其他客戶都不到 10%","Apple 20.4%; no other customer reached 10%","https://edinetdb.jp/company/E35948/text?fy=2026"),("至 2025 年 3 月止年度","Year to March 2025","蘋果 17.6%、Sandisk 11.6%、戴爾 10.0%","Apple 17.6%, Sandisk 11.6%, Dell 10.0%","https://edinetdb.jp/company/E35948/text?fy=2026")],
 "sumco":[("2025 年","2025","住友商事 27.0%。它是貿易商，看不出最後賣給哪家晶圓廠","Sumitomo Corporation 27.0%. It is a trading house, so the final chipmaker is not visible","https://edinetdb.jp/company/E02103/text?fy=2025"),("2024 年","2024","住友商事 24.8%","Sumitomo Corporation 24.8%","https://edinetdb.jp/company/E02103/text?fy=2025")],
 "supreme":[("2026 年 4 月報導","April 2026 report","七成以上營收來自三星記憶體","More than 70% of revenue comes from Samsung memory","https://www.digitaltoday.co.kr/en/view/47116/samsung-electronics-57-trillion-won-earnings-clue-emerges-in-taiwan-as-memory-distributor-posts-record-sales")],
}
fabTW="台積電 mu 聯電 南亞科 力積電".split(); fabKR="samsung hynix".split(); fabCN="cxmt ymtc smic huahong samsung hynix".split(); fabUS="mu intel ti samsung 台積電".split(); fabSG="mu 聯電".split()
wafCN=["nsig"]
# [階段][出口端 M／進口端 U][國家] -> 公司。列的是在當地有主要據點、且做這個階段生意的公司，總部可能在別國
P = [
 dict(M=dict(USA="sibelco tqc",NOR="tqc",CHN="pq"),U=dict(NOR="tqc",JPN="seq tosohq",DEU="heraeus",CHN="pq")),
 dict(M=dict(DEU="wacker",USA="hemlock wacker",JPN="tokuyama",MYS="ocih"),U=dict(JPN="seh sumco",TWN="環球晶 台勝科 合晶",KOR="skt",DEU="siltronic",SGP="siltronic",CHN="nsig")),
 dict(M=dict(JPN="seh sumco 環球晶",KOR="skt",TWN="環球晶 台勝科 合晶",SGP="siltronic",CHN="nsig",USA="環球晶 siltronic"),U=dict(TWN=fabTW,KOR=fabKR,CHN=fabCN,USA=fabUS,SGP=fabSG,JPN="kioxia sony renesas mu")),
 dict(M=dict(JPN="tok jsr fuji",KOR="dongjin",USA="qnity"),U=dict(TWN=fabTW,KOR=fabKR,CHN=fabCN,USA=fabUS,SGP=fabSG,DEU="ifx",FRA="")),
 dict(M=dict(JPN="tel advt screen kokusai disco lasertec",NLD="asmlg asmi",USA="amat lam kla",KOR="hanmi",SGP="amat",MYS="lam"),U=dict(TWN=fabTW,KOR=fabKR,CHN=fabCN,USA=fabUS,SGP=fabSG)),
 dict(M=dict(TWN="台積電 日月光投控 聯發科 mu 聯電",KOR="samsung hynix amkor",CHN="cxmt ymtc smic jcet samsung hynix",SGP="mu 聯電",VNM="samsung intel amkor",MYS="intel ifx 日月光投控",JPN="kioxia mu renesas sony",USA="mu intel ti"),
      U=dict(HKG="wt wpg supreme hktt",CHN="鴻海 lenovo byd xiaomi luxshare",TWN="鴻海 廣達 緯創 日月光投控 台積電",KOR="samsung hynix amkor",VNM="samsung 鴻海 luxshare intel",JPN="sony renesas murata",SGP="mu",USA="nvda aapl intel")),
]
def main(tw, data, out):
    T=json.load(open(tw)); D=json.load(open(data)); nT=len(T["co"]); names=[c["z"] for c in T["co"]]; ok=list(R.O)
    ix=lambda k: names.index(k) if k in names else nT+ok.index(k)
    co={}
    for k,(z,e,q) in W.items():
        if q is None and k in names:   # 沒取得單季數字的台灣公司，用證交所 1 至 11 月累計
            q=r("TWD",T["co"][ix(k)]["r"]/10,11,("2026 年 1–11 月","Jan–Nov 2026"),u="https://openapi.twse.com.tw/")
        co[ix(k)]=dict(b=[z,e],**({} if q is None else dict(c=q["c"],v=q["v"],p=q["p"],k=q["k"],u=q["u"],s=round(q["v"]/FX[q["c"]]/q["m"]*1000,1),us=round(q["v"]/FX[q["c"]],3))))
    for k,h in H.items(): co[ix(k)]["h"]=h
    pl=[]
    for st in P:
        o={}
        for side in "MU":
            for c,ks in st[side].items():
                ks=ks.split() if isinstance(ks,str) else ks
                assert set(ks)<=set(W),(c,set(ks)-set(W))
                o[side+c]=sorted((ix(k) for k in ks),key=lambda i:-co[i].get("s",-1))
        pl.append(o)
    miss=[(i,a+">"+b) for i,s in enumerate(D["st"]) for a,b,_ in s["f"] if not pl[i].get("M"+a) and not pl[i].get("U"+b)]
    cnt=[[len(pl[i].get("M"+a,[])+pl[i].get("U"+b,[])) for a,b,_ in s["f"]] for i,s in enumerate(D["st"])]
    al={ix(a):names.index(b) for a,b in (("mu","台灣美光"),("asmlg","ASML 台灣"))}
    json.dump(dict(co=co,pl=pl,al=al),open(out,"w"),ensure_ascii=False,separators=(",",":"))
    print(len(co),"家；兩端都沒有公司的流向",miss); print("每條流向的公司數",cnt)
    for c in "TWD KRW JPY CNY EUR".split(): print(c, round(FX[c],4))
if __name__=="__main__": main(*sys.argv[1:4])
