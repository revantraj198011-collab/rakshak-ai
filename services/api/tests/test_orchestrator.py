import pytest

from app.orchestrator import RakshakOrchestrator
from app.schemas import AnalysisRequest, MessageSource


@pytest.mark.asyncio
async def test_orchestrator_detects_kyc_scam() -> None:
    orchestrator = RakshakOrchestrator()
    result = await orchestrator.analyze(
        AnalysisRequest(
            source=MessageSource.sms,
            message_text="SBI KYC expires today. Verify now at https://sbi-verify-example.test/login",
            sender="+911234567890",
            region="Bihar",
            user_consent=True,
        )
    )

    assert result.detection.is_scam is True
    assert result.detection.risk_score >= 4
    assert result.regional_warning.language == "hi"


@pytest.mark.asyncio
async def test_orchestrator_requires_consent() -> None:
    orchestrator = RakshakOrchestrator()
    with pytest.raises(PermissionError):
        await orchestrator.analyze(
            AnalysisRequest(
                source=MessageSource.manual,
                message_text="https://example.test",
                user_consent=False,
            )
        )
