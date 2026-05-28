from uuid import UUID

from app.config import get_settings
from app.domain.risk import banking_impersonation_score, risk_level
from app.domain.url_extractor import extract_urls, has_apk_link, is_shortened
from app.schemas import (
    AnalysisRequest,
    DetectionResult,
    GovernmentReport,
    RegionalWarning,
    SandboxTelemetry,
)
from app.services.reports import ReportService
from app.services.reputation import ReputationClient
from app.services.sandbox_client import SandboxClient

REGION_LANGUAGE = {
    "bihar": "hi",
    "uttar pradesh": "hi",
    "delhi": "hi",
    "rajasthan": "hi",
    "west bengal": "bn",
    "tamil nadu": "ta",
    "telangana": "te",
    "andhra pradesh": "te",
    "maharashtra": "mr",
    "gujarat": "gu",
    "punjab": "pa",
    "kerala": "ml",
    "karnataka": "kn",
    "odisha": "or",
    "assam": "as",
}

WARNING_TEMPLATES = {
    "en": (
        "Warning: this message may be a scam. Scam score: {score}/10. Do not share OTP, bank details, "
        "UPI PIN, or install APK files from this link."
    ),
    "hi": (
        "Chetavani: yeh sandesh dhokhadhadi wala ho sakta hai. Scam score: {score}/10. OTP, bank details, "
        "UPI PIN share na karein aur is link se APK install na karein."
    ),
    "bn": "Satarkata: ei message scam hote pare. Scam score: {score}/10. OTP, bank details, UPI PIN share korben na.",
    "ta": (
        "Echarikkai: indha seithi mosadiyaga irukkalam. Scam score: {score}/10. OTP, bank details, "
        "UPI PIN pagiravendam."
    ),
    "te": "Hecharika: ee message scam kavachu. Scam score: {score}/10. OTP, bank details, UPI PIN share cheyyakandi.",
    "mr": "Savadhan: ha message scam asu shakto. Scam score: {score}/10. OTP, bank details, UPI PIN share karu naka.",
    "gu": "Chetavni: aa message scam hoi shake che. Scam score: {score}/10. OTP, bank details, UPI PIN share na karo.",
    "pa": "Savdhan: eh message scam ho sakda hai. Scam score: {score}/10. OTP, bank details, UPI PIN share na karo.",
    "ml": (
        "Munnariyippu: ee message scam aayirikkam. Scam score: {score}/10. OTP, bank details, "
        "UPI PIN share cheyyaruthu."
    ),
    "kn": "Echcharike: ee message scam agirabahudu. Scam score: {score}/10. OTP, bank details, UPI PIN share madabedi.",
    "or": "Satarka: ehi message scam hoipare. Scam score: {score}/10. OTP, bank details, UPI PIN share karantu nahi.",
    "as": "Satarka: ei message scam hobo pare. Scam score: {score}/10. OTP, bank details, UPI PIN share nokoribo.",
}


class SandboxLinkIsolationAgent:
    def __init__(self, sandbox_client: SandboxClient) -> None:
        self.sandbox_client = sandbox_client

    async def run(self, request: AnalysisRequest) -> SandboxTelemetry:
        urls = extract_urls(request.message_text)
        return await self.sandbox_client.analyze_url(urls[0] if urls else None)


class ScamDetectionAgent:
    def __init__(self, reputation_client: ReputationClient) -> None:
        self.reputation_client = reputation_client

    async def run(self, request: AnalysisRequest, sandbox: SandboxTelemetry) -> DetectionResult:
        url = sandbox.final_url or (sandbox.redirect_chain[-1] if sandbox.redirect_chain else None)
        score = min(10.0, sandbox.behavior_score)
        indicators: list[str] = []

        reputation_score, reputation_indicators = await self.reputation_client.score_url(url)
        score += reputation_score
        indicators.extend(reputation_indicators)

        bank_score, bank_indicators = banking_impersonation_score(url, request.message_text)
        score += bank_score
        indicators.extend(bank_indicators)

        urls = extract_urls(request.message_text)
        if urls and is_shortened(urls[0]):
            score += 0.8
            indicators.append("Shortened link detected")
        if has_apk_link(request.message_text):
            score += 2.0
            indicators.append("APK download link detected")
        if "upi://" in request.message_text.lower() or "upi pin" in request.message_text.lower():
            score += 1.2
            indicators.append("UPI payment language detected")

        score = round(min(score, 10.0), 1)
        scam_type = self._classify_type(request.message_text, indicators)
        confidence = min(99, max(10, int(score * 10 + len(indicators) * 2)))
        is_scam = score >= 4.0
        explanation = self._explain(is_scam, scam_type, indicators)
        return DetectionResult(
            is_scam=is_scam,
            scam_type=scam_type,
            confidence=confidence,
            risk_score=score,
            risk_level=risk_level(score),
            explanation=explanation,
            indicators=indicators,
        )

    def _classify_type(self, text: str, indicators: list[str]) -> str:
        lowered = text.lower()
        if "upi" in lowered or "payment" in lowered:
            return "UPI Scam"
        if "kyc" in lowered:
            return "KYC Scam"
        if "courier" in lowered or "parcel" in lowered:
            return "Fake Courier Scam"
        if "job" in lowered or "salary" in lowered:
            return "Fake Job Scam"
        if "investment" in lowered or "returns" in lowered:
            return "Investment Scam"
        if any("APK" in item for item in indicators):
            return "Malicious APK"
        if any("impersonation" in item.lower() for item in indicators):
            return "Bank Phishing"
        return "Suspicious Link" if indicators else "Unknown"

    def _explain(self, is_scam: bool, scam_type: str, indicators: list[str]) -> str:
        if not is_scam:
            return (
                "No strong scam indicators were found, but the user should still avoid sharing OTPs or payment secrets."
            )
        details = "; ".join(indicators[:4]) or "Multiple suspicious signals were detected."
        return f"This appears to be a {scam_type}. {details}."


class RegionalLanguageResponseAgent:
    def run(self, request: AnalysisRequest, detection: DetectionResult) -> RegionalWarning:
        language = request.preferred_language
        if not language and request.region:
            language = REGION_LANGUAGE.get(request.region.lower())
        language = language or "en"
        template = WARNING_TEMPLATES.get(language, WARNING_TEMPLATES["en"])
        warning = template.format(score=detection.risk_score)
        if detection.explanation:
            warning = f"{warning} Reason: {detection.explanation}"
        accessibility_mode = detection.risk_score >= 7
        return RegionalWarning(
            language=language,
            warning_text=warning,
            tts_enabled=True,
            accessibility_mode=accessibility_mode,
        )


class GovernmentReportingAgent:
    def __init__(self, report_service: ReportService) -> None:
        self.report_service = report_service
        self.settings = get_settings()

    def run(
        self,
        analysis_id: UUID,
        request: AnalysisRequest,
        detection: DetectionResult,
        sandbox: SandboxTelemetry,
    ) -> GovernmentReport:
        return self.report_service.build_report(
            analysis_id=analysis_id,
            request=request,
            detection=detection,
            sandbox=sandbox,
            threshold=self.settings.report_threshold,
        )
