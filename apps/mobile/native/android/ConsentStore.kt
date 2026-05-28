package ai.rakshak.mobile

import android.content.Context

object ConsentStore {
    fun isMonitoringEnabled(context: Context): Boolean {
        val prefs = context.getSharedPreferences("rakshak_consent", Context.MODE_PRIVATE)
        return prefs.getBoolean("monitoring_enabled", false)
    }
}
