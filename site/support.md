# Support & FAQ: Yadavar

Canonical: https://shahabahreini.github.io/yadavar-privacy/support.html

## Frequently asked questions

### Is Yadavar free?

Yes. Yadavar is free on Google Play, the App Store and as direct downloads for macOS, Windows and Linux, and it shows no ads.

### Where is my data stored?

Your events and settings are stored locally on your device. There is no Yadavar server. Backups are only created when you choose to make them.

### Do I need an account?

No. Yadavar works without any account. Connecting Google Drive is optional and only used for backups.

### Can I use Yadavar without Google Drive?

Yes. All calendar and reminder features work without a Google account. You can also back up to a local file.

### What Google permission does Yadavar request?

Only the restricted `drive.appdata` scope, plus your account email to show which account is connected. `drive.appdata` gives access to Yadavar's own hidden app folder, not to your regular Drive files.

### How do I move my events to a new phone or computer?

On the old device, create a backup in Settings (to a file or Google Drive). On the new device, restore it. You will see a preview and can choose to replace or add to existing events.

### What happens if I forget an encrypted backup passphrase?

Encrypted backups cannot be restored without the passphrase. The passphrase is never sent to the developer, so it cannot be recovered.

### Why do my reminders follow Tehran time?

By default, reminders use Tehran time so Iranian dates line up. If you live abroad, turn on «اعلان بر اساس ساعت دستگاه» in notification settings to use your device clock. Since 3.4.0, the time picker also shows Tehran time next to yours.

### I changed the default reminder time. Which events move?

Since version 3.4.0, Yadavar asks: only events still on the old default time, all events, or only new events. Daily reminders keep their own times, and holidays can follow the default or have their own time.

### Reminders don't arrive on Android. What should I check?

Allow notifications and exact alarms for Yadavar, turn off battery optimisation for the app, and use the test notification in Settings. Reminders are scheduled on your device and survive restarts.

### Which platforms are supported?

Android phones and tablets, iPhone and iPad (iOS 15+), macOS (universal), Windows 10/11 and Linux (AppImage, .deb and .rpm for x64 and arm64).

### How do I delete my data?

Delete events in the app, delete any backup files you created, clear app data or uninstall the app. You can also delete Drive backups in the app and revoke Google access from your Google Account permissions page.

## Contact

Email [shahabahreini@hotmail.com](mailto:shahabahreini@hotmail.com). For the fastest help, include your app version (Settings → About), platform, operating system version, device model and clear steps to reproduce the problem. Screenshots help too.

## GitHub Issues

Public bug reports, feature requests and questions are tracked on GitHub. Please search existing issues first, and never post personal data in a public issue.

- Report a bug: https://github.com/shahabahreini/yadavar-privacy/issues/new?template=bug_report.md
- Request a feature: https://github.com/shahabahreini/yadavar-privacy/issues/new?template=feature_request.md
- Ask a question: https://github.com/shahabahreini/yadavar-privacy/issues/new?template=support_question.md

## Before reporting a bug

- Update Yadavar to the latest version.
- Restart the app and try again.
- Search existing GitHub issues to avoid duplicates.
- For backup problems, say whether you used a local file or Google Drive.
