from uuid import uuid4

from sqlalchemy import JSON, Boolean, DateTime, Float, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.sql import func

from app.config import get_settings


class Base(AsyncAttrs, DeclarativeBase):
    pass


class AnalysisRecord(Base):
    __tablename__ = "analysis_records"

    id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True)
    source: Mapped[str] = mapped_column(String(64), nullable=False)
    sender: Mapped[str | None] = mapped_column(String(128))
    message_text: Mapped[str] = mapped_column(Text, nullable=False)
    is_scam: Mapped[bool] = mapped_column(Boolean, nullable=False)
    scam_type: Mapped[str] = mapped_column(String(128), nullable=False)
    risk_score: Mapped[float] = mapped_column(Float, nullable=False)
    risk_level: Mapped[str] = mapped_column(String(32), nullable=False)
    payload: Mapped[dict] = mapped_column(JSON, nullable=False)
    created_at = mapped_column(DateTime(timezone=True), server_default=func.now())


class ReportApproval(Base):
    __tablename__ = "report_approvals"

    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False),
        primary_key=True,
        default=lambda: str(uuid4()),
    )
    analysis_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), ForeignKey("analysis_records.id", ondelete="CASCADE"), nullable=False
    )
    approved_by_user: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    approved_at = mapped_column(DateTime(timezone=True), server_default=func.now())
    submission_reference: Mapped[str | None] = mapped_column(String(256))


settings = get_settings()
engine = create_async_engine(settings.database_url, pool_pre_ping=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
