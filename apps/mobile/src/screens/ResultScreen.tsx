import React from 'react';
import {SafeAreaView, ScrollView, StyleSheet, Text, TouchableOpacity, View} from 'react-native';
import {approveReport} from '../services/api';
import {speakWarning} from '../services/tts';
import type {AnalysisResponse} from '../types';

type Props = {
  result: AnalysisResponse;
  onDone: () => void;
};

export function ResultScreen({result, onDone}: Props) {
  const riskColor = result.detection.risk_score >= 7 ? '#ff6961' : result.detection.risk_score >= 4 ? '#f6c85f' : '#18d38b';

  async function approve() {
    await approveReport(result.analysis_id);
    onDone();
  }

  return (
    <SafeAreaView style={styles.page}>
      <ScrollView contentContainerStyle={styles.content}>
        <Text style={styles.heading}>Analysis result</Text>
        <View style={[styles.scorePanel, {borderColor: riskColor}]}>
          <Text style={[styles.score, {color: riskColor}]}>{result.detection.risk_score}/10</Text>
          <Text style={styles.level}>{result.detection.risk_level} risk</Text>
          <Text style={styles.type}>{result.detection.scam_type}</Text>
        </View>
        <Text style={styles.warning}>{result.regional_warning.warning_text}</Text>
        <TouchableOpacity style={styles.secondaryButton} onPress={() => speakWarning(result.regional_warning.warning_text, result.regional_warning.language)}>
          <Text style={styles.secondaryText}>Read warning aloud</Text>
        </TouchableOpacity>
        <Text style={styles.sectionTitle}>Why it looks risky</Text>
        {result.detection.indicators.map(item => (
          <Text key={item} style={styles.indicator}>- {item}</Text>
        ))}
        {result.government_report.report_required ? (
          <TouchableOpacity style={styles.button} onPress={approve}>
            <Text style={styles.buttonText}>Approve report draft</Text>
          </TouchableOpacity>
        ) : null}
        <TouchableOpacity style={styles.secondaryButton} onPress={onDone}>
          <Text style={styles.secondaryText}>Back to dashboard</Text>
        </TouchableOpacity>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  page: {flex: 1, backgroundColor: '#071015'},
  content: {padding: 20, paddingBottom: 40},
  heading: {color: '#f4fbf8', fontSize: 28, fontWeight: '800', marginVertical: 20},
  scorePanel: {backgroundColor: '#101c24', borderRadius: 8, borderWidth: 1, padding: 18},
  score: {fontSize: 42, fontWeight: '900'},
  level: {color: '#eef8f4', fontSize: 18, fontWeight: '800'},
  type: {color: '#9eb1aa', marginTop: 4},
  warning: {color: '#f4fbf8', fontSize: 18, lineHeight: 28, marginTop: 20},
  sectionTitle: {color: '#eaf7f3', fontSize: 18, fontWeight: '800', marginTop: 24},
  indicator: {color: '#b8c7c2', marginTop: 8},
  button: {backgroundColor: '#18d38b', borderRadius: 8, alignItems: 'center', padding: 16, marginTop: 24},
  buttonText: {color: '#04100b', fontWeight: '900', fontSize: 16},
  secondaryButton: {borderColor: '#29424a', borderWidth: 1, borderRadius: 8, alignItems: 'center', padding: 14, marginTop: 14},
  secondaryText: {color: '#d7e7e2', fontWeight: '800'},
});
