import type {AnalysisResponse} from '../src/types';

test('analysis response contains report fields', () => {
  const response: AnalysisResponse = {
    analysis_id: 'analysis-id',
    sandbox: {redirect_chain: [], detected_downloads: [], behavior_score: 0},
    detection: {
      is_scam: true,
      scam_type: 'UPI Scam',
      confidence: 94,
      risk_score: 8.7,
      risk_level: 'High',
      explanation: 'Suspicious payment request',
      indicators: ['UPI payment language detected'],
    },
    regional_warning: {
      language: 'hi',
      warning_text: 'Scam score: 8.7/10',
      tts_enabled: true,
      accessibility_mode: true,
    },
    government_report: {report_required: true, approved_by_user: false},
  };

  expect(response.government_report.report_required).toBe(true);
});
