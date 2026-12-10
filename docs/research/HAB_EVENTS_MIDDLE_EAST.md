# HAB events hitting desalination in the Middle East — sourced dataset

**Compiled:** 10 Dec 2026 · **Data:** [`data/hab_events_middle_east.csv`](../../data/hab_events_middle_east.csv) ·
**Stats:** [`data/hab_events_middle_east_stats.json`](../../data/hab_events_middle_east_stats.json) ·
**Builder:** [`data/scripts/build_hab_events.py`](../../data/scripts/build_hab_events.py)

Why this exists: the pitch needs a regional record, not a single anecdote, and the 2026 trend claim
needs numbers that survive a judge asking "where is that from?". Everything below is sourced; rows
are only as strong as their `confidence` and `verification` fields say.

---

## 1. Scope and method

**Scope.** Seawater desalination and coastal water supply in the Gulf Cooperation Council states,
Iran, Iraq, Egypt, Jordan and Yemen. Israeli events are deliberately **out of scope** (project rule:
Israel-free materials), including the September 2026 eastern-Mediterranean bloom that shut five of
six coastal plants — the most recent large desalination outage anywhere, and the one exception worth
knowing about when a judge raises it.

**Method.** English and Arabic news archives, company disclosures to regulators, peer-reviewed
literature, and a live query of IOC-UNESCO's HAEDAT event database. A row is included when a source
names a place and a date (or a bounded period) and describes an impact on a plant, an intake, or the
coastal supply. Each row carries:

- `source_type` — news / peer-reviewed / company disclosure / government
- `confidence` — high (named plant, named date, primary document), medium (reported but thinner), low (aggregate or indirect)
- `verification` — `primary-read` if the cited document was opened and read during compilation, `secondary` if carried from a summary

No number is filled in unless the cited source states it. Empty cells mean "not stated", not zero.

---

## 2. What the record shows

| ID | Date | Country | Site | What happened | Duration / size |
|---|---|---|---|---|---|
| KW-1999-09 | Sep–Oct 1999 | Kuwait | Kuwait Bay | fish kill, markets closed | >6×10⁶ cells/L |
| OM-2008-08-BARKA | 2008–09 | Oman | Barka | plant ceased operations | **55 days** |
| IR-2008-08-HORMUZ | Aug 2008–Apr 2009 | Iran | Hormozgan, Bushehr | intake loading, reduced output | ~8 months |
| AE-2008-11-COAST | Nov 2008–May 2009 | UAE | Fujairah, Ghalilah, Khor Fakkan, SEWA, FEWA, Fujairah 1 | **five plants shut**, others cut output | >8 months, >1,200 km coast, 30–40% output loss, >US$100k/day |
| AE-2008-11-KF | 15 Nov 2008 | UAE | Khor Fakkan SWRO | full shutdown, wells and tankers | resumed 12 Jan 2009 |
| AE-2009-03-QIDFA | 16 Mar 2009 | UAE | Khor Fakkan + Qidfa | both stopped | days |
| AE-2011-REDTIDE | 2011 | UAE | Fujairah coast | neighbouring plants shut | not stated |
| OM-2018-03-BARKA | Feb–Dec 2018 | Oman | Barka 1 | output cut, supply rebalanced | RO 330k + RO 140k losses |
| SA-2021-08-SHUQAIQ | Aug 2021 | Saudi Arabia | Shuqaiq | RO production suspended; second plant cut | **28% of daily production**, 30% cut to Asir and Jazan |
| QA-2023-07-REDPATCH | Jul 2023 | Qatar | offshore | bloom only, no plant impact disclosed | — |
| OM-2023-07-BARKA | 23 Jul 2023 | Oman | Barka IV | pumping and treatment stopped | **28 hours** |
| AE-2023-08-GHALEELA | Aug 2023 | UAE | Ghaleela, Ras Al Khaimah | plant stopped, supply substituted | several days |
| KW-2025-05-BAY | 9 May 2025 | Kuwait | Kuwait Bay beaches | fish kill linked to phytoplankton bloom; no plant outage reported | recurring summer event |

Five things fall out of it:

1. **The Gulf of Oman east coast is the recurring failure point.** Every GCC shutdown in this record
   except Shuqaiq sits on the same stretch of coast: Khor Fakkan, Qidfa, Ghalilah, Ghaleela, Barka.
   That is the geography BloomShield's first pilot should name.
2. **Barka is the proof of recurrence, not a one-off.** 55 days in 2008–09, reduced output and a
   reported RO 330,000 loss in 2018, a 28-hour stop in 2023. One plant, three events, fifteen years.
3. **The 2008–09 bloom is the ceiling case.** Five UAE plants shut, more than 1,200 km of coast,
   more than eight months, production down 30–40% at some plants, and an industry loss above
   US$100,000 a day. If a judge asks "how bad can it get", this is the answer, and it is not
   hypothetical — it is the event the industry rebuilt its pretreatment around.
4. **Shuqaiq is the closest analogue to a Saudi plant today**: RO production suspended, 28% of
   daily production gone, a 30% supply cut to two regions — and it happened in August 2021, not in
   a textbook.
5. **The Red Sea is under-recorded.** One Saudi event in this dataset, versus seven in the Gulf of
   Oman / Arabian Gulf. That is a reporting gap as much as a risk gap, and it is worth saying out
   loud rather than implying the Red Sea is safer.

### How recent is the record?

- **Newest plant-level GCC event: July–August 2023.** Barka IV stopped for 28 hours on 23–24 July
  2023 (company disclosure), and Ghaleela in Ras Al Khaimah stopped for several days the same
  August (Al Bayan).
- **Newest bloom event in the region: May 2025.** Kuwait's EPA linked fish deaths along Kuwait Bay
  to a phytoplankton bloom on 9 May 2025, and described red tide and fish deaths as a recurring
  start-of-summer event. No desalination outage was reported with it.
- **No named GCC plant shutdown in 2024, 2025 or 2026 was found** in English or Arabic press,
  HAEDAT, or utility disclosures during this compilation. That is a search result, not proof of
  absence — Gulf utilities rarely publish HAB outages, and Kuwait's EPA reports the bloom without
  any plant data.
- **The only 2026 plant-shutdown cluster in the region is Israel's**, in September 2026: a
  microalgae bloom took most large plants off line for days and cut over 80% of national supply.
  It is excluded here under the project's Israel-free rule. If a judge asks for "the most recent
  case anywhere", that is the honest answer, with the exclusion stated.

---

## 3. The trend question, answered honestly

**What the regional literature says:** ROPME's intergovernmental SOMER 2013 states the region "has
been witnessing increasing occurrences of HABs"; Al-Gheilani et al. (2011) record 81 red-tide events
in Oman between 1976 and 2009 and say occurrence "has become more frequent in Omani waters in recent
years"; Al-Shehhi & Abdul Samad (2022) report a 1990–2010 surge after a dip in the 1980s.

**What the regional literature does not give:** a monitoring-corrected rate. Al-Gheilani et al.
themselves list "awareness resulting from scientific research" among the causes of the apparent
increase, and HAEDAT — the only official event database — holds **32 records for the entire ROPME
Sea Area** (Kuwait 1, Oman 25, Saudi Arabia 4, Iran 2, Iraq 0), with **nothing after 2008** and **no
country entry at all for the UAE, Qatar or Bahrain**. It cannot support a trend test, and neither can
any national series we could find.

**What to cite for a number:** the global satellite record, Dai et al., *Nature* 614:281–286 (2023):
bloom **frequency +59.2%** (≈2.19%/yr) and **extent +13.2%** (+3.97 million km²) across 126 countries
between 2003 and 2020, with the Arabian Sea among the regions where blooms strengthened. Because it is
satellite-derived, it does not inherit the reporting bias that undermines event counts.

**Verdict in one line:** the region's experts say it is getting worse; the global measurement says
how much; nobody has a defensible regional rate, and we should say so before a judge does.

---

## 4. Gaps, and how to close them

- **No public Gulf incident database.** HAEDAT is nearly empty for the Gulf and stops in 2008.
  Closing this means utility annual reports, regulator filings (MSX, Tadawul, ADX), and Arabic
  press — which is how the Barka 2023 row was built.
- **Qatar and Bahrain have no plant-level event in any source found.** Absence of evidence, stated
  as such.
- **Iran and Egypt rows are the weakest** (`low` / `secondary`): the literature describes impacts
  qualitatively and rarely names a plant or a date.
- **Durations are often missing.** Only Barka 2023 (28 h) and Barka 2008–09 (55 days) have
  plant-level durations from primary documents; the rest are "days", "weeks" or "not stated".

**To extend:** query HAEDAT per country, pull utility disclosures from the Muscat and Saudi exchanges,
and add rows rather than editing summaries. The builder is a plain list — one dict per event — so a
new row costs two minutes and keeps every citation attached to the fact it supports.

---

## 5. Sources

Peer-reviewed and official:

- Alotaibi, Alasmar & Alzowaid, *Desalination and Water Treatment* 252 (2022) 1–17 — Shuqaiq 2021, 28%/30%, plant list for 2008–09, 40% general reduction: <https://www.deswater.com/DWT_articles/vol_252_papers/252_2022_1.pdf>
- Al-Rawajfeh et al., *Desalination and Water Treatment* 290 (2023) 46 — five UAE plants, >1,200 km: <https://www.deswater.com/DWT_articles/vol_290_papers/290_2023_46.pdf>
- Richlen et al., *Harmful Algae* 9 (2010) 163–172 — more than eight months, regional closures: <https://doi.org/10.1016/j.hal.2009.08.013>
- IOC/UNESCO & IAEA, *Manuals and Guides* No. 78 (2017) — Fujairah 1 SWRO off >1 week; Sharjah thermal <24 h: <https://archimer.ifremer.fr/doc/00407/51837/52438.pdf>
- IDA World Congress 2011, IDAWC/PER11-219 — 30–40% output loss, >US$100,000/day: <https://ida.memberclicks.net/assets/docs/917.1.pdf>
- Heil et al., *Marine Ecology Progress Series* 214 (2001) 15–23 — Kuwait Bay 1999: <https://www.int-res.com/articles/meps/214/m214p015.pdf>
- Al-Gheilani et al., *Journal of Agricultural and Marine Sciences* 16 (2011) — 81 Omani events: <https://doi.org/10.24200/jams.vol16iss0pp23-33>
- HAEDAT (IOC-UNESCO), country queries: <https://haedat.iode.org/browse-events/>
- Dai et al., *Nature* 614 (2023) 281–286 — global +59.2% frequency, +13.2% extent: <https://doi.org/10.1038/s41586-023-05760-y>

News and company disclosures:

- Barka Desalination Company SAOG, MSX disclosure BDC/ADMN/MSX/2023/0727/108 (27 Jul 2023) — 19:00 stop, 23:00 resumption: <https://argaamplus.s3.amazonaws.com/29acdb8d-1fa2-45b3-bfb6-f6aba067c178.pdf>
- Oman Observer, 26 Feb 2018 — Barka units affected: <https://www.omanobserver.om/article/61610/2/desalination-units-hit-as-red-tide-phenomenon-prevails>
- Oman Observer, 8 Aug 2023 — 55-day Barka outage, RO 330k/140k losses: <https://omanobserver.om/article/1141210/business/energy/no-financial-impact-on-desalination-plants-from-algal-bloom>
- Khaleej Times, 18 Nov 2008 — Khor Fakkan suspended: <https://www.khaleejtimes.com/uae/red-tide-forces-temporary-shutdown-of-salination-plant>
- KUNA, 9 May 2025 — Kuwait Bay fish deaths, recurring red tide: <https://www.kuna.net.kw/ArticleDetails.aspx?id=3230683&Language=en>
- Muscat Daily, 24 Jul 2023 — Barka production capacity compromised: <https://www.muscatdaily.com/2023/07/24/red-tide-outbreak-impacts-water-desalination-in-barka/>
- Al Bayan, 17 Mar 2009 — Khor Fakkan and Qidfa stopped: <https://www.albayan.ae/across-the-uae/2009-03-17-1.415423>
- Al Bayan (Ras Al Khaimah), Aug 2023 — Ghaleela restarted: <https://wasluae.el-emarat.com/%D8%A7%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D8%B4%D8%BA%D9%8A%D9%84-%D9%85%D8%AD%D8%B7%D8%A9-%D8%BA%D9%84%D9%8A%D9%84%D8%A9-%D8%A8%D8%B9%D8%AF-%D8%A7%D9%86%D8%AD%D8%B3%D8%A7%D8%B1-%D8%A7%D9%84%D9%85%D8%AF/>
- Doha News, Jul 2023 — Qatar red patch, no plant impact: <https://dohanews.co/dispatch-team-investigates-unusual-red-spot-detected-in-qatari-waters/>
