#!/usr/bin/env python3
"""
Cookie Format Converter (EditThisCookie JSON <-> Netscape <-> HTTP Header k=v)
Pure Python 3 standard library — 100% offline.
Online zero-login web version: https://tiport777.com/tools/cookie-converter
"""

import argparse
import json
import sys
from typing import Any, Dict, List


def parse_cookies(raw: str, default_domain: str = ".example.com") -> List[Dict[str, Any]]:
    text = raw.strip()
    if not text:
        return []

    # 1. JSON array
    if text.startswith("[") or text.startswith("{"):
        data = json.loads(text)
        items = data if isinstance(data, list) else data.get("cookies", [])
        out = []
        for c in items:
            if not isinstance(c, dict) or not c.get("name"):
                continue
            out.append({
                "name": str(c["name"]),
                "value": str(c.get("value", "")),
                "domain": str(c.get("domain", default_domain)),
                "path": str(c.get("path", "/")),
                "secure": bool(c.get("secure", True)),
                "httpOnly": bool(c.get("httpOnly", False)),
                "expirationDate": c.get("expirationDate", 1893456000),
            })
        return out

    # 2. Netscape tab-delimited format
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    if lines and all("\t" in ln and len(ln.split("\t")) >= 7 for ln in lines):
        out = []
        for ln in lines:
            parts = ln.split("\t")
            domain, _flag, path, secure, exp, name, value = parts[:7]
            out.append({
                "name": name,
                "value": value,
                "domain": domain,
                "path": path or "/",
                "secure": secure.upper() == "TRUE",
                "httpOnly": domain.startswith("#HttpOnly_"),
                "expirationDate": int(exp) if exp.isdigit() else 1893456000,
            })
        return out

    # 3. Header k=v; format
    out = []
    for pair in text.replace("\n", ";").split(";"):
        pair = pair.strip()
        if "=" not in pair:
            continue
        k, v = pair.split("=", 1)
        k = k.strip()
        if not k:
            continue
        out.append({
            "name": k,
            "value": v.strip(),
            "domain": default_domain,
            "path": "/",
            "secure": True,
            "httpOnly": False,
            "expirationDate": 1893456000,
        })
    return out


def to_netscape(cookies: List[Dict[str, Any]]) -> str:
    lines = ["# Netscape HTTP Cookie File"]
    for c in cookies:
        domain = c.get("domain", ".example.com")
        include_sub = "TRUE" if domain.startswith(".") else "FALSE"
        path = c.get("path", "/")
        secure = "TRUE" if c.get("secure", True) else "FALSE"
        exp = str(int(c.get("expirationDate") or 1893456000))
        lines.append("\t".join([domain, include_sub, path, secure, exp, c["name"], c["value"]]))
    return "\n".join(lines) + "\n"


def to_header(cookies: List[Dict[str, Any]]) -> str:
    return "; ".join(f"{c['name']}={c['value']}" for c in cookies)


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert cookies between JSON, Netscape, and HTTP Header formats.")
    parser.add_argument("--input", "-i", help="Input file path. Defaults to stdin.")
    parser.add_argument("--to", choices=["json", "netscape", "header"], required=True, help="Target format.")
    parser.add_argument("--domain", default=".facebook.com", help="Default domain when converting from k=v header.")
    parser.add_argument("--output", "-o", help="Optional output file path. Defaults to stdout.")
    args = parser.parse_args()

    raw = open(args.input, "r", encoding="utf-8", errors="ignore").read() if args.input else sys.stdin.read()
    cookies = parse_cookies(raw, default_domain=args.domain)

    if args.to == "json":
        result = json.dumps(cookies, ensure_ascii=False, indent=2) + "\n"
    elif args.to == "netscape":
        result = to_netscape(cookies)
    else:
        result = to_header(cookies) + "\n"

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"Converted {len(cookies)} cookies -> {args.output}")
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
