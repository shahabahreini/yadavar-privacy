# Changelog

Notable public-support and app-documentation updates for Yadavar.

## 3.5.0 - December 2026

### App

- Weekly, monthly and seasonal events now remind you on every occurrence. On Android and iOS they used to remind only on their first date.
- Weekly events: pick the days of the week (for example Saturday and Tuesday).
- New repeats: every few weeks, months, years or days, and «آخرین روز ماه» (the last day of every month) for bills and payments.
- Under the repeat options, a plain sentence says when the reminder will come. Each repeat type has its own detail page (this week's days, the next dates, the four seasons).
- A new time picker, everywhere in the app: an hour grid, quick minutes and an exact-minute field.
- Each category has its own color in the calendar, with a small legend under the month.
- Birthday page redesigned: the age next to the countdown, and the zodiac sign as a constellation in a wheel of stars. Zoroastrian signs now match the western sign for every month.
- Home shows a calm warning if notifications are off or not allowed.
- Changing the default «days before» reminder asks which events it applies to.
- Backup and restore are more reliable: a partial backup replaces only its own categories, and a damaged file can't leave the app half-restored.

## 3.4.0 - December 2026

### App

- When you change the default reminder time, Yadavar asks where it applies: events still on the old default, all events, or only new events.
- Holiday reminders can follow the default time or use their own time, instead of a fixed 09:00.
- If reminders follow Tehran time and your device is in another time zone, the time picker shows Tehran time next to your device's time.
- Fixed a reminder firing again after being moved later on the same day, and reminders moved to a time that already passed.

### Public site

- Redesigned website with features, screenshots, platform downloads (including Linux arm64) and an English + Persian (`/fa/`) version.
- Fixed Linux download links to match the release file names.
- Search and AI discovery: structured data (JSON-LD), sitemap, robots.txt, `llms.txt`, `llms-full.txt` and markdown versions of each page.
- Privacy policy now also covers Google sign-in token storage, the local diagnostics log and exact Google scopes.
- Support page has an expanded FAQ (reminders, Tehran time, moving devices, Android delivery).

## 3.3.0 - November 2026

### What's New & Improvements

- Redesigned desktop and iPad layouts. Home is a dashboard. The calendar is a full month view with event names. Settings uses two panes, and the event window fits without scrolling.
- Birthdays show the age, zodiac and Zoroastrian sign as an illuminated Persian panel (shamseh, rosette, toranj).
- An anniversary's count is shown in digits under its title (e.g. «۴۱امین سالگرد»).
- On Windows and macOS the title bar blends into the app, the window remembers its size and position, and there are keyboard shortcuts.
- Desktop reminder notifications are right-to-left and styled for each OS. They show the date and can open the event directly.
- Settings → About links to the website and the desktop downloads.
- Release files now have fixed names, so download links always point at the latest release. A signed Android APK is now available alongside Google Play.

## 3.0.3 - September 2026

### What's New & Improvements

- Fixed the bottom menu overlapping the Android navigation bar (gesture and 3-button navigation).
- App now opens on the home screen instead of Settings.
- Added a help card to quickly add a new event when the list is empty.
- Visual improvements and better app stability.
- Direct desktop builds published for macOS (`.dmg`), Windows (`.exe`), and Linux (`.deb`, `.AppImage`, `.rpm`).
- Added official download links for Google Play Store, Apple App Store, and GitHub Releases on the public support page.

## 2.3.0 - July 2026

### Added

- Public support repository for privacy information, support questions, bug reports, and feature requests.
- Official Privacy Policy and Support URLs for App Store metadata.
- Optional Google Drive backup documentation for the restricted `drive.appdata` app folder.
- Optional AES-256-GCM backup encryption documentation.
- Public issue templates for bugs, feature requests, and support questions.

### App Notes

- Events, reminders, categories, and app settings are stored locally on device.
- Local backup/export and Google Drive backup are user-initiated.
- Reminder notifications are local device notifications.
- Persian holiday data can be fetched from public third-party calendar APIs.
