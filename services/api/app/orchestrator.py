from uuid import uuid4

from app.agents import (
    GovernmentReportingAgent,
    RegionalLanguageResponseAgent,
    SandboxLinkIsolationAgent,
    ScamDetectionAgent,
)
from app.schemas import AnalysisRequest, AnalysisResponse
from app.services.reports import ReportService
from app.services.reputation import ReputationClient
from app.services.sandbox_client import SandboxClient


class RakshakOrchestrator:
    """Sequential four-agent orchestration compatible with LangGraph-style nodes."""

    def __init__(self) -> None:
        self.agent1 = SandboxLinkIsolationAgent(SandboxClient())
        self.agent2 = ScamDetectionAgent(ReputationClient())
        self.agent3 = RegionalLanguageResponseAgent()
        self.agent4 = GovernmentReportingAgent(ReportService())

    async def analyze(self, request: AnalysisRequest) -> AnalysisResponse:
        if not request.user_consent:
            raise PermissionError("User consent is required before monitoring or analysis.")

        analysis_id = uuid4()
        sandbox = await self.agent1.run(request)
        detection = await self.agent2.run(request, sandbox)
        warning = self.agent3.run(request, detection)
        report = self.agent4.run(analysis_id, request, detection, sandbox)
        return AnalysisResponse(
            analysis_id=analysis_id,
            sandbox=sandbox,
            detection=detection,
            regional_warning=warning,
            government_report=report,
        )
