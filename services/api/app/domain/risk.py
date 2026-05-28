from urllib.parse import urlparse

INDIAN_BANK_DOMAINS = {
    "sbi.co.in",
    "onlinesbi.sbi",
    "hdfcbank.com",
    "icicibank.com",
    "axisbank.com",
    "kotak.com",
    "bankofbaroda.in",
    "pnbindia.in",
    "canarabank.com",
    "unionbankofindia.co.in",
}

URGENCY_TERMS = {
    "kyc",
    "blocked",
    "urgent",
    "expire",
    "expires",
    "verify now",
    "upi pin",
    "otp",
    "reward",
    "lottery",
    "courier failed",
    "job offer",
    "investment",
}


def risk_level(score: float) -> str:
    if score >= 9:
        return "Critical"
    if score >= 7:
        return "High"
    if score >= 4:
        return "Medium"
    return "Low"


def normalize_host(url: str | None) -> str:
    if not url:
        return ""
    parsed = urlparse(url)
    return parsed.netloc.lower().removeprefix("www.")


def banking_impersonation_score(url: str | None, text: str) -> tuple[float, list[str]]:
    host = normalize_host(url)
    lowered = text.lower()
    indicators: list[str] = []
    score = 0.0

    for domain in INDIAN_BANK_DOMAINS:
        brand = domain.split(".")[0]
        if brand in lowered and host and host != domain and not host.endswith("." + domain):
            score += 2.5
            indicators.append(f"Possible impersonation of {domain}")

    if any(term in lowered for term in URGENCY_TERMS):
        score += 1.5
        indicators.append("Urgency or sensitive credential language detected")

    if "xn--" in host:
        score += 2.0
        indicators.append("Potential IDN/homoglyph domain")

    if host.count("-") >= 2:
        score += 0.8
        indicators.append("Suspicious hyphenated domain")

    return min(score, 5.0), indicators
