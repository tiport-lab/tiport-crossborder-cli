# TiPort Cross-Border Dev & Ops CLI Toolkit

> Lightweight, zero-dependency Python 3 CLI utilities for cross-border engineering, QA automation, and multi-account operations:
> **Facebook UID Registration Year Estimator** · **Cookie Format Converter (JSON ↔ Netscape ↔ Header)** · **Delimited Text / Credential Cleaner (UTF-8 BOM CSV)**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB.svg)](https://www.python.org/)

Don't want to install Python or run local scripts? Every tool in this repository is also available as a **100% free, zero-login, client-side browser utility** (zero data uploaded to servers):

- **Facebook UID Year Checker (2004–2026, up to 2,000 lines)**: [https://tiport777.com/tools/fb-year](https://tiport777.com/tools/fb-year)
- **Cookie Format Converter (JSON / Netscape / Header)**: [https://tiport777.com/tools/cookie-converter](https://tiport777.com/tools/cookie-converter)
- **Local TOTP 2FA Authenticator**: [https://tiport777.com/tools/2fa](https://tiport777.com/tools/2fa)
- **Outlook / Hotmail OAuth2 Inbox Reader (Inbox + Junk)**: [https://tiport777.com/tools/outlook-mail](https://tiport777.com/tools/outlook-mail)
- **Social Account Live Status Checker (FB / TikTok / X)**: [https://tiport777.com/tools/check-live](https://tiport777.com/tools/check-live)
- **Bulk Delimited Text Formatter & UTF-8 CSV Exporter**: [https://tiport777.com/tools/card-formatter](https://tiport777.com/tools/card-formatter)
- **Proxy IP Cleanliness & Fingerprint Check**: [https://tiport777.com/tools/ip-check](https://tiport777.com/tools/ip-check)

---

## Features / 工具列表

### 1. `fb_uid_year.py` — Facebook UID Registration Year Estimator
Estimate Facebook account creation years (`2004`–`2026`) purely from public numeric UIDs (`100000...`, `100099...`, `6155...`–`6158...`), `profile.php?id=` URLs, or delimited text lines.

```bash
python3 fb_uid_year.py --input uids.txt --output result.csv
# Or pipe directly from stdin:
echo "100001234567890" | python3 fb_uid_year.py
```

### 2. `cookie_convert.py` — Cookie Format Converter (JSON ↔ Netscape ↔ Header)
Losslessly convert cookies between **EditThisCookie JSON** (used by AdsPower / BitBrowser / Chrome extensions), **Netscape `cookies.txt`** (used by `curl` / `yt-dlp`), and **`k=v;` HTTP Cookie Header** strings — completely offline.

```bash
# Convert Header string to EditThisCookie JSON for a target domain
python3 cookie_convert.py --input raw.txt --to json --domain .facebook.com --output cookies.json

# Convert JSON array to Netscape format
python3 cookie_convert.py --input cookies.json --to netscape --output cookies.txt

# Convert JSON / Netscape to k=v; header string
python3 cookie_convert.py --input cookies.json --to header
```

### 3. `card_clean.py` — Bulk Delimited Text Cleaner & UTF-8 BOM CSV Exporter
Split lines separated by `----`, `|`, `:`, or tabs, optionally strip bulky JSON/Cookie blobs, pick exact columns, and export Excel-safe UTF-8 BOM `.csv` files (no garbled CJK characters on Windows Excel).

```bash
python3 card_clean.py --input raw_lines.txt --sep "----" --strip-cookie --output clean.csv
```

---

## 中文说明

本仓库收录了一套零第三方依赖的 Python 3 跨境开发与排错小脚本（全部纯本地运行、不联网、不上传敏感信息）：

1. **`fb_uid_year.py`**：根据 Facebook 纯数字 UID（含早期 8~10 位、`100000`–`100099` 经典 15 位、以及 2023 年后启用的 `6155`–`6158` 号段）离线批量推算注册年份，并导出带 UTF-8 BOM 的 Excel 表格。
2. **`cookie_convert.py`**：本地离线实现 EditThisCookie JSON、Netscape 文本与 `k=v;` 请求头三向互转，适配指纹浏览器导入与接口调试。
3. **`card_clean.py`**：批量按 `----` / `|` / `:` 拆列、一键剔除冗长 Cookie/Token 字段并导出防乱码 CSV。

如果不想装 Python，所有工具都已提供免登录网页纯本地版（打开浏览器即可直接用）：
- 免费跨境工具箱合集：[钛港 · TiPort Tools](https://tiport777.com/tools)
- 常见海外开发与邮箱 OAuth2 排错百科：[TiPort Troubleshooting Wiki](https://tiport777.com/wiki)

## License

MIT © TiPort Tools Contributors
