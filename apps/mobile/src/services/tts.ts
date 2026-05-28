import Tts from 'react-native-tts';

export async function speakWarning(text: string, language: string): Promise<void> {
  await Tts.setDefaultLanguage(language).catch(() => undefined);
  Tts.stop();
  Tts.speak(text);
}
