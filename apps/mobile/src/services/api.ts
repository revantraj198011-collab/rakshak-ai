import axios from 'axios';
import type {AnalysisRequest, AnalysisResponse, AnalyticsSummary} from '../types';

const client = axios.create({
  baseURL: process.env.RAKSHAK_API_URL ?? 'http://10.0.2.2:8000',
  timeout: 20000,
});

export async function analyzeMessage(payload: AnalysisRequest): Promise<AnalysisResponse> {
  const response = await client.post<AnalysisResponse>('/v1/analyze', payload);
  return response.data;
}

export async function approveReport(analysisId: string): Promise<void> {
  await client.post(`/v1/reports/${analysisId}/approve`);
}

export async function getAnalyticsSummary(): Promise<AnalyticsSummary> {
  const response = await client.get<AnalyticsSummary>('/v1/analytics/summary');
  return response.data;
}
