<div align="center">

<img src="site/assets/img/logo-256.png" width="112" height="112" alt="Yadavar logo" />

# Yadavar · یادآور

**The private Persian (Shamsi / Jalali) calendar & event reminder app**

Birthdays, anniversaries, memorials, Iranian holidays and daily routines. Free, no ads, no account and no tracking.

[![Version](https://img.shields.io/badge/version-3.5.0-c4956a)](https://github.com/shahabahreini/yadavar-privacy/releases/latest)
[![Platforms](https://img.shields.io/badge/platforms-Android%20·%20iOS%20·%20macOS%20·%20Windows%20·%20Linux-8fa387)](https://shahabahreini.github.io/yadavar-privacy/#download)
[![Price](https://img.shields.io/badge/price-free-8ba4b8)](https://shahabahreini.github.io/yadavar-privacy/)
[![Privacy](https://img.shields.io/badge/tracking-none-9e8aae)](https://shahabahreini.github.io/yadavar-privacy/privacy.html)

[**Website**](https://shahabahreini.github.io/yadavar-privacy/) · [**وب‌سایت فارسی**](https://shahabahreini.github.io/yadavar-privacy/fa/) · [Privacy](https://shahabahreini.github.io/yadavar-privacy/privacy.html) · [Support](https://shahabahreini.github.io/yadavar-privacy/support.html) · [Issues](https://github.com/shahabahreini/yadavar-privacy/issues)

<img src="site/assets/og/og-en.jpg" width="720" alt="Yadavar Persian calendar app on a phone" />

</div>

This repository hosts the public website, privacy policy, support pages, release downloads and issue tracker for **Yadavar (یادآور)**.

## Download

| Platform | Get it |
|---|---|
| Android | [Google Play](https://play.google.com/store/apps/details?id=com.yadavar.app) · [Signed APK](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-Android.apk) |
| iPhone & iPad (iOS 15+) | [App Store](https://apps.apple.com/us/app/yadavar/id6786910689) |
| macOS (universal, notarized) | [Yadavar-macOS.dmg](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-macOS.dmg) |
| Windows 10/11 | [Yadavar-Windows-Setup.exe](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-Windows-Setup.exe) |
| Linux AppImage | [x64](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-Linux-x86_64.AppImage) · [arm64](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-Linux-arm64.AppImage) |
| Debian / Ubuntu (.deb) | [x64](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-Linux-amd64.deb) · [arm64](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-Linux-arm64.deb) |
| Fedora / RHEL (.rpm) | [x64](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-Linux-x86_64.rpm) · [arm64](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/Yadavar-Linux-aarch64.rpm) |

Desktop links always point at the newest release. Checksums: [SHA256SUMS.txt](https://github.com/shahabahreini/yadavar-privacy/releases/latest/download/SHA256SUMS.txt).

## Features

- **Shamsi calendar** with optional Gregorian dates and Iranian holidays
- **Birthdays** with exact age, zodiac, Chinese zodiac, birthstone and Zoroastrian sign
- **Anniversaries & memorials** with Persian ordinals and year/month countdowns
- **Flexible reminders**: several alerts per event; repeat weekly on chosen days, monthly (or on the last day), seasonally, yearly or every N days; daily reminders up to 4×/day; Tehran time or device clock
- **Categories & private mode**: 10 built-in categories plus your own
- **Encrypted backups** (AES-256-GCM) to a file or your own Google Drive app folder
- **Desktop & iPad layout**: sidebar, dashboard, month view, keyboard shortcuts
- **Private by design**: no account, no ads, no analytics, no tracking SDKs

## Privacy in one paragraph

Events and settings are stored only on your device. Yadavar has no server and no account system. The app goes online only when you ask it to: to download public holidays (`basemax.github.io`, `api.persian-calendar.ir`) or to use the optional Google Drive backup, which is limited to the `drive.appdata` app folder. Read the full [Privacy Policy](./PRIVACY_POLICY.md).

## Report or request

- [Report a bug](../../issues/new?template=bug_report.md)
- [Request a feature](../../issues/new?template=feature_request.md)
- [Ask a support question](../../issues/new?template=support_question.md)
- Email: [shahabahreini@hotmail.com](mailto:shahabahreini@hotmail.com) (security reports: see [SECURITY.md](./SECURITY.md))

## About this repository

| Path | What it is |
|---|---|
| `site/` | The published GitHub Pages site (English + Persian `fa/`), with assets, `sitemap.xml`, `robots.txt`, `llms.txt` and `llms-full.txt` |
| `tools/content.py` | Single source of truth for all site copy (English and Persian) |
| `tools/build_site.py` | Generates every page, the markdown twins, sitemap, `llms*.txt`, `PRIVACY_POLICY.md` and `SUPPORT.md` |
| `.github/workflows/pages.yml` | Deploys `site/` to GitHub Pages on every push to `main` |

To update the site, edit `tools/content.py` and run:

```bash
python3 tools/build_site.py
```

## Maintainer

**Shahab Bahreini Jangjoo** · [shahabahreini@hotmail.com](mailto:shahabahreini@hotmail.com)
