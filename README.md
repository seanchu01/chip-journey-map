# A chip's journey around the world

**[Open the interactive map](https://seanchu01.github.io/chip-journey-map/#en)** · [中文版 README](README.zh-TW.md)

An animated map of the trade behind a computer chip. It follows six stages, from quartz to finished chips, then shows how chip trade changed from 2017 to 2024, where Russia's chips come from, and what happened to China's import records in 2025. You can click a trade flow, or zoom into Taiwan, to see the companies involved and who they buy from and sell to.

![The chips stage of the map](docs/screenshot-en.png)

## Before you quote a number

- **The 2025 view shows imports as China reported them.** The other views use BACI, which reconciles both sides of each trade, so the two should not be joined into one trend. The turn in May 2025 matches a change in how origin is declared, but the timing alone is not proof.
- **Companies are ranked by revenue, not by what they ship on a route.** No country publishes trade by company in that detail.
- **Buyers and suppliers are incomplete.** Only relationships named in a public source are listed. A blank means nothing was found, not that no trade exists.
- **Labels show how solid each item is.** Company filings, media reports and analyst estimates are marked separately. Analyst estimates were read in news reports, not in the original research.
- **"Taiwan" uses the code "Other Asia, not elsewhere specified"**, which is almost entirely Taiwan. Its 2024 chip exports are about 35% above the reported figure, so trends are more reliable than single amounts.
- **One chip can be counted more than once**, because chips cross borders between fabrication, packaging and testing.

The full list is at the bottom of the page, under limits and sources.

## Sources

| Used for | Source |
|---|---|
| Trade flows, 2017–2024 | [CEPII BACI](https://www.cepii.fr/DATA_DOWNLOAD/baci/doc/baci_webpage.html), HS17, version 202601, under the Etalab Open Licence 2.0. Reference: Gaulier, G. and Zignago, S. (2010), *BACI: International Trade Database at the Product-Level. The 1994-2007 Version*, CEPII Working Paper 2010-23 |
| China's chip imports, 2024, and US exports to China | Source: [UN Comtrade](https://comtradeplus.un.org/). The 2024 imports were checked against China Customs data in yuan |
| China's chip imports, 2025 | [General Administration of Customs of China](http://stats.customs.gov.cn/), HS 8542 |
| Company revenue in Taiwan | [Taiwan Stock Exchange](https://openapi.twse.com.tw/) and [Taipei Exchange](https://www.tpex.org.tw/openapi/) |
| Equipment purchases by listed companies in Taiwan, 2026 | Source: [Market Observation Post System](https://mops.twse.com.tw/mops/#/web/t05st01) (MOPS, 公開資訊觀測站), material information filings |
| Supply contracts of listed companies in South Korea, 2026 | Source: [DART](https://dart.fss.or.kr/), Financial Supervisory Service |
| Buyers, suppliers and other company facts | Annual reports, supplier lists and news reports, linked next to each item on the page |
| Exchange rates | [Federal Reserve G.5](https://www.federalreserve.gov/releases/g5/20261001/), average of July to September 2026 |
| Map outlines | [Natural Earth](https://www.naturalearthdata.com/) via world-atlas, and [taiwan-atlas](https://github.com/dkaoster/taiwan-atlas) |

Every single deal on the page names its source. Taiwanese deals give the stock code, filing date and item number for that day, so the original can be found on MOPS. Korean deals give the DART receipt number and a link. Only the largest filing for each buyer and seller is shown, with the number of filings noted. If you publish one of these sources and want something corrected or removed, please open an issue.

The repository holds only the totals and largest flows drawn on the map, not the original trade databases.

## Use it

Open `web/index.html` in a browser. There is nothing to install. **Copy link** shares the exact view: stage, trade flow, year, company and language. Short links also work: `#en-2025`, `#zh-2025`, `#en-taiwan`.

To change the page, edit `src/template.html` or the JSON files, then run:

```
sh src/build.sh
```

| File in `src/` | What it does |
|---|---|
| `template.html` | The page itself |
| `build.sh` | Puts the data into the page and writes `web/index.html` |
| `relations.py`, `deals.py`, `deals_*.txt` | Buyers, suppliers and single deals, with sources |
| `companies.py` | Companies in Taiwan. Writes `tw.json`. Needs the town and county files from taiwan-atlas |
| `world.py` | Companies on the world map. Writes `world.json` |
| `build_data.py`, `build_shift.py` | Show how `data.json` and `shift.json` were calculated, including the product codes. The original downloads are not included. The outlines in `data.json` were later replaced with a more detailed version, so running `build_data.py` gives coarser coastlines |

The Python scripts need `numpy`, `pandas` and `shapely`. Comments in the code are in Chinese.

## Licence

The code is under the [MIT licence](LICENSE). Rights to the original statistics, filings and reports belong to the organisations that publish them. The licences for the map outlines are in [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt).

This is an independent project. It is not connected with any company or agency named on the map, and it is not investment advice.
