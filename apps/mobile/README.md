# Rakshak AI Mobile

React Native app skeleton for Android and iOS.

## Platform Notes

- Android SMS scanning requires runtime SMS permissions and Play Store policy review.
- WhatsApp monitoring must use Android Notification Listener consent only. It must not scrape private chats or bypass encryption.
- iOS does not allow equivalent SMS or WhatsApp background monitoring; users can share suspicious text/links into the app.
- Local storage should use encrypted storage in production.

## Main Screens

- Consent and onboarding
- Dashboard with risk analytics
- Manual scan
- Analysis result
- Report review and approval
- Elder protection settings
