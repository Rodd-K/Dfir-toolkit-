# url_analyzer.py
# Checks a URL against several well-known phishing "red flags", using
# only string analysis - it never visits the URL or makes any network
# request, so it's completely safe to run on a suspicious link.

import re

SHORTENER_DOMAINS = {"bit.ly", "tinyurl.com", "goo.gl", "t.co", "is.gd"}
SUSPICIOUS_TLDS = {".xyz", ".top", ".zip", ".work", ".click"}

IP_PATTERN = re.compile(r"https?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")


def analyze_url(url):
    """Returns a dictionary of {check_name: True/False} for a given URL."""
    lowered = url.lower()

    findings = {
        "uses_ip_address": bool(IP_PATTERN.match(url)),
        "has_at_symbol": "@" in url,
        "is_known_shortener": any(domain in lowered for domain in SHORTENER_DOMAINS),
        "suspicious_tld": any(lowered.split("?")[0].endswith(tld) for tld in SUSPICIOUS_TLDS),
        "many_subdomains": lowered.split("//")[-1].split("/")[0].count(".") >= 4,
        "not_https": not lowered.startswith("https://"),
    }
    return findings


def print_url_report(url):
    findings = analyze_url(url)
    flagged = [name for name, is_true in findings.items() if is_true]

    print(f"\nURL: {url}")
    print("-" * 40)
    for name, is_true in findings.items():
        mark = "⚠" if is_true else "✓"
        print(f"{mark} {name.replace('_', ' ')}")
    print("-" * 40)

    if flagged:
        print(f"Result: SUSPICIOUS ({len(flagged)} flag(s) raised)\n")
    else:
        print("Result: No red flags found (not a guarantee of safety)\n")
    return findings
