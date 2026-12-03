# Privacy Policy: Yadavar

Last updated: December 3, 2026

Canonical: https://shahabahreini.github.io/yadavar-privacy/privacy.html

**In short**

- Your events and settings stay on your device. There is no Yadavar account or server.
- No ads, no analytics and no tracking SDKs. Your data is never sold.
- The app only goes online when you ask it to: to download public holidays or to use the optional Google Drive backup.
- Backups are optional and can be encrypted with AES-256-GCM.

Yadavar (یادآور) is a Persian calendar and reminder app for Android, iOS, iPadOS, macOS, Windows and Linux, developed by Shahab Bahreini Jangjoo. This policy explains what information the app handles, where it is kept and how you control it.

## Data stored on your device

Yadavar stores your events, event notes, categories, reminder settings and app preferences locally in the app's storage on your device. This information is not sent to a Yadavar server; none exists. You do not need an account to use Yadavar.

## Backups and export

You can create a local backup file. You decide where it is saved or shared through your device's share sheet or file dialog.

Yadavar also supports **optional** Google Drive backup. When you connect Google Drive, the app signs in with Google OAuth 2.0 (with PKCE) and requests these scopes:

- `drive.appdata`: read and write only Yadavar's own hidden app folder in your Drive. The app cannot see your other Drive files.
- `openid` and `userinfo.email`: show which Google account is connected.

Google sign-in tokens are stored in your operating system's secure storage: Keychain on iOS, iPadOS and macOS, Android Keystore-backed storage, DPAPI on Windows, or Secret Service/KWallet on Linux. They are only used to talk to Google. You can disconnect at any time in the app or from your [Google Account permissions](https://myaccount.google.com/permissions) page.

Backup encryption is optional. If you enable it, backup files are encrypted with AES-256-GCM, using a key derived from your passphrase (PBKDF2), before they are saved or uploaded. Your passphrase never leaves your device and is not sent to the developer.

## Notifications

Reminders are local notifications scheduled by your device. Yadavar does not use remote push notifications. To deliver reminders on time, Android may ask for permission to post notifications, schedule exact alarms, restore reminders after a restart and vibrate. iOS and iPadOS ask for notification permission.

## Holiday data

If you choose to fetch public Persian holidays, the app downloads public calendar data from `basemax.github.io` (persian-holidays-api) and `api.persian-calendar.ir`. These requests only ask for the calendar year and never include your personal events. Like any website, these services may see your IP address, under their own privacy policies.

## Diagnostics

To help with troubleshooting, for example Google Drive connection problems, Yadavar keeps a short, size-limited log on your device. Values such as tokens, passwords and secrets are redacted. The log stays on your device unless you choose to share a troubleshooting report, for example by email to support.

## Links that open outside the app

Links to the Yadavar website, app stores or GitHub open in your browser or store app. Those sites have their own privacy policies.

## What we do not do

- We do not sell or share your personal information.
- We do not use advertising SDKs.
- We do not use analytics or third-party tracking SDKs.
- We do not operate a server that stores your calendar events.
- We do not track you across apps or websites.

## Data retention and deletion

Your data stays on your device until you delete it. You can delete events in the app, remove local data by clearing app data or uninstalling the app, and delete Google Drive backups from inside the app. You can revoke Google access from your Google Account permissions page at any time.

## Children's privacy

Yadavar is not directed at children under 13, and we do not knowingly collect personal information from children.

## Your rights

Because your data is not stored on our servers, you can access, export, correct or delete it directly in the app. For any privacy question or request, under the GDPR, CCPA or similar laws, contact us using the details below.

## Changes to this policy

This policy may be updated as Yadavar changes. The latest version is always posted on this page with an updated date.

## Contact

For privacy questions or requests, contact Shahab Bahreini Jangjoo at [shahabahreini@hotmail.com](mailto:shahabahreini@hotmail.com).
