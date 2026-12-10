"""Build the Middle East HAB-events dataset.

Every row is a sourced record: no number appears here unless a cited source states it.
"verification" says whether the cited source was read directly during compilation
("primary-read") or is carried from a secondary summary ("secondary").

Run:  python data/scripts/build_hab_events.py
Writes: data/hab_events_middle_east.csv  and  data/hab_events_middle_east_stats.json
"""
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "hab_events_middle_east.csv"
STATS_OUT = ROOT / "data" / "hab_events_middle_east_stats.json"

FIELDS = [
    "id", "date_start", "date_end", "country", "site", "water_body", "organism",
    "event_type", "desal_impact", "duration", "quantified_impact", "summary",
    "source_title", "source_url", "source_type", "confidence", "verification",
]

ROWS = [
    dict(
        id="KW-1999-09",
        date_start="1999-09", date_end="1999-10",
        country="Kuwait", site="Kuwait Bay (Doha East/Doha West and Shuwaikh intakes in the affected bay)",
        water_body="Arabian Gulf", organism="Gymnodinium sp. (later identified as Karenia selliformis)",
        event_type="fish kill",
        desal_impact="fish kill only; no plant shutdown reported",
        duration="September-October 1999",
        quantified_impact="peak >6x10^6 cells/L; shellfish and mullet markets closed",
        summary="First recorded fish-killing Gymnodinium bloom in Kuwait Bay; significant economic "
                "losses from market closures, following a >20-fold rise in inorganic nitrogen.",
        source_title="Heil et al., Mar Ecol Prog Ser 214:15-23 (2001)",
        source_url="https://www.int-res.com/articles/meps/214/m214p015.pdf",
        source_type="peer-reviewed", confidence="high", verification="primary-read",
    ),
    dict(
        id="AE-2008-11-KF",
        date_start="2008-11-15", date_end="2009-01-12",
        country="United Arab Emirates", site="Khor Fakkan SWRO, Sharjah (SEWA)",
        water_body="Gulf of Oman", organism="Cochlodinium polykrikoides",
        event_type="desalination shutdown",
        desal_impact="full shutdown; residents supplied from wells and tankers",
        duration="shut mid-November 2008; utility reported resumption on 12 January 2009",
        quantified_impact="plant serves about 60,000 residents",
        summary="SEWA suspended the newly commissioned Khor Fakkan plant when red tide reached the "
                "shore; the plant stayed off line until intake water quality recovered in January.",
        source_title="Khaleej Times, 'Red Tide Forces Temporary Shutdown of Salination Plant', 18 Nov 2008",
        source_url="https://www.khaleejtimes.com/uae/red-tide-forces-temporary-shutdown-of-salination-plant",
        source_type="news", confidence="high", verification="primary-read",
    ),
    dict(
        id="AE-2008-11-COAST",
        date_start="2008-11", date_end="2009-05",
        country="United Arab Emirates",
        site="Fujairah Fresh Water Co., Al Ghalilah SWRO, Khor Fakkan SWRO, SEWA, FEWA, ADWEA Fujairah 1",
        water_body="Gulf of Oman / Arabian Gulf", organism="Cochlodinium polykrikoides",
        event_type="desalination shutdown",
        desal_impact="five seawater desalination plants shut; others reduced output",
        duration="bloom ran more than eight months (Aug 2008 - May 2009)",
        quantified_impact="production down 30-40% at some plants; >US$100,000/day industry loss; "
                           "more than 1,200 km of coastline affected",
        summary="The 2008-09 Cochlodinium bloom closed five UAE plants through clogged intakes and "
                "irreversible RO fouling; Fujairah 1's SWRO train was off for more than a week while "
                "its thermal units kept running.",
        source_title="Al-Rawajfeh et al., DWTR 290 (2023) 46; IDA World Congress 2011 (IDAWC/PER11-219); "
                     "IOC Manuals and Guides No. 78 (2017)",
        source_url="https://www.deswater.com/DWT_articles/vol_290_papers/290_2023_46.pdf",
        source_type="peer-reviewed", confidence="high", verification="primary-read",
    ),
    dict(
        id="AE-2009-03-QIDFA",
        date_start="2009-03-16", date_end="2009-03-16",
        country="United Arab Emirates", site="Khor Fakkan SWRO and Qidfa (FEWA) plants",
        water_body="Gulf of Oman", organism="red tide (organism not named in the report)",
        event_type="desalination shutdown",
        desal_impact="both plants stopped; residents supplied from wells and tankers",
        duration="Qidfa stopped for a few days; Khor Fakkan kept off line until the bloom cleared",
        quantified_impact="",
        summary="Al Bayan reported both plants stopped because of the red tide; the Khor Fakkan "
                "manager said the plant would stay down until the phenomenon ended.",
        source_title="Al Bayan, 'Red tide stops Khor Fakkan and Qidfa desalination plants', 17 Mar 2009",
        source_url="https://www.albayan.ae/across-the-uae/2009-03-17-1.415423",
        source_type="news", confidence="high", verification="primary-read",
    ),
    dict(
        id="AE-2011-REDTIDE",
        date_start="2011", date_end="2011",
        country="United Arab Emirates", site="Fujairah coast facilities",
        water_body="Gulf of Oman", organism="",
        event_type="desalination shutdown",
        desal_impact="many adjacent facilities shut down",
        duration="not stated",
        quantified_impact="",
        summary="A second severe red tide, similar to 2008, shut neighbouring plants; the "
                "DAF-equipped Fujairah 2 plant kept producing through it.",
        source_title="Alotaibi et al., DWTR 252 (2022) 1-17",
        source_url="https://www.deswater.com/DWT_articles/vol_252_papers/252_2022_1.pdf",
        source_type="peer-reviewed", confidence="medium", verification="primary-read",
    ),
    dict(
        id="OM-2008-08-BARKA",
        date_start="2008", date_end="2009",
        country="Oman", site="Barka desalination plant",
        water_body="Gulf of Oman", organism="Cochlodinium polykrikoides",
        event_type="desalination shutdown",
        desal_impact="plant ceased operations",
        duration="55 days",
        quantified_impact="",
        summary="The Barka plant stopped for 55 days during the 2008-09 bloom, an outage the "
                "industry called unprecedented at the time.",
        source_title="Oman Observer, 'No financial impact on desalination plants from algal bloom', 8 Aug 2023",
        source_url="https://omanobserver.om/article/1141210/business/energy/no-financial-impact-on-desalination-plants-from-algal-bloom",
        source_type="news", confidence="high", verification="primary-read",
    ),
    dict(
        id="OM-2018-03-BARKA",
        date_start="2018-02-25", date_end="2018-12",
        country="Oman", site="Barka Water & Power (Barka 1) units",
        water_body="Gulf of Oman", organism="red tide (not speciated in PAEW statements)",
        event_type="desalination output reduced",
        desal_impact="units run only when plankton levels low; supply rebalanced from Sohar and Ghubra",
        duration="late February 2018 into March, with a second bloom later in 2018",
        quantified_impact="RO 330,000 loss reported for March 2018; RO 140,000 for the later bloom",
        summary="Oman's Diam SCADA centre reported Barka units still affected by red tide; the "
                "operator ran them only between plankton peaks and drew on other plants and wells.",
        source_title="Oman Observer, 26 Feb 2018 and 8 Aug 2023",
        source_url="https://www.omanobserver.om/article/61610/2/desalination-units-hit-as-red-tide-phenomenon-prevails",
        source_type="news", confidence="high", verification="primary-read",
    ),
    dict(
        id="SA-2021-08-SHUQAIQ",
        date_start="2021-08", date_end="2021-08",
        country="Saudi Arabia",
        site="Shuqaiq RO production system and Shuqaiq Water and Electricity Company plant",
        water_body="Red Sea", organism="",
        event_type="desalination shutdown",
        desal_impact="entire RO production suspended; second plant cut output",
        duration="not stated",
        quantified_impact="about 28% of total daily production lost; water pumping to Asir and Jazan cut 30%",
        summary="A bloom at the Shuqaiq intake caused fish kills and reddish-brown water; RO "
                "production was suspended and the neighbouring plant cut output because of "
                "pre-treatment clogging and unacceptable feedwater SDI.",
        source_title="Alotaibi et al., DWTR 252 (2022) 1-17",
        source_url="https://www.deswater.com/DWT_articles/vol_252_papers/252_2022_1.pdf",
        source_type="peer-reviewed", confidence="high", verification="primary-read",
    ),
    dict(
        id="OM-2023-07-BARKA",
        date_start="2023-07-23", date_end="2023-07-25",
        country="Oman", site="Barka desalination plants (Barka IV)",
        water_body="Gulf of Oman", organism="'green tide' algal bloom (not speciated)",
        event_type="desalination shutdown",
        desal_impact="pumping and treatment stopped at two plants, then phased restart",
        duration="28 hours off line (19:00 23 Jul to 23:00 24 Jul); full restart 25 Jul",
        quantified_impact="company reported no material financial impact",
        summary="Barka Desalination Company stopped seawater pumping and treatment at 19:00 on "
                "23 July 2023 because water quality threatened process equipment; production "
                "resumed at 23:00 on 24 July after 25 hours of monitoring, and the second plant "
                "restarted as the bloom receded on 25 July.",
        source_title="Barka Desalination Company SAOG, MSX disclosure BDC/ADMN/MSX/2023/0727/108, 27 Jul 2023; "
                     "Muscat Daily, 'Red tide outbreak impacts water desalination in Barka', 24 Jul 2023",
        source_url="https://argaamplus.s3.amazonaws.com/29acdb8d-1fa2-45b3-bfb6-f6aba067c178.pdf",
        source_type="company disclosure", confidence="high", verification="primary-read",
    ),
    dict(
        id="AE-2023-08-GHALEELA",
        date_start="2023-08", date_end="2023-08",
        country="United Arab Emirates", site="Ghaleela (Al Ghail) SWRO, Ras Al Khaimah (FEWA / Etihad WE)",
        water_body="Arabian Gulf", organism="red tide (not named in the report)",
        event_type="desalination shutdown",
        desal_impact="plant stopped for several days; supply replaced from Al Nakheel and Fujairah",
        duration="several days, restarted mid-August 2023",
        quantified_impact="replacement supply: 12 MIGD from Al Nakheel, 5 MIGD from the Fujairah line, plus wells",
        summary="Etihad WE restarted the Ghaleela plant after several days of red-tide shutdown and "
                "announced coastal-well pretreatment as the mitigation, citing its success at Qidfa.",
        source_title="Al Bayan (Ras Al Khaimah), 'Ghaleela plant restarted after the red tide receded', Aug 2023",
        source_url="https://wasluae.el-emarat.com/%D8%A7%D8%B9%D8%A7%D8%AF%D8%A9-%D8%AA%D8%B4%D8%BA%D9%8A%D9%84-%D9%85%D8%AD%D8%B7%D8%A9-%D8%BA%D9%84%D9%8A%D9%84%D8%A9-%D8%A8%D8%B9%D8%AF-%D8%A7%D9%86%D8%AD%D8%B3%D8%A7%D8%B1-%D8%A7%D9%84%D9%85%D8%AF/",
        source_type="news", confidence="medium", verification="primary-read",
    ),
    dict(
        id="KW-2025-05-BAY",
        date_start="2025-05-09", date_end="2025-05",
        country="Kuwait", site="Kuwait Bay beaches (Al-Salam to Al-Sulaibikhat)",
        water_body="Arabian Gulf", organism="phytoplankton bloom; KISR later identified Karenia papilionacea, "
                                            "K. selliformis and Karlodinium ballantinum in Kuwaiti waters",
        event_type="fish kill",
        desal_impact="no plant impact disclosed",
        duration="reported 9 May 2025; EPA describes red tide and fish deaths as a recurring summer event",
        quantified_impact="not stated",
        summary="Kuwait's Environment Public Authority linked fish deaths along the bay to a phytoplankton "
                "bloom and rising sea temperature, and said the phenomenon recurs at the start of each "
                "summer. No desalination outage was reported.",
        source_title="KUNA, 'Fish death, red tides annual recurrence -- EPA', 9 May 2025; "
                     "Times Kuwait, 9 May 2025",
        source_url="https://www.kuna.net.kw/ArticleDetails.aspx?id=3230683&Language=en",
        source_type="government", confidence="high", verification="primary-read",
    ),
    dict(
        id="IR-2008-08-HORMUZ",
        date_start="2008-08", date_end="2009-04",
        country="Iran", site="Bandar Abbas / Hormozgan and Bushehr coastal plants",
        water_body="Persian Gulf / Strait of Hormuz", organism="Cochlodinium polykrikoides",
        event_type="desalination output reduced",
        desal_impact="intake clogging and reduced output across coastal plants",
        duration="bloom ran about eight months",
        quantified_impact="not stated in accessible sources",
        summary="Iranian coastal plants shared the 2008-09 Cochlodinium bloom; regional reviews "
                "report intake loading and reduced production rather than a single dated shutdown.",
        source_title="Richlen et al., Harmful Algae 9:163-172 (2010); regional HAB reviews",
        source_url="https://doi.org/10.1016/j.hal.2009.08.013",
        source_type="peer-reviewed", confidence="low", verification="secondary",
    ),
    dict(
        id="QA-2023-07-REDPATCH",
        date_start="2023-07-19", date_end="2023-07-19",
        country="Qatar", site="Qatari territorial waters (offshore red patch; no plant named)",
        water_body="Arabian Gulf", organism="not identified",
        event_type="bloom only",
        desal_impact="none reported",
        duration="not stated",
        quantified_impact="",
        summary="Qatar's environment ministry sent a team after a red patch was reported and "
                "confirmed it as red tide, saying there was no immediate cause for concern; no "
                "desalination impact was disclosed.",
        source_title="Doha News, 'Dispatch team investigates unusual red spot in Qatari waters', Jul 2023",
        source_url="https://dohanews.co/dispatch-team-investigates-unusual-red-spot-detected-in-qatari-waters/",
        source_type="government", confidence="medium", verification="secondary",
    ),
]

STATS = [
    dict(metric="UAE plants shut, 2008-09 bloom", value=5, unit="plants", period="2008-2009",
         region="UAE", source_title="Al-Rawajfeh et al., DWTR 290 (2023)",
         source_url="https://www.deswater.com/DWT_articles/vol_290_papers/290_2023_46.pdf",
         quote="forced five seawater desalination plants to shut down because of clogged intake filters, "
               "foul reverse osmosis membranes irreversibly"),
    dict(metric="coastline affected, 2008-09 bloom", value=1200, unit="km (more than)", period="2008-2009",
         region="Arabian Gulf / Gulf of Oman", source_title="Al-Rawajfeh et al., DWTR 290 (2023)",
         source_url="https://www.deswater.com/DWT_articles/vol_290_papers/290_2023_46.pdf",
         quote="impacting more than 1,200 km of coastline in the region, killing millions of wild and farmed fishes"),
    dict(metric="bloom duration, 2008-09", value=8, unit="months (more than)", period="2008-2009",
         region="Arabian Gulf / Gulf of Oman", source_title="Richlen et al., Harmful Algae 9:163-172 (2010)",
         source_url="https://doi.org/10.1016/j.hal.2009.08.013",
         quote="has lasted for more than eight months at this writing ... forcing the closure of desalination plants"),
    dict(metric="Barka plant outage, 2008-09", value=55, unit="days", period="2008-2009", region="Oman",
         source_title="Oman Observer, 8 Aug 2023",
         source_url="https://omanobserver.om/article/1141210/business/energy/no-financial-impact-on-desalination-plants-from-algal-bloom",
         quote="the desalination plant at the Barka site ceased operations for 55 days"),
    dict(metric="production loss at Gulf plants during bloom", value="30-40", unit="% of output",
         period="2008-2009", region="Persian Gulf", source_title="IDA World Congress 2011, IDAWC/PER11-219",
         source_url="https://ida.memberclicks.net/assets/docs/917.1.pdf",
         quote="production in some plants in the Persian Gulf decreased by 30 to 40 percent"),
    dict(metric="industry loss during bloom", value=100000, unit="USD per day (more than)",
         period="2008-2009", region="Abu Dhabi, UAE",
         source_title="IDA World Congress 2011, IDAWC/PER11-219",
         source_url="https://ida.memberclicks.net/assets/docs/917.1.pdf",
         quote="estimated losses of more than US$100,000 (Dh368,000) per day for the industry"),
    dict(metric="SWRO outage, Fujairah 1", value=7, unit="days (more than)", period="2008-2009",
         region="Fujairah, UAE", source_title="IOC Manuals and Guides No. 78 (2017)",
         source_url="https://archimer.ifremer.fr/doc/00407/51837/52438.pdf",
         quote="the SWRO desalination plant had to be shut down for more than one week"),
    dict(metric="production lost, Shuqaiq", value=28, unit="% of daily production", period="Aug 2021",
         region="Saudi Arabia, Red Sea", source_title="Alotaibi et al., DWTR 252 (2022)",
         source_url="https://www.deswater.com/DWT_articles/vol_252_papers/252_2022_1.pdf",
         quote="The overall decline was about 28% of the total daily production, which led to a 30% "
               "reduction of the water pumping amount to the Asir and Jazan regions"),
    dict(metric="documented HAB records, ROPME Sea Area (HAEDAT)", value=32, unit="events",
         period="1976-2008", region="Arabian Gulf / Gulf of Oman",
         source_title="IOC-UNESCO HAEDAT, queried live 2026-12-10",
         source_url="https://haedat.iode.org/browse-events/",
         quote="Kuwait 1 + Oman 25 + Saudi Arabia 4 + Iran 2 + Iraq 0 = 32; no event after 2008 and no "
               "country entry for UAE, Qatar or Bahrain"),
    dict(metric="Oman HAB events recorded", value=81, unit="red tide events", period="1976-2009",
         region="Oman", source_title="Al-Gheilani et al., JAMS 16 (2011)",
         source_url="https://doi.org/10.24200/jams.vol16iss0pp23-33",
         quote="about 81 red tide events have been recorded along the coastal waters of Oman; "
               "of which 10 incidents have resulted in mass mortality"),
]

TREND = {
    "verdict": "increasing, per regional syntheses, but not quantified",
    "detail": "ROPME SOMER 2013, Al-Gheilani et al. 2011 and Al-Shehhi & Abdul Samad 2022 all state "
              "that HAB occurrence in Omani and Gulf waters has risen since the 1990s. None gives a "
              "monitoring-corrected rate, and Al-Gheilani et al. list 'awareness resulting from "
              "scientific research' among the causes of the apparent rise. HAEDAT holds only 32 "
              "records for the whole area with nothing after 2008, so it cannot support a trend test. "
              "For a defensible global rate use Dai et al., Nature 614:281-286 (2023): bloom "
              "frequency +59.2% (+2.19%/yr) and extent +13.2% over 2003-2020, from a satellite record "
              "that does not depend on reporting effort.",
}


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        for row in sorted(ROWS, key=lambda r: r["date_start"]):
            w.writerow(row)
    STATS_OUT.write_text(
        json.dumps({"stats": STATS, "trend": TREND}, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"wrote {OUT} ({len(ROWS)} rows) and {STATS_OUT} ({len(STATS)} stats)")


if __name__ == "__main__":
    main()
