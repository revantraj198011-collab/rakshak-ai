from datetime import UTC, datetime
from enum import Enum
from typing import Any, Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, HttpUrl


class MessageSource(str, Enum):
    sms = "sms"
    whatsapp_notification = "whatsapp_notification"
    manual = "manual"
    qr_scan = "qr_scan"


class DeviceMetadata(BaseModel):
    platform: Literal["android", "ios", "web", "unknown"] = "unknown"
    model: str | None = None
    os_version: str | None = None
    attestation_token: str | None = None


class AnalysisRequest(BaseModel):
    source: MessageSource
    message_text: str = Field(min_length=1, max_length=5000)
    sender: str | None = None
    region: str | None = None
    preferred_language: str | None = None
    device_metadata: DeviceMetadata = Field(default_factory=DeviceMetadata)
    user_consent: bool


class SandboxTelemetry(BaseModel):
    final_url: str | None = None
    redirect_chain: list[str] = Field(default_factory=list)
    screenshot: str | None = None
    detected_downloads: list[str] = Field(default_factory=list)
    dns_requests: list[str] = Field(default_factory=list)
    page_metadata: dict[str, Any] = Field(default_factory=dict)
    javascript_events: list[str] = Field(default_factory=list)
    behavior_score: float = Field(ge=0, le=10, default=0)


class DetectionResult(BaseModel):
    is_scam: bool
    scam_type: str
    confidence: int = Field(ge=0, le=100)
    risk_score: float = Field(ge=0, le=10)
    risk_level: Literal["Low", "Medium", "High", "Critical"]
    explanation: str
    indicators: list[str] = Field(default_factory=list)


class RegionalWarning(BaseModel):
    language: str
    warning_text: str
    tts_enabled: bool = True
    accessibility_mode: bool = False


class GovernmentReport(BaseModel):
    report_required: bool
    approved_by_user: bool = False
    pdf_path: str | None = None
    json_report: dict[str, Any] = Field(default_factory=dict)
    email_subject: str | None = None
    email_body: str | None = None


class AnalysisResponse(BaseModel):
    analysis_id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    sandbox: SandboxTelemetry
    detection: DetectionResult
    regional_warning: RegionalWarning
    government_report: GovernmentReport


class UrlAnalysisInput(BaseModel):
    url: HttpUrl
