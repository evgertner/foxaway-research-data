#!/usr/bin/env python3
"""Refresh the FoxAway research datasets from foxaway.app/dannye/.

Downloads every dataset listed in the site's sitemap (CSV + JSON), writes them to data/,
rebuilds datasets.csv (catalog) and the dataset table in README.md between the markers.
Only aggregated numbers that are already public on foxaway.app are copied here.

Usage: python3 update.py
"""
from __future__ import annotations

import csv
import html
import io
import json
import pathlib
import re
import urllib.request

BASE = "https://foxaway.app"
ROOT = pathlib.Path(__file__).resolve().parent
DATA = ROOT / "data"
UA = {"User-Agent": "foxaway-research-data-updater"}

# English titles for the catalog (Russian title comes from the page itself).
EN = {
    "indeks-cen": "FoxAway airfare price index, daily (100 = average price since 1 November 2026)",
    "novyi-god-2027": "New Year 2027 flights: how much more expensive than usual",
    "novyi-god-goroda": "New Year 2027: cheapest typical fare by departure city",
    "erevan-i-sosedi": "Flights abroad: Yerevan and neighbours vs Moscow",
    "strany-za-granicu": "Countries where flights abroad are cheaper than from Russia",
    "za-10-tysyach": "CIS capitals: foreign destinations reachable under 10,000 RUB",
    "daleko-za-10-tysyach": "How far you can fly for 10,000 RUB",
    "more-v-dekabre": "Cheapest one-way fares to the sea",
    "den-nedeli": "Cheapest day of the week to fly: myth check",
    "deshevo-po-rossii": "Domestic Russian flights under 2,000 RUB",
    "stambul-dubai-bangkok": "Cheapest departure cities for Istanbul, Dubai and Bangkok",
    "stambul-deshevle-rossii": "Foreign cities cheaper to reach from Moscow than domestic ones",
    "pryamoi-reis": "Price premium for a direct flight abroad",
    "poslednii-moment": "Last-minute fares vs booking 17+ days ahead",
    "skolko-zhivet-cena": "How many days a cheap fare lasts",
    "novogodnie-ne-podorozhali": "Did New Year fares rise",
    "pered-prazdnikami": "Flights from Moscow before New Year 2027: price by departure date",
    "zima-iz-sng": "Winter fares from Almaty, Tashkent and Bishkek vs the usual price",
}
# Series published one file per month: /dannye/<series>/<YYYY-MM>/data.csv
SERIES = {"indeks-zaderzhek": "CIS airport delay index"}


def get(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def dataset_ids() -> list[str]:
    ids: list[str] = []
    index = get(f"{BASE}/sitemap.xml").decode()
    for sm in re.findall(r"<loc>([^<]+)</loc>", index):
        for loc in re.findall(r"<loc>([^<]+)</loc>", get(sm).decode()):
            m = re.fullmatch(rf"{re.escape(BASE)}/dannye/([a-z0-9-]+)/", loc)
            if m and m.group(1) not in ids:
                ids.append(m.group(1))
    return ids


def months(series: str) -> list[str]:
    s = get(f"{BASE}/dannye/{series}/").decode()
    return sorted(set(re.findall(rf"/dannye/{series}/(\d{{4}}-\d{{2}})/", s)))


def page_h1(path: str) -> str:
    s = get(f"{BASE}/dannye/{path}/").decode()
    m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""


def main() -> None:
    DATA.mkdir(exist_ok=True)
    rows = []
    jobs = []                                                            # file id, page path, file url without extension, English title
    for i in dataset_ids():
        if i in SERIES:
            jobs += [(f"{i}-{m}", f"{i}/{m}", f"{BASE}/dannye/{i}/{m}/data", f"{SERIES[i]}, {m}") for m in months(i)]
        else:
            jobs.append((i, i, f"{BASE}/dannye/{i}", EN.get(i, "")))
    for i, path, base, title_en in jobs:
        js = get(f"{base}.json")
        cs = get(f"{base}.csv")
        meta = json.loads(js)
        (DATA / f"{i}.json").write_bytes(js)
        (DATA / f"{i}.csv").write_bytes(cs)
        rows.append({
            "id": i,
            "title_ru": page_h1(path) or meta.get("title", ""),
            "title_en": title_en,
            "date": meta.get("date", ""),
            "rows": sum(len(x) > 1 for x in csv.reader(io.StringIO(cs.decode("utf-8-sig")))) - 1,  # a trailing one-cell note is not a row
            "source_page": meta.get("url", f"{BASE}/dannye/{path}/"),
            "csv": f"data/{i}.csv",
            "json": f"data/{i}.json",
        })
        print(i, rows[-1]["date"], rows[-1]["rows"])
    rows.sort(key=lambda r: r["date"], reverse=True)
    rows.sort(key=lambda r: r["id"] != "indeks-cen")
    with open(ROOT / "datasets.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    table = ["| Dataset / Набор | Date | Rows | Files | Source |", "|---|---|---|---|---|"]
    for r in rows:
        table.append(f"| **{r['title_en']}**<br>{r['title_ru']} | {r['date']} | {r['rows']} | "
                     f"[CSV]({r['csv']}) · [JSON]({r['json']}) | [foxaway.app]({r['source_page']}) |")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    new = re.sub(r"(<!-- datasets:start -->).*?(<!-- datasets:end -->)",
                 lambda m: m.group(1) + "\n" + "\n".join(table) + "\n" + m.group(2), readme, flags=re.S)
    (ROOT / "README.md").write_text(new, encoding="utf-8")
    print(f"{len(rows)} datasets")


if __name__ == "__main__":
    main()
