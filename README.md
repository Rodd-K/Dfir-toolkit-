# Digital Forensics & Incident Response (DFIR) Toolkit

A second command-line toolkit, built the same way as the Cyber Security
Audit Toolkit — four feature packages plus one shared library — but for
a different set of real security tasks: analyzing logs, basic
cryptography, threat intelligence, and file forensics.

## How to run

```
cd dfir_toolkit
python main.py
```

No installs needed — every package here uses only Python's standard
library (`re`, `hashlib`-free this time, `base64`, `os`, `ipaddress`,
`datetime`, `collections`).

## Project structure

```
dfir_toolkit/
|-- main.py
|-- sample_auth.log        (practice data for the log analysis menu)
|-- log_analysis/    (package) - log_parser, failed_login_detector, brute_force_detector
|-- crypto_tools/    (package) - caesar_cipher, xor_cipher, base64_tool
|-- threat_intel/    (package) - url_analyzer, domain_checker, ioc_matcher
|-- forensics/       (package) - file_metadata, file_type_detector, timeline_builder
`-- ir_utils/        (our own shared library) - logger, validators, reports
```

Same shape as before: `main.py` never contains the actual logic — it
only imports from the packages and wires the menu together.

## What each package does

| Package | Modules | What it teaches |
|---|---|---|
| `log_analysis` | parser, failed-login detector, brute-force detector | `re`, reading/parsing text files, `collections.Counter` |
| `crypto_tools` | Caesar cipher, XOR cipher, Base64 | the difference between encryption (needs a key) and encoding (doesn't) |
| `threat_intel` | URL analyzer, domain checker, IOC matcher | heuristic/rule-based detection, no network calls |
| `forensics` | file metadata, file-type-vs-extension check, folder timeline | `os.stat`, magic bytes, building a timeline from timestamps |
| `ir_utils` | logger, validators, report header | writing your own shared library (same idea as `cyber_utils` before) |

## Using it

Run `main.py` and work through the menu:

1. **Log Analysis** — press Enter to use the included `sample_auth.log`
   (or point it at your own). It lists every failed login, then flags
   any IP with 3+ failed attempts as a possible brute-force attempt.
2. **Cryptography Tools** — Caesar cipher (classic shift cipher), XOR
   cipher (encrypt/decrypt with a key, shown as hex), and Base64
   (encoding, not encryption — included because attackers really do
   use it to disguise commands).
3. **Threat Intelligence** — analyze a URL for phishing red flags (IP
   address instead of a domain, `@` tricks, URL shorteners, suspicious
   TLDs), check a domain against a sample "known bad" list, or scan a
   block of text for indicators of compromise (IOCs).
4. **Digital Forensics** — pull a file's size/timestamps, check whether
   a file's real content matches its extension (try renaming a `.txt`
   file's first few bytes — or just inspect the included test case
   logic in `file_type_detector.py`), or build a timeline of every file
   in a folder by modification time.
5. **Generate Incident Report** — summarizes whichever checks you've
   run (1–4) into a clean/needs-review table, the same pattern as the
   security report in the earlier toolkit.

Every action is logged with a timestamp to `incident_log.txt` via
`ir_utils.logger`.

## How this connects to the earlier toolkit

Notice what's identical and what's different:

- **Identical pattern:** feature packages + one shared library,
  coordinated by a thin `main.py`, with results collected into a
  dictionary for a final report.
- **Different domain entirely:** instead of scanning your own network
  and checking system info, this toolkit works with logs, text, and
  files already on disk — no scanning of anything live at all.

That's the real lesson: once you understand *how* to structure a
Python project into modules and packages, you can rebuild the same
clean structure around almost any set of features.

## Extend it yourself

- Add a new module to `threat_intel/` that checks an email's "From"
  header against a list of known spoofed display names.
- Add a `reports/` package that exports the incident report to a
  `.json` or `.csv` file instead of only printing it.
- Swap the sample IOC list in `ioc_matcher.py` for one loaded from a
  file, so it can be updated without editing code.
