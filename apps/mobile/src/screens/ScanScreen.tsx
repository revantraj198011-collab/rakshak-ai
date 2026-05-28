import React, {useState} from 'react';
import {ActivityIndicator, Platform, SafeAreaView, StyleSheet, Text, TextInput, TouchableOpacity} from 'react-native';
import {analyzeMessage} from '../services/api';
import type {AnalysisResponse} from '../types';

type Props = {
  onResult: (result: AnalysisResponse) => void;
};

export function ScanScreen({onResult}: Props) {
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(false);

  async function scan() {
    setLoading(true);
    try {
      const result = await analyzeMessage({
        source: 'manual',
        message_text: message,
        region: 'Bihar',
        preferred_language: 'hi',
        device_metadata: {platform: Platform.OS === 'android' ? 'android' : 'ios'},
        user_consent: true,
      });
      onResult(result);
    } finally {
      setLoading(false);
    }
  }

  return (
    <SafeAreaView style={styles.page}>
      <Text style={styles.heading}>Scan suspicious text</Text>
      <TextInput
        style={styles.input}
        multiline
        value={message}
        onChangeText={setMessage}
        placeholder="Paste SMS, WhatsApp notification text, UPI URL, or suspicious link"
        placeholderTextColor="#78908a"
      />
      <TouchableOpacity disabled={loading || !message.trim()} style={styles.button} onPress={scan}>
        {loading ? <ActivityIndicator color="#04100b" /> : <Text style={styles.buttonText}>Analyze safely</Text>}
      </TouchableOpacity>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  page: {flex: 1, backgroundColor: '#071015', padding: 20},
  heading: {color: '#f4fbf8', fontSize: 28, fontWeight: '800', marginVertical: 20},
  input: {backgroundColor: '#101c24', color: '#eef8f4', borderRadius: 8, padding: 16, minHeight: 220, textAlignVertical: 'top'},
  button: {backgroundColor: '#18d38b', borderRadius: 8, alignItems: 'center', padding: 16, marginTop: 18},
  buttonText: {color: '#04100b', fontWeight: '900', fontSize: 16},
});
