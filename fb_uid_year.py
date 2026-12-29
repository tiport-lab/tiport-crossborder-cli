#!/usr/bin/env python3
"""
Facebook UID Registration Year Estimator (2004–2026)
Pure Python 3 standard library — 100% offline.
Online zero-login web version: https://tiport777.com/tools/fb-year
"""

import argparse
import csv
import re
import sys
from typing import Optional, Tuple

ANCHORS = [
    (4, 2004, "2004"),
    (10_000_000, 2005, "2005–2006"),
    (500_000_000, 2007, "2007–2008"),
    (1_000_000_000, 2008, "2008–2009"),
    (100_000_000_000_000, 2009, "2009"),
    (100_001_000_000_000, 2010, "2010"),
    (100_002_000_000_000, 2011, "2011"),
    (100_003_500_000_000, 2012, "2012"),
    (100_005_000_000_000, 2013, "2013"),
    (100_007_500_000_000, 2014, "2014"),
    (100_009_000_000_000, 2015, "2015"),
    (100_011_500_000_000, 2016, "2016"),
    (100_015_000_000_000, 2017, "2017"),
    (100_024_000_000_000, 2018, "2018"),
    (100_033_000_000_000, 2019, "2019"),
    (100_046_000_000_000, 2020, "2020"),
    (100_062_000_000_000, 2021, "2021"),
    (100_077_000_000_000, 2022, "2022"),
    (100_090_000_000_000, 2023, "2023"),
    (615_500_000_000_000, 2023, "2023 (6155)"),
    (615_550_000_000_000, 2024, "2024 (6155–6156)"),
    (615_710_000_000_000, 2025, "2025 (6157)"),
    (615_850_000_000_000, 2026, "2026 (6158+)"),
]


def extract_uid(line: str) -> Optional[str]:
    s = line.strip()
    if not s:
        return None
    m_url = re.search(r"[?&]id=(\d{4,16})", s)
    if m_url:
        return m_url.group(1)
    first = re.split(r"----|[\t|;]", s)[0].strip()
    if re.fullmatch(r"\d{4,16}", first):
        return first
    m_any = re.search(r"\b(615\d{11,12}|1000\d{10,11})\b", s)
    return m_any.group(1) if m_any else None


def estimate_year(uid_str: str) -> Tuple[Optional[int], str]:
    try:
        n = int(uid_str)
    except ValueError:
        return None, "Invalid"
    if n < 4:
        return None, "Invalid"
    year, label = 2004, "2004"
    for threshold, y, lbl in ANCHORS:
        if n >= threshold:
            year, label = y, lbl
        else:
            break
    return year, label


def main() -> None:
    parser = argparse.ArgumentParser(description="Estimate Facebook account registration years from numeric UIDs.")
    parser.add_argument("--input", "-i", help="Input file path (one UID/URL/card line per line). Defaults to stdin.")
    parser.add_argument("--output", "-o", help="Optional UTF-8 BOM CSV output path.")
    args = parser.parse_args()

    lines = open(args.input, "r", encoding="utf-8", errors="ignore").read().splitlines() if args.input else sys.stdin.read().splitlines()
    rows = []
    for raw in lines:
        if not raw.strip():
            continue
        uid = extract_uid(raw)
        if not uid:
            rows.append((raw, "", "", "No numeric UID found"))
            continue
        year, label = estimate_year(uid)
        rows.append((raw, uid, str(year or ""), label))

    if args.output:
        with open(args.output, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Raw Line", "UID", "Estimated Year", "Range Label"])
            writer.writerows(rows)
        print(f"Exported {len(rows)} rows to {args.output}")
    else:
        for _, uid, year, label in rows:
            print(f"{uid or '-':<18}  {year or '-':<6}  {label}")


if __name__ == "__main__":
    main()
