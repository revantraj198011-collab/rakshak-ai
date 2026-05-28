import httpx

from app.config import get_settings
from app.schemas import SandboxTelemetry


class SandboxClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    async def analyze_url(self, url: str | None) -> SandboxTelemetry:
        if not url:
            return SandboxTelemetry(behavior_score=0)

        try:
            async with httpx.AsyncClient(timeout=15) as client:
                response = await client.post(
                    f"{self.settings.sandbox_service_url}/sandbox/analyze",
                    json={"url": url},
                )
                response.raise_for_status()
                return SandboxTelemetry.model_validate(response.json())
        except Exception:
            return SandboxTelemetry(
                final_url=url,
                redirect_chain=[url],
                page_metadata={"sandbox_error": "sandbox unavailable; fallback telemetry used"},
                behavior_score=3.0,
            )
