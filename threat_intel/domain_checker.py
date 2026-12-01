# domain_checker.py
# A small wrapper that combines the IOC list (ioc_matcher.py, same
# package) with a couple of its own simple domain-naming red flags -
# shows how one module in a package can build on another.

from threat_intel.ioc_matcher import check_domain

LOOKALIKE_KEYWORDS = {"login", "secure", "verify", "account", "update"}


def analyze_domain(domain):
    lowered = domain.lower()
    findings = {
        "on_known_bad_list": check_domain(lowered),
        "contains_lookalike_keyword": any(word in lowered for word in LOOKALIKE_KEYWORDS),
        "has_many_hyphens": lowered.count("-") >= 3,
    }
    return findings


def print_domain_report(domain):
    findings = analyze_domain(domain)
    print(f"\nDomain: {domain}")
    print("-" * 40)
    for name, is_true in findings.items():
        mark = "⚠" if is_true else "✓"
        print(f"{mark} {name.replace('_', ' ')}")
    print("-" * 40)
    return findings
