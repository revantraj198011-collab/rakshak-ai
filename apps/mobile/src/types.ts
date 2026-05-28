export type MessageSource = 'sms' | 'whatsapp_notification' | 'manual' | 'qr_scan';

export type AnalysisRequest = {
  source: MessageSource;
  message_text: string;
  sender?: string;
  region?: string;
  preferred_language?: string;
  device_metadata: {
    platform: 'android' | 'ios' | 'unknown';
    model?: string;
    os_version?: string;
    attestation_token?: string;
  };
  user_consent: boolean;
};

export type AnalysisResponse = {
  analysis_id: string;
  sandbox: {
    final_url?: string;
    redirect_chain: string[];
    screenshot?: string;
    detected_downloads: string[];
    behavior_score: number;
  };
  detection: {
    is_scam: boolean;
    scam_type: string;
    confidence: number;
    risk_score: number;
    risk_level: 'Low' | 'Medium' | 'High' | 'Critical';
    explanation: string;
    indicators: string[];
  };
  regional_warning: {
    language: string;
    warning_text: string;
    tts_enabled: boolean;
    accessibility_mode: boolean;
  };
  government_report: {
    report_required: boolean;
    approved_by_user: boolean;
    pdf_path?: string;
    email_subject?: string;
    email_body?: string;
  };
};

export type AnalyticsSummary = {
  blocked_scams: number;
  high_risk_alerts: number;
  reports_prepared: number;
};
