"""
extract_worldbank_api.py
Lab Assignment 1 - Task 3: programmatic extraction from the World Bank REST API.

Fetches 65 WDI indicators for 10 countries over 2006-2025 and saves:
  - one raw JSON file per indicator   -> 02_Programmatic_Extracts/json/
  - one combined CSV                  -> 02_Programmatic_Extracts/worldbank_trade_macro_10countries_2006_2025.csv

Run from anywhere:  python 03_Scripts/extract_worldbank_api.py
Requires: pip install requests
"""
import csv
import json
import time
from pathlib import Path

import requests

BASE_URL = "https://api.worldbank.org/v2/country/{countries}/indicator/{indicator}"
COUNTRIES = ["DZA", "MAR", "TUN", "EGY", "TUR", "FRA", "ESP", "ITA", "DEU", "CHN"]
DATE_RANGE = "2006:2025"

INDICATORS = [
    "NE.CON.GOVT.ZS",
    "BM.GSR.GNFS.CD",
    "BN.CAB.XOKA.CD",
    "BN.CAB.XOKA.GD.ZS",
    "BX.GSR.GNFS.CD",
    "BX.KLT.DINV.CD.WD",
    "BX.KLT.DINV.WD.GD.ZS",
    "BX.TRF.PWKR.CD.DT",
    "DT.DOD.DECT.CD",
    "DT.DOD.DECT.GN.ZS",
    "DT.TDS.DECT.EX.ZS",
    "FI.RES.TOTL.CD",
    "FI.RES.TOTL.MO",
    "FM.LBL.BMNY.GD.ZS",
    "FM.LBL.BMNY.ZG",
    "FP.CPI.TOTL.ZG",
    "FP.CPI.TOTL",
    "FR.INR.DPST",
    "FR.INR.LEND",
    "FR.INR.RINR",
    "FS.AST.PRVT.GD.ZS",
    "GC.DOD.TOTL.GD.ZS",
    "GC.NLD.TOTL.GD.ZS",
    "GC.TAX.TOTL.GD.ZS",
    "NE.CON.PRVT.ZS",
    "NE.EXP.GNFS.CD",
    "NE.EXP.GNFS.KD.ZG",
    "NE.EXP.GNFS.ZS",
    "NE.GDI.TOTL.ZS",
    "NE.IMP.GNFS.CD",
    "NE.IMP.GNFS.KD.ZG",
    "NE.IMP.GNFS.ZS",
    "NE.TRD.GNFS.ZS",
    "NV.AGR.TOTL.ZS",
    "NV.IND.TOTL.ZS",
    "NV.SRV.TOTL.ZS",
    "NY.GDP.DEFL.KD.ZG.AD",
    "NY.GDP.DEFL.KD.ZG",
    "NY.GDP.MKTP.CD",
    "NY.GDP.MKTP.KD.ZG",
    "NY.GDP.MKTP.KD",
    "NY.GDP.PCAP.CD",
    "NY.GDP.PCAP.KD.ZG",
    "NY.GDS.TOTL.ZS",
    "NY.GNP.MKTP.CD",
    "PA.NUS.FCRF",
    "PA.NUS.PPP",
    "SI.POV.DDAY",
    "SI.POV.GINI",
    "SL.EMP.TOTL.SP.ZS",
    "SL.TLF.CACT.ZS",
    "SL.TLF.TOTL.IN",
    "SL.UEM.1524.ZS",
    "SL.UEM.TOTL.NE.ZS",
    "SL.UEM.TOTL.ZS",
    "SP.POP.GROW",
    "SP.POP.TOTL.FE.IN",
    "SP.POP.TOTL.FE.ZS",
    "SP.POP.TOTL.MA.IN",
    "SP.POP.TOTL.MA.ZS",
    "SP.POP.TOTL",
    "SP.URB.GROW",
    "SP.URB.TOTL.IN.ZS",
    "TM.VAL.MRCH.CD.WT",
    "TX.VAL.MRCH.CD.WT",
]

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "02_Programmatic_Extracts"
JSON_DIR = OUT_DIR / "json"
CSV_PATH = OUT_DIR / "worldbank_trade_macro_10countries_2006_2025.csv"


def fetch_indicator(code, retries=3):
    """Return all records (all pages) for one indicator and all countries."""
    url = BASE_URL.format(countries=";".join(COUNTRIES), indicator=code)
    records, page = [], 1
    while True:
        params = {"format": "json", "date": DATE_RANGE, "per_page": 1000, "page": page}
        for attempt in range(1, retries + 1):
            try:
                r = requests.get(url, params=params, timeout=60)
                r.raise_for_status()
                payload = r.json()
                break
            except (requests.RequestException, ValueError) as exc:
                if attempt == retries:
                    raise
                print(f"  retry {attempt} for {code}: {exc}")
                time.sleep(2 * attempt)
        if len(payload) < 2 or payload[1] is None:
            return records  # API returned an error message or no data
        meta, data = payload
        records.extend(data)
        if page >= meta["pages"]:
            return records
        page += 1


def main():
    JSON_DIR.mkdir(parents=True, exist_ok=True)
    rows, failed = [], []
    for i, code in enumerate(INDICATORS, 1):
        print(f"[{i}/{len(INDICATORS)}] {code}")
        try:
            records = fetch_indicator(code)
        except Exception as exc:
            print(f"  FAILED: {exc}")
            failed.append(code)
            continue
        with open(JSON_DIR / f"{code.lower().replace('.', '_')}.json", "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
        for rec in records:
            rows.append({
                "country_code": rec["countryiso3code"],
                "country_name": rec["country"]["value"],
                "indicator_code": rec["indicator"]["id"],
                "indicator_name": rec["indicator"]["value"],
                "year": rec["date"],
                "value": rec["value"],
            })
        time.sleep(0.3)  # be polite to the API

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["country_code", "country_name", "indicator_code",
                                          "indicator_name", "year", "value"])
        w.writeheader()
        w.writerows(rows)

    print(f"\nDone. {len(rows)} rows written to {CSV_PATH}")
    print(f"Indicators OK: {len(INDICATORS) - len(failed)}/{len(INDICATORS)}")
    if failed:
        print("Failed indicators:", failed)


if __name__ == "__main__":
    main()
