from fastapi import FastAPI, HTTPException, Request
from slowapi import Limiter
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address
from sqlalchemy import func, select
from starlette.responses import JSONResponse

from app.config import get_settings
from app.db import AnalysisRecord, AsyncSessionLocal, ReportApproval, init_db
from app.orchestrator import RakshakOrchestrator
from app.schemas import AnalysisRequest, AnalysisResponse

settings = get_settings()
limiter = Limiter(key_func=get_remote_address)
app = FastAPI(title="Rakshak AI API", version="0.1.0")
app.state.limiter = limiter
orchestrator = RakshakOrchestrator()


@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(_: Request, exc: RateLimitExceeded) -> JSONResponse:
    return JSONResponse({"detail": str(exc)}, status_code=429)


@app.on_event("startup")
async def on_startup() -> None:
    await init_db()


def rate_limit() -> str:
    return f"{settings.rate_limit_per_minute}/minute"


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/analyze", response_model=AnalysisResponse)
@limiter.limit(rate_limit)
async def analyze(request: Request, payload: AnalysisRequest) -> AnalysisResponse:
    try:
        result = await orchestrator.analyze(payload)
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc

    async with AsyncSessionLocal() as session:
        session.add(
            AnalysisRecord(
                id=str(result.analysis_id),
                source=payload.source.value,
                sender=payload.sender,
                message_text=payload.message_text,
                is_scam=result.detection.is_scam,
                scam_type=result.detection.scam_type,
                risk_score=result.detection.risk_score,
                risk_level=result.detection.risk_level,
                payload=result.model_dump(mode="json"),
            )
        )
        await session.commit()
    return result


@app.post("/v1/reports/{analysis_id}/approve")
@limiter.limit(rate_limit)
async def approve_report(request: Request, analysis_id: str) -> dict[str, str]:
    async with AsyncSessionLocal() as session:
        record = await session.get(AnalysisRecord, analysis_id)
        if not record:
            raise HTTPException(status_code=404, detail="Analysis not found")
        approval = ReportApproval(analysis_id=analysis_id, approved_by_user=True)
        session.add(approval)
        await session.commit()
    return {
        "analysis_id": analysis_id,
        "status": "approved_for_user_submission",
        "note": "Rakshak AI does not auto-submit reports. The user must submit or forward the prepared report.",
    }


@app.get("/v1/analytics/summary")
@limiter.limit(rate_limit)
async def analytics_summary(request: Request) -> dict[str, int]:
    async with AsyncSessionLocal() as session:
        blocked_scams = await session.scalar(
            select(func.count()).select_from(AnalysisRecord).where(AnalysisRecord.is_scam)
        )
        high_risk_alerts = await session.scalar(
            select(func.count())
            .select_from(AnalysisRecord)
            .where(AnalysisRecord.risk_score >= settings.report_threshold)
        )
        reports_prepared = await session.scalar(select(func.count()).select_from(ReportApproval))
    return {
        "blocked_scams": int(blocked_scams or 0),
        "high_risk_alerts": int(high_risk_alerts or 0),
        "reports_prepared": int(reports_prepared or 0),
    }
