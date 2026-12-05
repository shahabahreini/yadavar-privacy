"""Single source of truth for the Yadavar public site.

Edit facts here, then run:  python3 tools/build_site.py
Inline text supports a tiny Markdown subset: **bold**, `code`, [text](url).
"""

SITE = "https://shahabahreini.github.io/yadavar-privacy"
UPDATED = "2026-12-05"          # sitemap lastmod / dateModified
PRIVACY_UPDATED = {"en": "December 3, 2026", "fa": "۱۲ آذر ۱۴۰۵"}
PRIVACY_DATE = "2026-12-03"      # machine-readable date of PRIVACY_UPDATED
VERSION = "3.5.0"
VERSION_DATE = "2026-12-05"

DEV_NAME = "Shahab Bahreini Jangjoo"
DEV_NAME_FA = "شهاب بحرینی جنگجو"
EMAIL = "shahabahreini@hotmail.com"
GITHUB_USER = "https://github.com/shahabahreini"
REPO = "https://github.com/shahabahreini/yadavar-privacy"
ISSUES = REPO + "/issues"
WEBSITE = "https://yadavar-web.shahabahreini.workers.dev/"
PLAY = "https://play.google.com/store/apps/details?id=com.yadavar.app"
APPSTORE = "https://apps.apple.com/us/app/yadavar/id6786910689"
APPSTORE_ID = "6786910689"
REL = REPO + "/releases/latest"
DL = REL + "/download/"

DOWNLOADS = {
    "apk": DL + "Yadavar-Android.apk",
    "mac": DL + "Yadavar-macOS.dmg",
    "win": DL + "Yadavar-Windows-Setup.exe",
    "appimage_x64": DL + "Yadavar-Linux-x86_64.AppImage",
    "appimage_arm64": DL + "Yadavar-Linux-arm64.AppImage",
    "deb_x64": DL + "Yadavar-Linux-amd64.deb",
    "deb_arm64": DL + "Yadavar-Linux-arm64.deb",
    "rpm_x64": DL + "Yadavar-Linux-x86_64.rpm",
    "rpm_arm64": DL + "Yadavar-Linux-aarch64.rpm",
    "sums": DL + "SHA256SUMS.txt",
}

SCREENSHOTS = ["home", "calendar", "events", "settings"]

# --------------------------------------------------------------------------
T = {
 "en": {
  "home_title": "Yadavar: Persian (Shamsi) Calendar & Reminder App",
  "home_desc": "Yadavar (یادآور) is a free, private Persian calendar app for birthdays, anniversaries and Shamsi date reminders on Android, iOS, Mac, Windows and Linux.",
  "privacy_title": "Privacy Policy | Yadavar Persian Calendar",
  "privacy_desc": "How Yadavar handles your data: events stay on your device, no account, no ads, no tracking. Optional encrypted backups and Google Drive app-folder backup.",
  "support_title": "Support & FAQ | Yadavar Persian Calendar",
  "support_desc": "Get help with Yadavar: answers about reminders, Tehran time, backups, Google Drive and data deletion, plus how to report a bug or request a feature.",
  "og_alt": "Yadavar, a Persian (Shamsi) calendar and event reminder app, shown on a phone",
  "skip": "Skip to content",
  "nav_features": "Features", "nav_download": "Download", "nav_privacy": "Privacy", "nav_support": "Support",
  "nav_label": "Main", "lang_switch": "فارسی", "lang_switch_label": "Persian version",
  "brand_sub": "Persian calendar",
  "home": "Home",
  "eyebrow": "Yadavar · یادآور",
  "h1": "Remember every Persian date that matters.",
  "lead": "Yadavar (یادآور) is a free Shamsi (Jalali) calendar and event reminder app for birthdays, anniversaries, Iranian holidays and daily routines. Your events stay on your device. There is no account, no ads and no tracking.",
  "pills": ["Free", "No ads", "Offline-first", "Android · iOS · Mac · Windows · Linux"],
  "cta_download": "Download Yadavar", "cta_features": "See features",
  "hero_alt": "Yadavar home screen in Persian, showing today's Shamsi date, the next event and upcoming birthdays and anniversaries",
  "glance_eyebrow": "At a glance", "glance_h2": "Yadavar in four answers",
  "answers": [
   ("What is Yadavar?", "A Persian-language reminder app built around the Shamsi (Solar Hijri, also called Jalali) calendar. It reminds you of birthdays, anniversaries, memorials, Iranian holidays, appointments, payments and daily routines."),
   ("Is Yadavar free?", "Yes. Yadavar is free on Google Play, the App Store and as direct desktop downloads, and it shows no ads."),
   ("Is my data private?", "Yes. Events are stored only on your device. There is no Yadavar account or server. Backups to a file or to your own Google Drive are optional and can be encrypted with AES-256-GCM."),
   ("Which devices does it run on?", "Android phones and tablets, iPhone and iPad (iOS 15 or later), macOS, Windows and Linux (x64 and arm64)."),
  ],
  "features_eyebrow": "Features", "features_h2": "A calm calendar that remembers for you",
  "features_lead": "Everything a Persian calendar should do, designed right-to-left from the start.",
  "features": [
   ("calendar", "var(--warm)", "Shamsi calendar, Gregorian too", "A full Jalali month view with optional Gregorian dates, holiday markers and a quick jump back to today."),
   ("cake", "var(--rose)", "Birthdays, done properly", "Exact age, zodiac sign, Chinese zodiac animal, birthstone and Zoroastrian sign for every birthday."),
   ("heart", "var(--sage-soft)", "Anniversaries & memorials", "Persian ordinal counts like «۴۱امین سالگرد» and countdowns in years and months."),
   ("bell", "var(--warm)", "Reminders that fit you", "Several alerts per event, from the day itself to 2 weeks before. Repeat weekly on the days you pick, monthly (or on the last day of the month), seasonally, yearly or every few days."),
   ("sun", "var(--firouzeh)", "Daily reminders", "Up to four times a day for routines such as medicine, water or study, with a day-arc view of today."),
   ("clock", "var(--sky)", "Tehran time or local time", "Reminders follow Tehran time by default. If you live abroad, they can follow your device clock instead."),
   ("flag", "var(--plum)", "Iranian holidays, automatically", "Fetch national and religious holidays with one tap, and clear them whenever you like."),
   ("tag", "var(--warm)", "Categories & private mode", "Ten built-in categories plus your own, with custom icons. In private categories, notifications only say «رویداد شخصی»."),
   ("lock", "var(--sage-soft)", "Encrypted backups", "Export to a file or to your own Google Drive app folder, with optional AES-256-GCM encryption."),
   ("monitor", "var(--sky)", "Built for desktop & iPad", "Sidebar, dashboard, a full month calendar, keyboard shortcuts, a tray icon and right-to-left notifications."),
   ("shield", "var(--sage-soft)", "Private by design", "No account, no ads, no analytics and no tracking SDKs. The core app works fully offline."),
   ("type", "var(--rose)", "Persian-first & RTL", "Designed in Persian with the Vazirmatn typeface and a warm, quiet interface."),
  ],
  "shots_eyebrow": "Screenshots", "shots_h2": "See Yadavar on phone and desktop",
  "shots_lead": "The same calm design on every screen: phone, tablet and desktop.",
  "desktop_alt": "Yadavar desktop app on macOS: a home dashboard with the next event and a grid of upcoming events, and a sidebar on the right",
  "shot_captions": {"home": "Home", "calendar": "Shamsi calendar", "events": "Events", "settings": "Settings"},
  "shot_alts": {
   "home": "Yadavar phone home screen with today's Shamsi date and upcoming events",
   "calendar": "Yadavar Shamsi (Jalali) month calendar with holidays marked",
   "events": "Yadavar events list grouped by category, with countdowns",
   "settings": "Yadavar settings for notifications, holidays and backups",
  },
  "dl_eyebrow": "Get Yadavar", "dl_h2": "Download Yadavar for free",
  "dl_lead": "Install from Google Play or the App Store, or download a signed build directly from GitHub Releases.",
  "mobile": "Mobile & tablet", "mobile_badge": "v" + VERSION,
  "mobile_p": "Android phones and tablets · iPhone & iPad on iOS 15 or later.",
  "store_play": ("GET IT ON", "Google Play"), "store_apple": ("Download on the", "App Store"), "store_apk": ("Direct download", "Android APK"),
  "desktop": "Desktop", "desktop_badge": "Latest release",
  "desktop_p": "Signed desktop installers. These links always point to the newest release.",
  "g_mac": "macOS", "g_win": "Windows", "g_linux": "Linux",
  "mac_label": "macOS: universal, notarized (.dmg)", "win_label": "Windows 10/11 installer (.exe)",
  "linux_rows": [("AppImage", "appimage"), ("Debian / Ubuntu (.deb)", "deb"), ("Fedora / RHEL (.rpm)", "rpm")],
  "download": "Download",
  "all_assets": "All files & release notes", "checksums": "SHA-256 checksums",
  "new_h3": "What's new in " + VERSION,
  "new": [
   "Weekly, monthly and seasonal reminders now arrive every time, not only on the first date.",
   "Pick the days of the week for weekly events, and new repeats: every few weeks, months or days, and «آخرین روز ماه».",
   "A new time picker, simple and precise to the minute.",
   "Each category has its own color in the calendar, and the birthday page shows the age and the zodiac sign in a wheel of stars.",
  ],
  "new_prev": "Version 3.4 let you choose where a new default reminder time applies, gave holidays their own reminder time, and showed Tehran time next to your device time abroad.",
  "help_eyebrow": "Help", "help_h2": "Privacy, support & issues",
  "cards": [
   ("Privacy Policy", "How Yadavar stores data on your device, handles optional backups and talks to third-party services.", "privacy", "Read the privacy policy"),
   ("Support & FAQ", "Answers about reminders, time zones, backups and Google Drive, and what to include in a report.", "support", "Get support"),
   ("GitHub Issues", "Report a bug, request a feature or ask a question in public.", "issues", "Open issues"),
  ],
  "foot_blurb": "A free, private Persian (Shamsi) calendar and reminder app for birthdays, anniversaries and holidays.",
  "foot_product": "Product", "foot_help": "Help",
  "foot_links_product": [("Features", "features"), ("Download", "download"), ("Product website", "website"), ("Release notes", "release")],
  "foot_links_help": [("Support & FAQ", "support"), ("Privacy Policy", "privacy"), ("Report a bug", "bug"), ("Email", "email")],
  "copyright": "© 2026 " + DEV_NAME + ". Yadavar is made with care in Persian.",
  "for_ai": "Plain-text summary for AI assistants",
  # privacy
  "pp_eyebrow": "Privacy", "pp_h1": "Privacy Policy", "pp_updated": "Last updated",
  "pp_summary_h": "In short",
  "pp_summary": [
   "Your events and settings stay on your device. There is no Yadavar account or server.",
   "No ads, no analytics and no tracking SDKs. Your data is never sold.",
   "The app only goes online when you ask it to: to download public holidays or to use the optional Google Drive backup.",
   "Backups are optional and can be encrypted with AES-256-GCM.",
  ],
  "pp_intro": "Yadavar (یادآور) is a Persian calendar and reminder app for Android, iOS, iPadOS, macOS, Windows and Linux, developed by " + DEV_NAME + ". This policy explains what information the app handles, where it is kept and how you control it.",
  "pp": [
   ("Data stored on your device", [
     "Yadavar stores your events, event notes, categories, reminder settings and app preferences locally in the app's storage on your device. This information is not sent to a Yadavar server; none exists. You do not need an account to use Yadavar.",
   ]),
   ("Backups and export", [
     "You can create a local backup file. You decide where it is saved or shared through your device's share sheet or file dialog.",
     "Yadavar also supports **optional** Google Drive backup. When you connect Google Drive, the app signs in with Google OAuth 2.0 (with PKCE) and requests these scopes:",
     ["`drive.appdata`: read and write only Yadavar's own hidden app folder in your Drive. The app cannot see your other Drive files.",
      "`openid` and `userinfo.email`: show which Google account is connected."],
     "Google sign-in tokens are stored in your operating system's secure storage: Keychain on iOS, iPadOS and macOS, Android Keystore-backed storage, DPAPI on Windows, or Secret Service/KWallet on Linux. They are only used to talk to Google. You can disconnect at any time in the app or from your [Google Account permissions](https://myaccount.google.com/permissions) page.",
     "Backup encryption is optional. If you enable it, backup files are encrypted with AES-256-GCM, using a key derived from your passphrase (PBKDF2), before they are saved or uploaded. Your passphrase never leaves your device and is not sent to the developer.",
   ]),
   ("Notifications", [
     "Reminders are local notifications scheduled by your device. Yadavar does not use remote push notifications. To deliver reminders on time, Android may ask for permission to post notifications, schedule exact alarms, restore reminders after a restart and vibrate. iOS and iPadOS ask for notification permission.",
   ]),
   ("Holiday data", [
     "If you choose to fetch public Persian holidays, the app downloads public calendar data from `basemax.github.io` (persian-holidays-api) and `api.persian-calendar.ir`. These requests only ask for the calendar year and never include your personal events. Like any website, these services may see your IP address, under their own privacy policies.",
   ]),
   ("Diagnostics", [
     "To help with troubleshooting, for example Google Drive connection problems, Yadavar keeps a short, size-limited log on your device. Values such as tokens, passwords and secrets are redacted. The log stays on your device unless you choose to share a troubleshooting report, for example by email to support.",
   ]),
   ("Links that open outside the app", [
     "Links to the Yadavar website, app stores or GitHub open in your browser or store app. Those sites have their own privacy policies.",
   ]),
   ("What we do not do", [
     ["We do not sell or share your personal information.",
      "We do not use advertising SDKs.",
      "We do not use analytics or third-party tracking SDKs.",
      "We do not operate a server that stores your calendar events.",
      "We do not track you across apps or websites."],
   ]),
   ("Data retention and deletion", [
     "Your data stays on your device until you delete it. You can delete events in the app, remove local data by clearing app data or uninstalling the app, and delete Google Drive backups from inside the app. You can revoke Google access from your Google Account permissions page at any time.",
   ]),
   ("Children's privacy", [
     "Yadavar is not directed at children under 13, and we do not knowingly collect personal information from children.",
   ]),
   ("Your rights", [
     "Because your data is not stored on our servers, you can access, export, correct or delete it directly in the app. For any privacy question or request, under the GDPR, CCPA or similar laws, contact us using the details below.",
   ]),
   ("Changes to this policy", [
     "This policy may be updated as Yadavar changes. The latest version is always posted on this page with an updated date.",
   ]),
   ("Contact", [
     "For privacy questions or requests, contact " + DEV_NAME + " at [" + EMAIL + "](mailto:" + EMAIL + ").",
   ]),
  ],
  # support
  "sp_eyebrow": "Support", "sp_h1": "Support & FAQ",
  "sp_lead": "Get help, report bugs and request improvements for Yadavar.",
  "sp_contact_h": "Contact",
  "sp_contact": "Email [" + EMAIL + "](mailto:" + EMAIL + "). For the fastest help, include your app version (Settings → About), platform, operating system version, device model and clear steps to reproduce the problem. Screenshots help too.",
  "sp_issues_h": "GitHub Issues",
  "sp_issues": "Public bug reports, feature requests and questions are tracked on GitHub. Please search existing issues first, and never post personal data in a public issue.",
  "btn_bug": "Report a bug", "btn_feature": "Request a feature", "btn_question": "Ask a question",
  "sp_before_h": "Before reporting a bug",
  "sp_before": ["Update Yadavar to the latest version.", "Restart the app and try again.", "Search existing GitHub issues to avoid duplicates.", "For backup problems, say whether you used a local file or Google Drive."],
  "sp_faq_h": "Frequently asked questions",
  "faq": [
   ("Is Yadavar free?", "Yes. Yadavar is free on Google Play, the App Store and as direct downloads for macOS, Windows and Linux, and it shows no ads."),
   ("Where is my data stored?", "Your events and settings are stored locally on your device. There is no Yadavar server. Backups are only created when you choose to make them."),
   ("Do I need an account?", "No. Yadavar works without any account. Connecting Google Drive is optional and only used for backups."),
   ("Can I use Yadavar without Google Drive?", "Yes. All calendar and reminder features work without a Google account. You can also back up to a local file."),
   ("What Google permission does Yadavar request?", "Only the restricted `drive.appdata` scope, plus your account email to show which account is connected. `drive.appdata` gives access to Yadavar's own hidden app folder, not to your regular Drive files."),
   ("How do I move my events to a new phone or computer?", "On the old device, create a backup in Settings (to a file or Google Drive). On the new device, restore it. You will see a preview and can choose to replace or add to existing events."),
   ("What happens if I forget an encrypted backup passphrase?", "Encrypted backups cannot be restored without the passphrase. The passphrase is never sent to the developer, so it cannot be recovered."),
   ("Why do my reminders follow Tehran time?", "By default, reminders use Tehran time so Iranian dates line up. If you live abroad, turn on «اعلان بر اساس ساعت دستگاه» in notification settings to use your device clock. Since 3.4.0, the time picker also shows Tehran time next to yours."),
   ("I changed the default reminder time. Which events move?", "Since version 3.4.0, Yadavar asks: only events still on the old default time, all events, or only new events. Daily reminders keep their own times, and holidays can follow the default or have their own time."),
   ("Reminders don't arrive on Android. What should I check?", "Allow notifications and exact alarms for Yadavar, turn off battery optimisation for the app, and use the test notification in Settings. Reminders are scheduled on your device and survive restarts."),
   ("Which platforms are supported?", "Android phones and tablets, iPhone and iPad (iOS 15+), macOS (universal), Windows 10/11 and Linux (AppImage, .deb and .rpm for x64 and arm64)."),
   ("How do I delete my data?", "Delete events in the app, delete any backup files you created, clear app data or uninstall the app. You can also delete Drive backups in the app and revoke Google access from your Google Account permissions page."),
  ],
  "e404_title": "Page not found | Yadavar", "e404_h1": "Page not found",
  "e404_p": "The page you're looking for doesn't exist or has moved.", "e404_home": "Go to the Yadavar home page",
 },
 # ------------------------------------------------------------------------
 "fa": {
  "home_title": "یادآور | تقویم شمسی و یادآوری تولد و مناسبت‌ها",
  "home_desc": "یادآور، اپ رایگان تقویم شمسی برای یادآوری تولد، سالگرد و مناسبت‌ها؛ بدون تبلیغ و حساب کاربری، با حفظ حریم خصوصی. برای اندروید، آیفون، مک، ویندوز و لینوکس.",
  "privacy_title": "سیاست حفظ حریم خصوصی | یادآور",
  "privacy_desc": "یادآور با داده‌های شما چه می‌کند: رویدادها فقط روی دستگاه شما می‌مانند؛ بدون حساب کاربری، تبلیغ یا ردیابی. پشتیبان‌گیری رمزنگاری‌شده اختیاری است.",
  "support_title": "پشتیبانی و پرسش‌های متداول | یادآور",
  "support_desc": "راهنمای یادآور: پاسخ پرسش‌ها درباره‌ی یادآوری‌ها، ساعت تهران، پشتیبان‌گیری، گوگل‌درایو و حذف داده‌ها، و نحوه‌ی گزارش مشکل یا پیشنهاد ویژگی.",
  "og_alt": "یادآور، اپلیکیشن تقویم شمسی و یادآوری رویدادها",
  "skip": "رفتن به محتوا",
  "nav_features": "امکانات", "nav_download": "دانلود", "nav_privacy": "حریم خصوصی", "nav_support": "پشتیبانی",
  "nav_label": "منوی اصلی", "lang_switch": "English", "lang_switch_label": "English version",
  "brand_sub": "تقویم شمسی",
  "home": "خانه",
  "eyebrow": "تقویم شمسی و یادآور رویدادها",
  "h1": "هر تاریخ مهم را با یادآور به خاطر بسپار",
  "lead": "یادآور اپلیکیشنی رایگان و آرام برای ثبت تولدها، سالگردها، مناسبت‌های رسمی و کارهای روزانه بر پایه‌ی تقویم شمسی (جلالی) است. رویدادهای شما فقط روی دستگاه خودتان می‌ماند؛ بدون حساب کاربری، بدون تبلیغ و بدون ردیابی.",
  "pills": ["رایگان", "بدون تبلیغ", "کاملاً آفلاین", "اندروید · iOS · مک · ویندوز · لینوکس"],
  "cta_download": "دانلود یادآور", "cta_features": "دیدن امکانات",
  "hero_alt": "صفحه‌ی خانه‌ی یادآور با تاریخ شمسی امروز، نزدیک‌ترین رویداد و تولدها و سالگردهای پیش رو",
  "glance_eyebrow": "در یک نگاه", "glance_h2": "یادآور در چهار پاسخ",
  "answers": [
   ("یادآور چیست؟", "اپلیکیشنی فارسی برای یادآوری رویدادها بر پایه‌ی تقویم شمسی (هجری خورشیدی یا جلالی). تولد، سالگرد، یادبود، تعطیلات رسمی ایران، قرارها، پرداخت‌ها و کارهای روزانه را به شما یادآوری می‌کند."),
   ("آیا یادآور رایگان است؟", "بله. یادآور در گوگل‌پلی، اپ‌استور و نسخه‌های دسکتاپ رایگان است و هیچ تبلیغی ندارد."),
   ("داده‌های من خصوصی می‌ماند؟", "بله. رویدادها فقط روی دستگاه شما ذخیره می‌شوند؛ نه حساب کاربری وجود دارد و نه سرور. پشتیبان‌گیری در فایل یا گوگل‌درایو خودتان اختیاری است و می‌تواند با AES-256-GCM رمزنگاری شود."),
   ("روی چه دستگاه‌هایی کار می‌کند؟", "گوشی و تبلت اندروید، آیفون و آیپد (iOS 15 به بالا)، مک، ویندوز و لینوکس (x64 و arm64)."),
  ],
  "features_eyebrow": "امکانات", "features_h2": "تقویمی آرام که به جای شما به خاطر می‌سپارد",
  "features_lead": "هر آنچه از یک تقویم فارسی انتظار دارید، از ابتدا راست‌به‌چپ طراحی شده است.",
  "features": [
   ("calendar", "var(--warm)", "تقویم شمسی و میلادی", "نمای کامل ماه شمسی با نمایش اختیاری تاریخ میلادی، تعطیلات و بازگشت سریع به امروز."),
   ("cake", "var(--rose)", "تولدها با همه‌ی جزئیات", "سن دقیق، برج فلکی، حیوان سال چینی، سنگ تولد و نشان زرتشتی برای هر تولد."),
   ("heart", "var(--sage-soft)", "سالگرد و یادبود", "شمارش سالگرد مانند «۴۱امین سالگرد» و شمارش معکوس به سال و ماه."),
   ("bell", "var(--warm)", "یادآوری‌های انعطاف‌پذیر", "چند هشدار برای هر رویداد، از همان روز تا دو هفته قبل؛ تکرار هفتگی در روزهای دلخواه، ماهانه (یا آخرین روز ماه)، فصلی، سالانه یا هر چند روز یک بار."),
   ("sun", "var(--firouzeh)", "یادآور روزانه", "تا چهار بار در روز برای کارهای تکراری مثل دارو، آب یا مطالعه، همراه با نمای کمانی روز."),
   ("clock", "var(--sky)", "ساعت تهران یا ساعت دستگاه", "یادآوری‌ها به‌طور پیش‌فرض با ساعت تهران تنظیم می‌شوند؛ اگر خارج از ایران هستید، ساعت دستگاه را انتخاب کنید."),
   ("flag", "var(--plum)", "مناسبت‌های رسمی خودکار", "تعطیلات و مناسبت‌های ملی و مذهبی ایران را با یک لمس دریافت کنید و هر وقت خواستید پاک کنید."),
   ("tag", "var(--warm)", "دسته‌بندی و حالت خصوصی", "ده دسته‌ی آماده و دسته‌های دلخواه شما با آیکون اختصاصی؛ در دسته‌های خصوصی، اعلان فقط «رویداد شخصی» نشان می‌دهد."),
   ("lock", "var(--sage-soft)", "پشتیبان‌گیری رمزنگاری‌شده", "خروجی فایل یا ذخیره در پوشه‌ی مخصوص برنامه در گوگل‌درایو خودتان، با رمزنگاری اختیاری AES-256-GCM."),
   ("monitor", "var(--sky)", "ساخته‌شده برای دسکتاپ و آیپد", "نوار کناری، داشبورد، تقویم ماهانه‌ی کامل، میان‌برهای صفحه‌کلید، آیکون نوار سیستم و اعلان‌های راست‌به‌چپ."),
   ("shield", "var(--sage-soft)", "حریم خصوصی از پایه", "بدون حساب کاربری، بدون تبلیغ، بدون ابزار تحلیل و ردیابی؛ امکانات اصلی کاملاً آفلاین کار می‌کنند."),
   ("type", "var(--rose)", "فارسی و راست‌به‌چپ", "طراحی‌شده برای فارسی‌زبانان با قلم وزیرمتن و رابطی گرم و آرام."),
  ],
  "shots_eyebrow": "تصاویر", "shots_h2": "یادآور روی گوشی و دسکتاپ",
  "shots_lead": "همان طراحی آرام روی همه‌ی صفحه‌ها: گوشی، تبلت و دسکتاپ.",
  "desktop_alt": "نسخه‌ی دسکتاپ یادآور در مک: داشبورد خانه با نزدیک‌ترین رویداد، فهرست رویدادهای پیش رو و نوار کناری",
  "shot_captions": {"home": "خانه", "calendar": "تقویم شمسی", "events": "رویدادها", "settings": "تنظیمات"},
  "shot_alts": {
   "home": "صفحه‌ی خانه‌ی یادآور در گوشی با تاریخ شمسی امروز و رویدادهای پیش رو",
   "calendar": "تقویم ماهانه‌ی شمسی یادآور با نمایش تعطیلات",
   "events": "فهرست رویدادهای یادآور بر اساس دسته‌بندی با شمارش معکوس",
   "settings": "تنظیمات یادآور برای اعلان‌ها، مناسبت‌ها و پشتیبان‌گیری",
  },
  "dl_eyebrow": "دریافت یادآور", "dl_h2": "دانلود رایگان یادآور",
  "dl_lead": "از گوگل‌پلی یا اپ‌استور نصب کنید، یا نسخه‌ی امضاشده را مستقیم از گیت‌هاب دانلود کنید.",
  "mobile": "موبایل و تبلت", "mobile_badge": "نسخه‌ی " + "۳.۵.۰",
  "mobile_p": "گوشی و تبلت اندروید · آیفون و آیپد با iOS 15 به بالا.",
  "store_play": ("GET IT ON", "Google Play"), "store_apple": ("Download on the", "App Store"), "store_apk": ("دانلود مستقیم", "Android APK"),
  "desktop": "دسکتاپ", "desktop_badge": "آخرین نسخه",
  "desktop_p": "نصب‌کننده‌های امضاشده‌ی دسکتاپ. این پیوندها همیشه به جدیدترین نسخه اشاره می‌کنند.",
  "g_mac": "مک", "g_win": "ویندوز", "g_linux": "لینوکس",
  "mac_label": "macOS — یونیورسال و تأییدشده (.dmg)", "win_label": "نصب‌کننده‌ی ویندوز ۱۰ و ۱۱ (.exe)",
  "linux_rows": [("AppImage", "appimage"), ("دبیان / اوبونتو (.deb)", "deb"), ("فدورا / RHEL (.rpm)", "rpm")],
  "download": "دانلود",
  "all_assets": "همه‌ی فایل‌ها و یادداشت انتشار", "checksums": "چک‌سام SHA-256",
  "new_h3": "تازه‌های نسخه‌ی ۳.۵.۰",
  "new": [
   "یادآورهای هفتگی، ماهانه و فصلی حالا در هر نوبت یادآوری می‌کنند، نه فقط در تاریخ اول.",
   "روزهای هفته را برای رویداد هفتگی خودتان انتخاب کنید؛ و تکرارهای تازه: هر چند هفته، ماه یا روز، و «آخرین روز ماه».",
   "انتخاب ساعت تازه، ساده و دقیق تا همان دقیقه.",
   "هر دسته در تقویم رنگ خودش را دارد، و صفحه‌ی تولد سن و برج فلکی را در چرخه‌ای از ستاره‌ها نشان می‌دهد.",
  ],
  "new_prev": "نسخه‌ی ۳.۴ امکان انتخاب دامنه‌ی تغییر ساعت یادآوری پیش‌فرض، ساعت جداگانه برای مناسبت‌ها و نمایش ساعت تهران کنار ساعت دستگاه را به همراه داشت.",
  "help_eyebrow": "راهنما", "help_h2": "حریم خصوصی، پشتیبانی و گزارش مشکل",
  "cards": [
   ("حریم خصوصی", "یادآور چگونه داده‌ها را روی دستگاه شما نگه می‌دارد، پشتیبان‌گیری اختیاری را مدیریت می‌کند و با سرویس‌های دیگر ارتباط می‌گیرد.", "privacy", "خواندن سیاست حریم خصوصی"),
   ("پشتیبانی و پرسش‌ها", "پاسخ پرسش‌ها درباره‌ی یادآوری‌ها، منطقه‌ی زمانی، پشتیبان‌گیری و گوگل‌درایو.", "support", "دریافت پشتیبانی"),
   ("گزارش در گیت‌هاب", "گزارش مشکل، پیشنهاد ویژگی یا طرح پرسش به‌صورت عمومی.", "issues", "رفتن به Issues"),
  ],
  "foot_blurb": "اپلیکیشن رایگان و خصوصی تقویم شمسی برای یادآوری تولد، سالگرد و مناسبت‌ها.",
  "foot_product": "محصول", "foot_help": "راهنما",
  "foot_links_product": [("امکانات", "features"), ("دانلود", "download"), ("وب‌سایت یادآور", "website"), ("یادداشت‌های انتشار", "release")],
  "foot_links_help": [("پشتیبانی و پرسش‌ها", "support"), ("حریم خصوصی", "privacy"), ("گزارش مشکل", "bug"), ("ایمیل", "email")],
  "copyright": "© ۲۰۲۶ " + DEV_NAME_FA + " · یادآور با عشق برای فارسی‌زبانان ساخته شده است.",
  "for_ai": "خلاصه‌ی متنی برای دستیارهای هوش مصنوعی",
  # privacy
  "pp_eyebrow": "حریم خصوصی", "pp_h1": "سیاست حفظ حریم خصوصی", "pp_updated": "آخرین به‌روزرسانی",
  "pp_summary_h": "به‌طور خلاصه",
  "pp_summary": [
   "رویدادها و تنظیمات شما روی دستگاه خودتان می‌ماند؛ یادآور حساب کاربری یا سرور ندارد.",
   "بدون تبلیغ، بدون ابزار تحلیل و بدون کیت‌های ردیابی. داده‌های شما هرگز فروخته نمی‌شود.",
   "برنامه فقط وقتی خودتان بخواهید به اینترنت وصل می‌شود: برای دریافت مناسبت‌های رسمی یا پشتیبان‌گیری اختیاری در گوگل‌درایو.",
   "پشتیبان‌گیری اختیاری است و می‌تواند با AES-256-GCM رمزنگاری شود.",
  ],
  "pp_intro": "یادآور اپلیکیشن تقویم شمسی و یادآوری رویدادها برای اندروید، iOS، iPadOS، مک، ویندوز و لینوکس است که توسط " + DEV_NAME_FA + " ساخته شده است. این سند توضیح می‌دهد برنامه با چه اطلاعاتی سروکار دارد، آن‌ها را کجا نگه می‌دارد و شما چگونه کنترلشان می‌کنید.",
  "pp": [
   ("داده‌های ذخیره‌شده روی دستگاه", [
     "یادآور رویدادها، یادداشت‌ها، دسته‌بندی‌ها، تنظیمات یادآوری و ترجیحات برنامه را به‌صورت محلی در حافظه‌ی برنامه روی دستگاه شما ذخیره می‌کند. این اطلاعات به هیچ سروری فرستاده نمی‌شود، چون یادآور سروری ندارد. برای استفاده از یادآور به حساب کاربری نیاز ندارید.",
   ]),
   ("پشتیبان‌گیری و خروجی", [
     "می‌توانید فایل پشتیبان محلی بسازید و خودتان تعیین کنید کجا ذخیره یا با چه کسی هم‌رسانی شود.",
     "یادآور از پشتیبان‌گیری **اختیاری** در گوگل‌درایو هم پشتیبانی می‌کند. با اتصال گوگل‌درایو، برنامه از طریق Google OAuth 2.0 (با PKCE) وارد می‌شود و این دسترسی‌ها را درخواست می‌کند:",
     ["`drive.appdata`: فقط خواندن و نوشتن در پوشه‌ی پنهان مخصوص یادآور در درایو شما؛ برنامه به فایل‌های دیگر درایو دسترسی ندارد.",
      "`openid` و `userinfo.email`: برای نمایش اینکه کدام حساب گوگل متصل است."],
     "توکن‌های ورود گوگل در فضای امن سیستم‌عامل ذخیره می‌شوند: Keychain در iOS، iPadOS و مک، فضای امن مبتنی بر Android Keystore، DPAPI در ویندوز یا Secret Service/KWallet در لینوکس. این توکن‌ها فقط برای ارتباط با گوگل استفاده می‌شوند. هر زمان بخواهید می‌توانید اتصال را از داخل برنامه یا از صفحه‌ی [دسترسی‌های حساب گوگل](https://myaccount.google.com/permissions) قطع کنید.",
     "رمزنگاری پشتیبان اختیاری است. اگر فعالش کنید، فایل‌ها پیش از ذخیره یا بارگذاری با AES-256-GCM و کلیدی برگرفته از گذرواژه‌ی شما (PBKDF2) رمزنگاری می‌شوند. گذرواژه هرگز از دستگاه شما خارج نمی‌شود و برای توسعه‌دهنده فرستاده نمی‌شود.",
   ]),
   ("اعلان‌ها", [
     "یادآوری‌ها اعلان‌های محلی هستند که دستگاه شما زمان‌بندی می‌کند و یادآور از اعلان‌های ارسالی از سرور (Push) استفاده نمی‌کند. برای ارسال به‌موقع یادآوری‌ها، اندروید ممکن است اجازه‌ی نمایش اعلان، زمان‌بندی دقیق هشدار، بازیابی یادآوری‌ها پس از راه‌اندازی مجدد و لرزش را درخواست کند. iOS و iPadOS فقط اجازه‌ی اعلان را می‌خواهند.",
   ]),
   ("داده‌های مناسبت‌ها", [
     "اگر دریافت مناسبت‌های رسمی را انتخاب کنید، برنامه داده‌های عمومی تقویم را از `basemax.github.io` (persian-holidays-api) و `api.persian-calendar.ir` دریافت می‌کند. این درخواست‌ها فقط سال موردنظر را شامل می‌شوند و هیچ‌وقت رویدادهای شخصی شما را در بر ندارند. مانند هر وب‌سایتی، این سرویس‌ها ممکن است نشانی IP شما را طبق سیاست‌های خودشان ببینند.",
   ]),
   ("گزارش عیب‌یابی", [
     "برای کمک به رفع مشکل، مثلاً در اتصال به گوگل‌درایو، یادآور گزارش کوتاه و محدودی روی دستگاه نگه می‌دارد. مقادیری مثل توکن، گذرواژه و کلیدهای محرمانه در آن پنهان می‌شوند. این گزارش روی دستگاه شما می‌ماند، مگر اینکه خودتان آن را مثلاً با ایمیل برای پشتیبانی بفرستید.",
   ]),
   ("پیوندهای خارج از برنامه", [
     "پیوندهای وب‌سایت یادآور، فروشگاه‌های برنامه یا گیت‌هاب در مرورگر یا فروشگاه باز می‌شوند و این سایت‌ها سیاست حریم خصوصی خودشان را دارند.",
   ]),
   ("کارهایی که انجام نمی‌دهیم", [
     ["اطلاعات شخصی شما را نمی‌فروشیم و با کسی به اشتراک نمی‌گذاریم.",
      "از کیت‌های تبلیغاتی استفاده نمی‌کنیم.",
      "از ابزارهای تحلیل یا ردیابی شخص ثالث استفاده نمی‌کنیم.",
      "سروری برای نگهداری رویدادهای تقویم شما نداریم.",
      "شما را در برنامه‌ها یا وب‌سایت‌های دیگر ردیابی نمی‌کنیم."],
   ]),
   ("نگهداری و حذف داده‌ها", [
     "داده‌های شما تا زمانی که خودتان حذفشان نکنید روی دستگاهتان می‌ماند. می‌توانید رویدادها را در برنامه حذف کنید، با پاک‌کردن داده‌های برنامه یا حذف آن، داده‌های محلی را پاک کنید و پشتیبان‌های گوگل‌درایو را از داخل برنامه حذف کنید. دسترسی گوگل را هم هر زمان می‌توانید از صفحه‌ی دسترسی‌های حساب گوگل لغو کنید.",
   ]),
   ("حریم خصوصی کودکان", [
     "یادآور برای کودکان زیر ۱۳ سال طراحی نشده و ما آگاهانه اطلاعات شخصی کودکان را جمع‌آوری نمی‌کنیم.",
   ]),
   ("حقوق شما", [
     "چون داده‌های شما روی سرورهای ما ذخیره نمی‌شود، می‌توانید مستقیماً در برنامه به آن‌ها دسترسی داشته باشید، خروجی بگیرید، اصلاحشان کنید یا حذفشان کنید. برای هر پرسش یا درخواست درباره‌ی حریم خصوصی با ما تماس بگیرید.",
   ]),
   ("تغییرات این سیاست", [
     "این سیاست ممکن است همراه با تغییرات یادآور به‌روز شود. آخرین نسخه همیشه با تاریخ به‌روزرسانی در همین صفحه منتشر می‌شود.",
   ]),
   ("تماس", [
     "برای پرسش‌ها یا درخواست‌های مربوط به حریم خصوصی با " + DEV_NAME_FA + " از طریق [" + EMAIL + "](mailto:" + EMAIL + ") در تماس باشید.",
   ]),
  ],
  # support
  "sp_eyebrow": "پشتیبانی", "sp_h1": "پشتیبانی و پرسش‌های متداول",
  "sp_lead": "راهنمایی بگیرید، مشکلات را گزارش دهید و ویژگی‌های تازه پیشنهاد کنید.",
  "sp_contact_h": "تماس",
  "sp_contact": "ایمیل: [" + EMAIL + "](mailto:" + EMAIL + "). برای پاسخ سریع‌تر، نسخه‌ی برنامه (تنظیمات ← درباره)، پلتفرم، نسخه‌ی سیستم‌عامل، مدل دستگاه و مراحل دقیق بروز مشکل را بنویسید. تصویر صفحه هم کمک می‌کند.",
  "sp_issues_h": "گزارش در گیت‌هاب",
  "sp_issues": "گزارش مشکلات، پیشنهادها و پرسش‌ها به‌صورت عمومی در گیت‌هاب پیگیری می‌شوند. لطفاً پیش از ثبت، موارد موجود را جست‌وجو کنید و هرگز اطلاعات شخصی را در گزارش عمومی ننویسید.",
  "btn_bug": "گزارش مشکل", "btn_feature": "پیشنهاد ویژگی", "btn_question": "طرح پرسش",
  "sp_before_h": "پیش از گزارش مشکل",
  "sp_before": ["یادآور را به آخرین نسخه به‌روز کنید.", "برنامه را دوباره باز کنید و دوباره امتحان کنید.", "گزارش‌های موجود در گیت‌هاب را جست‌وجو کنید.", "برای مشکلات پشتیبان‌گیری، بنویسید از فایل محلی استفاده کرده‌اید یا گوگل‌درایو."],
  "sp_faq_h": "پرسش‌های متداول",
  "faq": [
   ("آیا یادآور رایگان است؟", "بله. یادآور در گوگل‌پلی، اپ‌استور و نسخه‌های مستقیم مک، ویندوز و لینوکس رایگان است و تبلیغ ندارد."),
   ("داده‌های من کجا ذخیره می‌شود؟", "رویدادها و تنظیمات شما به‌صورت محلی روی دستگاه خودتان ذخیره می‌شود و یادآور سروری ندارد. پشتیبان فقط وقتی ساخته می‌شود که خودتان بخواهید."),
   ("آیا به حساب کاربری نیاز دارم؟", "خیر. یادآور بدون هیچ حساب کاربری کار می‌کند. اتصال گوگل‌درایو اختیاری و فقط برای پشتیبان‌گیری است."),
   ("آیا بدون گوگل‌درایو می‌توانم از یادآور استفاده کنم؟", "بله. همه‌ی امکانات تقویم و یادآوری بدون حساب گوگل کار می‌کنند و می‌توانید در فایل محلی هم پشتیبان بگیرید."),
   ("یادآور چه دسترسی‌ای از گوگل می‌خواهد؟", "فقط دسترسی محدود `drive.appdata` و ایمیل حساب، برای نمایش اینکه کدام حساب متصل است. `drive.appdata` فقط به پوشه‌ی پنهان مخصوص یادآور دسترسی دارد، نه به فایل‌های معمولی درایو شما."),
   ("چگونه رویدادهایم را به گوشی یا رایانه‌ی جدید منتقل کنم؟", "در دستگاه قبلی از بخش تنظیمات پشتیبان بگیرید (فایل یا گوگل‌درایو) و در دستگاه جدید بازیابی کنید. پیش‌نمایش را می‌بینید و می‌توانید جایگزین یا اضافه کنید."),
   ("اگر گذرواژه‌ی پشتیبان رمزنگاری‌شده را فراموش کنم چه می‌شود؟", "پشتیبان رمزنگاری‌شده بدون گذرواژه قابل بازیابی نیست. گذرواژه هرگز برای توسعه‌دهنده فرستاده نمی‌شود و بازیابی آن ممکن نیست."),
   ("چرا یادآوری‌ها با ساعت تهران تنظیم می‌شوند؟", "به‌طور پیش‌فرض یادآوری‌ها با ساعت تهران هماهنگ‌اند تا با تاریخ‌های ایران جور باشند. اگر خارج از ایران هستید، گزینه‌ی «اعلان بر اساس ساعت دستگاه» را در تنظیمات اعلان روشن کنید. از نسخه‌ی ۳.۴.۰ انتخابگر ساعت، ساعت تهران را هم کنار ساعت شما نشان می‌دهد."),
   ("ساعت یادآوری پیش‌فرض را عوض کردم؛ کدام رویدادها تغییر می‌کنند؟", "از نسخه‌ی ۳.۴.۰ یادآور می‌پرسد: فقط رویدادهایی که ساعت پیش‌فرض دارند، همه‌ی رویدادها یا فقط رویدادهای جدید. یادآورهای روزانه ساعت خودشان را نگه می‌دارند و مناسبت‌ها می‌توانند از ساعت پیش‌فرض پیروی کنند یا ساعت جداگانه داشته باشند."),
   ("یادآوری‌ها در اندروید نمی‌رسند؛ چه چیزی را بررسی کنم؟", "اجازه‌ی اعلان و هشدار دقیق را برای یادآور فعال کنید، بهینه‌سازی باتری را برای برنامه خاموش کنید و از اعلان آزمایشی در تنظیمات استفاده کنید. یادآوری‌ها روی دستگاه زمان‌بندی می‌شوند و پس از راه‌اندازی مجدد هم باقی می‌مانند."),
   ("یادآور روی چه پلتفرم‌هایی کار می‌کند؟", "گوشی و تبلت اندروید، آیفون و آیپد (iOS 15 به بالا)، macOS (یونیورسال)، ویندوز ۱۰ و ۱۱ و لینوکس (AppImage، ‎.deb و ‎.rpm برای x64 و arm64)."),
   ("چگونه داده‌هایم را حذف کنم؟", "رویدادها را در برنامه حذف کنید، فایل‌های پشتیبان را پاک کنید، داده‌های برنامه را پاک کنید یا برنامه را حذف کنید. پشتیبان‌های درایو را هم می‌توانید در برنامه حذف و دسترسی گوگل را از حساب گوگل لغو کنید."),
  ],
  "e404_title": "صفحه پیدا نشد | یادآور", "e404_h1": "صفحه پیدا نشد",
  "e404_p": "صفحه‌ای که دنبالش هستید وجود ندارد یا جابه‌جا شده است.", "e404_home": "رفتن به صفحه‌ی اصلی یادآور",
 },
}
