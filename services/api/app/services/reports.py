import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import UUID

from jinja2 import Template
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from app.schemas import AnalysisRequest, DetectionResult, GovernmentReport, SandboxTelemetry

REPORT_DIR = Path(tempfile.gettempdir()) / "rakshak-reports"


class ReportService:
    def build_report(
        self,
        analysis_id: UUID,
        request: AnalysisRequest,
        detection: DetectionResult,
        sandbox: SandboxTelemetry,
        threshold: float,
    ) -> GovernmentReport:
        required = detection.risk_score >= threshold
        if not required:
            return GovernmentReport(report_required=False)

        REPORT_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(UTC).isoformat()
        report_data: dict[str, Any] = {
            "analysis_id": str(analysis_id),
            "sender": request.sender or "Unknown",
            "suspicious_url": sandbox.final_url or (sandbox.redirect_chain[0] if sandbox.redirect_chain else "Unknown"),
            "scam_category": detection.scam_type,
            "risk_score": detection.risk_score,
            "confidence": detection.confidence,
            "timestamp": timestamp,
            "telecom_operator": "Unknown",
            "device_metadata": request.device_metadata.model_dump(),
            "explanation": detection.explanation,
            "redirect_chain": sandbox.redirect_chain,
            "screenshot": sandbox.screenshot,
        }
        pdf_path = REPORT_DIR / f"{analysis_id}.pdf"
        self._write_pdf(pdf_path, report_data)
        email_body = self._render_email(report_data)
        return GovernmentReport(
            report_required=True,
            pdf_path=str(pdf_path),
            json_report=report_data,
            email_subject=f"Urgent Cyber Scam Report - {detection.scam_type} Detected",
            email_body=email_body,
        )

    def _write_pdf(self, path: Path, data: dict[str, Any]) -> None:
        doc = canvas.Canvas(str(path), pagesize=A4)
        width, height = A4
        y = height - 72
        doc.setFont("Helvetica-Bold", 14)
        doc.drawString(72, y, "Rakshak AI Cyber Scam Report Draft")
        y -= 30
        doc.setFont("Helvetica", 10)
        for key, value in data.items():
            text = f"{key}: {value}"
            for chunk in [text[i : i + 95] for i in range(0, len(text), 95)]:
                doc.drawString(72, y, chunk)
                y -= 14
                if y < 72:
                    doc.showPage()
                    y = height - 72
                    doc.setFont("Helvetica", 10)
        doc.save()

    def _render_email(self, data: dict[str, Any]) -> str:
        template_path = Path("/app/templates/reports/cybercrime_email.md")
        if template_path.exists():
            template = Template(template_path.read_text(encoding="utf-8"))
        else:
            template = Template("Cyber scam report: {{ scam_category }} at {{ suspicious_url }}")
        return template.render(**data)
