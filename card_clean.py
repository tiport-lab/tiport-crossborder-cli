#!/usr/bin/env python3
"""
Bulk Delimited Text Cleaner & UTF-8 BOM CSV Exporter
Pure Python 3 standard library — 100% offline.
Online zero-login web version: https://tiport777.com/tools/card-formatter
"""

import argparse
import csv
import sys


def is_cookie_blob(cell: str) -> bool:
    s = cell.strip()
    if len(s) > 120 and (s.startswith("[{") or ("c_user=" in s and "xs=" in s) or s.count(";") >= 4):
        return True
    return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean delimited credential/config text and export Excel-safe UTF-8 BOM CSV.")
    parser.add_argument("--input", "-i", required=True, help="Input text file path.")
    parser.add_argument("--output", "-o", required=True, help="Output CSV path (UTF-8 BOM).")
    parser.add_argument("--sep", default="----", help="Field separator (default: ----).")
    parser.add_argument("--strip-cookie", action="store_true", help="Remove bulky Cookie/JSON columns automatically.")
    args = parser.parse_args()

    lines = open(args.input, "r", encoding="utf-8", errors="ignore").read().splitlines()
    rows = []
    max_cols = 0
    for raw in lines:
        if not raw.strip():
            continue
        cols = [c.strip() for c in raw.split(args.sep)]
        if args.strip_cookie:
            cols = [c for c in cols if not is_cookie_blob(c)]
        max_cols = max(max_cols, len(cols))
        rows.append(cols)

    headers = [f"Col_{i + 1}" for i in range(max_cols)]
    with open(args.output, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for r in rows:
            writer.writerow(r + [""] * (max_cols - len(r)))

    print(f"Exported {len(rows)} cleaned rows ({max_cols} columns) -> {args.output}")


if __name__ == "__main__":
    main()
