# 一顆晶片的環球旅程

**[打開互動地圖](https://seanchu01.github.io/chip-journey-map/#zh)** · [English README](README.md)

這是一張會動的世界地圖，畫出一顆晶片背後的國際貿易。它從石英走到晶片，共六個階段，接著看 2017 到 2024 年的晶片貿易變化、俄羅斯的晶片從哪裡來，以及 2025 年中國進口紀錄的大轉折。點一條貿易流，或放大台灣，可以看到有哪些公司，以及它們向誰買、賣給誰。

![地圖的晶片階段](docs/screenshot-en.png)

## 引用數字之前

- **「2025 大搬家」用的是中國申報的進口。** 其他幾幕用的是調和過買賣雙方紀錄的 BACI，兩者不能接成同一條趨勢。2025 年 5 月的轉折和原產地填法改變的時間吻合，但只看時間不能當作證明。
- **公司依營收排序，不是依它在那條貿易流裡的交易額。** 各國都沒有公布這麼細的公司資料。
- **買方和賣方名單不完整。** 只收公開來源有具名的關係。空白代表沒查到，不代表沒有交易。
- **每筆資料的可靠程度不同，都有標示。** 公司文件、媒體報導和分析師估計分開標。分析師估計是從新聞轉述讀到的，沒有讀到原始報告。
- **「台灣」用的是「其他亞洲」這個代碼**，內容幾乎都是台灣。它的 2024 年晶片出口比申報值高約 35%，看趨勢比看單一金額可靠。
- **同一顆晶片可能被計算多次**，因為製造、封裝、測試之間常要跨國運送。

完整的限制和來源在網頁最下方。

## 資料來源

| 用途 | 來源 |
|---|---|
| 2017–2024 年貿易流向 | [CEPII BACI](https://www.cepii.fr/DATA_DOWNLOAD/baci/doc/baci_webpage.html) HS17，202601 版，採 Etalab Open Licence 2.0。參考文獻：Gaulier, G. and Zignago, S. (2010), *BACI: International Trade Database at the Product-Level. The 1994-2007 Version*, CEPII Working Paper 2010-23 |
| 2024 年中國晶片進口、美國對中國出口 | 來源：[UN Comtrade](https://comtradeplus.un.org/)。2024 年進口已和中國海關的人民幣金額核對 |
| 2025 年中國晶片進口 | [中國海關總署](http://stats.customs.gov.cn/)，HS 8542 |
| 台灣公司營收 | [台灣證券交易所](https://openapi.twse.com.tw/)、[櫃買中心](https://www.tpex.org.tw/openapi/) |
| 2026 年台灣上市櫃公司設備採購公告 | 來源：[公開資訊觀測站](https://mops.twse.com.tw/mops/#/web/t05st01)「重大訊息」 |
| 2026 年韓國上市公司供貨合約公告 | 來源：韓國金融監督院 [DART](https://dart.fss.or.kr/) |
| 買賣方和其他公司資料 | 年報、供應商名單和新聞報導，網頁上每筆旁邊有連結 |
| 匯率 | [美國聯準會 G.5](https://www.federalreserve.gov/releases/g5/20261001/)，2026 年 7 到 9 月平均 |
| 地圖輪廓 | [Natural Earth](https://www.naturalearthdata.com/)（經由 world-atlas）、[taiwan-atlas](https://github.com/dkaoster/taiwan-atlas) |

網頁上每一筆單筆交易都標明來源。台灣的寫出股票代號、公告日期和當天第幾則，可以到公開資訊觀測站查到原文。韓國的附 DART 受理號和原文連結。每組買賣方只列金額最大的一則，並註明共有幾則。如果你是資料發布單位，希望更正或撤下內容，請開 issue 告訴我。

這裡只放地圖上畫出來的總額和最大流向，沒有放原始貿易資料庫。

## 使用方式

用瀏覽器打開 `web/index.html` 就能看，不用安裝。按「複製連結」可以分享眼前的畫面，包含階段、貿易流、年份、公司和語言。短網址也能用：`#zh-2025`、`#en-2025`、`#zh-taiwan`。

要修改網頁，先改 `src/template.html` 或 JSON 資料檔，再執行：

```
sh src/build.sh
```

各檔案的用途見[英文說明](README.md#use-it)。

## 授權

程式採 [MIT 授權](LICENSE)。原始統計、公告和報導的權利屬於發布單位。地圖輪廓的授權見 [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt)。

這是獨立製作的專案，和地圖上的公司或機構沒有關係，內容也不是投資建議。
