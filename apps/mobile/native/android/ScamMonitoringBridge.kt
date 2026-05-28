package ai.rakshak.mobile

import android.content.Context

object ScamMonitoringBridge {
    fun enqueueSms(context: Context, sender: String?, body: String) {
        if (!ConsentStore.isMonitoringEnabled(context)) {
            return
        }
        // Production app should bridge to JS or WorkManager with encrypted local queueing.
    }

    fun enqueueNotification(context: Context, source: String, title: String?, text: String) {
        if (!ConsentStore.isMonitoringEnabled(context)) {
            return
        }
        // Production app should bridge to JS or WorkManager with encrypted local queueing.
    }
}
