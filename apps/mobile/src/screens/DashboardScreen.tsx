import React, {useEffect, useState} from 'react';
import {SafeAreaView, StyleSheet, Text, TouchableOpacity, View} from 'react-native';
import {getAnalyticsSummary} from '../services/api';
import type {AnalyticsSummary} from '../types';

type Props = {
  onScan: () => void;
};

export function DashboardScreen({onScan}: Props) {
  const [summary, setSummary] = useState<AnalyticsSummary>({
    blocked_scams: 0,
    high_risk_alerts: 0,
    reports_prepared: 0,
  });

  useEffect(() => {
    getAnalyticsSummary()
      .then(setSummary)
      .catch(() => undefined);
  }, []);

  return (
    <SafeAreaView style={styles.page}>
      <Text style={styles.brand}>Rakshak AI</Text>
      <Text style={styles.heading}>Protection dashboard</Text>
      <View style={styles.grid}>
        <Metric label="Blocked scams" value={String(summary.blocked_scams)} />
        <Metric label="High risk alerts" value={String(summary.high_risk_alerts)} />
        <Metric label="Reports ready" value={String(summary.reports_prepared)} />
        <Metric label="Elder mode" value="On" />
      </View>
      <View style={styles.heatmap}>
        <Text style={styles.sectionTitle}>Scam heatmap</Text>
        <View style={styles.heatRow}>
          {['KYC', 'UPI', 'Courier', 'Jobs', 'APK'].map((item, index) => (
            <View key={item} style={[styles.heatCell, {opacity: 0.35 + index * 0.12}]}>
              <Text style={styles.heatText}>{item}</Text>
            </View>
          ))}
        </View>
      </View>
      <TouchableOpacity style={styles.button} onPress={onScan}>
        <Text style={styles.buttonText}>Scan message or link</Text>
      </TouchableOpacity>
    </SafeAreaView>
  );
}

function Metric({label, value}: {label: string; value: string}) {
  return (
    <View style={styles.metric}>
      <Text style={styles.metricValue}>{value}</Text>
      <Text style={styles.metricLabel}>{label}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  page: {flex: 1, backgroundColor: '#071015', padding: 20},
  brand: {color: '#7df7c1', fontSize: 16, fontWeight: '800', marginTop: 12},
  heading: {color: '#f4fbf8', fontSize: 28, fontWeight: '800', marginTop: 8},
  grid: {flexDirection: 'row', flexWrap: 'wrap', gap: 12, marginTop: 22},
  metric: {backgroundColor: '#101c24', borderRadius: 8, padding: 16, width: '47%'},
  metricValue: {color: '#ffffff', fontSize: 28, fontWeight: '900'},
  metricLabel: {color: '#9eb1aa', marginTop: 4},
  heatmap: {marginTop: 28},
  sectionTitle: {color: '#eaf7f3', fontSize: 18, fontWeight: '800'},
  heatRow: {flexDirection: 'row', gap: 8, marginTop: 12},
  heatCell: {backgroundColor: '#ff6961', borderRadius: 6, paddingVertical: 18, flex: 1, alignItems: 'center'},
  heatText: {color: '#fff', fontSize: 11, fontWeight: '700'},
  button: {backgroundColor: '#18d38b', borderRadius: 8, alignItems: 'center', padding: 16, marginTop: 'auto'},
  buttonText: {color: '#04100b', fontWeight: '900', fontSize: 16},
});
