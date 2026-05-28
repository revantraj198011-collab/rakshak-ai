import EncryptedStorage from 'react-native-encrypted-storage';

export async function setSecureItem(key: string, value: unknown): Promise<void> {
  await EncryptedStorage.setItem(key, JSON.stringify(value));
}

export async function getSecureItem<T>(key: string): Promise<T | null> {
  const value = await EncryptedStorage.getItem(key);
  return value ? (JSON.parse(value) as T) : null;
}

export async function removeSecureItem(key: string): Promise<void> {
  await EncryptedStorage.removeItem(key);
}
