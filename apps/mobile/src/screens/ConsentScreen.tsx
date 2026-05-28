import React, {useState} from 'react';
import {SafeAreaView, StyleSheet, Switch, Text, TouchableOpacity, View} from 'react-native';
import {requestMonitoringPermissions} from '../services/permissions';

type Props = {
  onComplete: (consent: boolean) => void;
};

export function ConsentScreen({onComplete}: Props) {
  const [accepted, setAccepted] = useState(false);

  async function continueWithConsent() {
    if (accepted) {
      await requestMonitoringPermissions();
    }
    onComplete(accepted);
  }

  return (
    <SafeAreaView style={styles.page}>
      <Text style={styles.brand}>Rakshak AI</Text>
      <Text style={styles.title}>Scam protection with consent-first monitoring</Text>
      <View style={styles.panel}>
        <Text style={styles.copy}>
          Rakshak AI can scan SMS, notification snippets, QR links, and user-shared text. Suspicious links open only inside a protected cloud sandbox.
        </Text>
        <View style={styles.row}>
          <Text style={styles.label}>Enable scam monitoring</Text>
          <Switch value={accepted} onValueChange={setAccepted} />
        </View>
      </View>
      <TouchableOpacity style={styles.button} onPress={continueWithConsent}>
        <Text style={styles.buttonText}>Continue</Text>
      </TouchableOpacity>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  page: {flex: 1, backgroundColor: '#071015', padding: 24, justifyContent: 'center'},
  brand: {color: '#7df7c1', fontSize: 18, fontWeight: '700'},
  title: {color: '#f4fbf8', fontSize: 30, fontWeight: '800', marginTop: 12},
  panel: {backgroundColor: '#101c24', borderRadius: 8, padding: 18, marginVertical: 24},
  copy: {color: '#b8c7c2', fontSize: 15, lineHeight: 22},
  row: {alignItems: 'center', flexDirection: 'row', justifyContent: 'space-between', marginTop: 20},
  label: {color: '#eef8f4', fontSize: 16, fontWeight: '600'},
  button: {backgroundColor: '#18d38b', borderRadius: 8, alignItems: 'center', padding: 16},
  buttonText: {color: '#04100b', fontWeight: '800', fontSize: 16},
});
