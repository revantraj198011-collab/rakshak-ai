import React, {useState} from 'react';
import {ConsentScreen} from './screens/ConsentScreen';
import {DashboardScreen} from './screens/DashboardScreen';
import {ResultScreen} from './screens/ResultScreen';
import {ScanScreen} from './screens/ScanScreen';
import type {AnalysisResponse} from './types';

type Screen = 'consent' | 'dashboard' | 'scan' | 'result';

export default function App() {
  const [screen, setScreen] = useState<Screen>('consent');
  const [result, setResult] = useState<AnalysisResponse | null>(null);

  if (screen === 'consent') {
    return <ConsentScreen onComplete={() => setScreen('dashboard')} />;
  }
  if (screen === 'scan') {
    return <ScanScreen onResult={value => {
      setResult(value);
      setScreen('result');
    }} />;
  }
  if (screen === 'result' && result) {
    return <ResultScreen result={result} onDone={() => setScreen('dashboard')} />;
  }
  return <DashboardScreen onScan={() => setScreen('scan')} />;
}
