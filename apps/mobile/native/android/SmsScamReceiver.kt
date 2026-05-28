package ai.rakshak.mobile

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.provider.Telephony

class SmsScamReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action != Telephony.Sms.Intents.SMS_RECEIVED_ACTION) {
            return
        }

        val messages = Telephony.Sms.Intents.getMessagesFromIntent(intent)
        val body = messages.joinToString(separator = "\n") { it.messageBody.orEmpty() }
        val sender = messages.firstOrNull()?.originatingAddress

        // Forward only after explicit user consent stored by the app.
        // The React Native bridge should enqueue this text for /v1/analyze.
        ScamMonitoringBridge.enqueueSms(context, sender, body)
    }
}
