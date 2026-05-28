import httpx

from app.config import get_settings


class ReputationClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    async def score_url(self, url: str | None) -> tuple[float, list[str]]:
        if not url:
            return 0.0, []
        if not self.settings.virustotal_api_key:
            return heuristic_reputation_score(url)

        headers = {"x-apikey": self.settings.virustotal_api_key}
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.post(
                    "https://www.virustotal.com/api/v3/urls",
                    headers=headers,
                    data={"url": url},
                )
                response.raise_for_status()
                analysis_id = response.json()["data"]["id"]
                result = await client.get(
                    f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
                    headers=headers,
                )
                result.raise_for_status()
                stats = result.json()["data"]["attributes"]["stats"]
                malicious = stats.get("malicious", 0)
                suspicious = stats.get("suspicious", 0)
                score = min(3.0, malicious * 1.2 + suspicious * 0.8)
                indicators = [f"VirusTotal malicious={malicious} suspicious={suspicious}"]
                return score, indicators
        except Exception:
            return heuristic_reputation_score(url)


def heuristic_reputation_score(url: str) -> tuple[float, list[str]]:
    lowered = url.lower()
    indicators: list[str] = []
    score = 0.0
    suspicious_terms = ["verify", "kyc", "free", "bonus", "apk", "login", "upi", "wallet"]
    for term in suspicious_terms:
        if term in lowered:
            score += 0.4
            indicators.append(f"URL contains '{term}'")
    return min(score, 2.5), indicators
