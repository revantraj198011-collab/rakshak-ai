package ai.rakshak.mobile

import android.service.notification.NotificationListenerService
import android.service.notification.StatusBarNotification

class WhatsAppNotificationListener : NotificationListenerService() {
    override fun onNotificationPosted(sbn: StatusBarNotification) {
        if (sbn.packageName != "com.whatsapp" && sbn.packageName != "com.whatsapp.w4b") {
            return
        }

        val extras = sbn.notification.extras
        val title = extras.getCharSequence("android.title")?.toString()
        val text = extras.getCharSequence("android.text")?.toString()

        if (!text.isNullOrBlank()) {
            // Notification text only. This does not read private chats or bypass encryption.
            ScamMonitoringBridge.enqueueNotification(applicationContext, "whatsapp_notification", title, text)
        }
    }
}
