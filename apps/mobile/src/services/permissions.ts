import {Platform} from 'react-native';
import {PERMISSIONS, RESULTS, requestMultiple} from 'react-native-permissions';

export async function requestMonitoringPermissions(): Promise<boolean> {
  if (Platform.OS !== 'android') {
    return false;
  }

  const result = await requestMultiple([
    PERMISSIONS.ANDROID.RECEIVE_SMS,
    PERMISSIONS.ANDROID.READ_SMS,
    PERMISSIONS.ANDROID.POST_NOTIFICATIONS,
  ]);

  return Object.values(result).every(value => value === RESULTS.GRANTED);
}
