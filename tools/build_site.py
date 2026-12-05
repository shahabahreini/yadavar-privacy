#!/usr/bin/env python3
"""Generate the static Yadavar public site into ./site from tools/content.py.

Usage:  python3 tools/build_site.py
Outputs HTML (en + fa), markdown twins, sitemap.xml, robots.txt, llms.txt,
llms-full.txt, site.webmanifest, 404.html and .well-known/security.txt.
Assets in site/assets are not touched.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import *  # noqa: E402,F401,F403

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
esc = html.escape


# ---------------------------------------------------------------- helpers
def inline(s: str) -> str:
    """Tiny markdown subset -> HTML (escaped)."""
    s = esc(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)

    def link(m):
        text, url = m.group(1), m.group(2)
        ext = url.startswith("http")
        attrs = ' rel="noopener"' if ext else ""
        return f'<a href="{esc(url)}"{attrs}>{text}</a>'

    s = re.sub(r"\[(.+?)\]\((.+?)\)", link, s)
    return s


def strip_md(s: str) -> str:
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"\[(.+?)\]\((.+?)\)", r"\1 (\2)", s)
    return s


def url(lang: str, page: str) -> str:
    """Absolute canonical URL. page in {'', 'privacy', 'support'}."""
    base = SITE + ("/fa/" if lang == "fa" else "/")
    return base + (f"{page}.html" if page else "")


def write(rel: str, text: str):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", rel, len(text.encode()), "bytes")


ICONS = {
    "calendar": '<rect x="3" y="4.5" width="18" height="16" rx="3"/><path d="M8 2.5v4M16 2.5v4M3 10h18"/><circle cx="12" cy="15" r="1.4" fill="currentColor" stroke="none"/>',
    "cake": '<path d="M4 21h16M5 21v-7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v7"/><path d="M5 16c1.5 0 1.5 1 3.5 1s2-1 3.5-1 1.5 1 3.5 1 2-1 3.5-1"/><path d="M12 12V8M12 5.5c-.8 0-1.2-.6-1-1.3L12 2l1 2.2c.2.7-.2 1.3-1 1.3z"/>',
    "heart": '<path d="M20.8 6.6a5 5 0 0 0-8.8-2.1 5 5 0 0 0-8.8 2.1c-.6 3.4 2.3 7 8.8 12.4 6.5-5.4 9.4-9 8.8-12.4z"/>',
    "bell": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
    "tag": '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9-9-9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    "lock": '<rect x="4" y="10" width="16" height="11" rx="2.5"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "monitor": '<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "type": '<path d="M4 7V5h16v2M9 19h6M12 5v14"/>',
}


def svg(name):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


PLAY_SVG = '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3.609 1.814L13.792 12 3.61 22.186c-.37-.367-.61-.925-.61-1.637V3.451c0-.712.24-1.27.609-1.637zm11.242 11.244l2.122-2.122-11.96-6.84 9.838 8.962zm0 1.884l-9.838 8.962 11.96-6.84-2.122-2.122zm1.414-1.414l2.766-1.582c.866-.495.866-1.305 0-1.8l-2.766-1.582-2.062 2.062 2.062 2.102z"/></svg>'
APPLE_SVG = '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.97 6.37c.61-.75 1.04-1.8.92-2.85-.9.04-2 .6-2.65 1.36-.58.67-1.09 1.74-.95 2.77 1.01.08 2.06-.52 2.68-1.28z"/></svg>'
DL_SVG = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg>'


# ---------------------------------------------------------------- JSON-LD
def ld_core():
    person = {"@type": "Person", "@id": SITE + "/#developer", "name": DEV_NAME,
              "alternateName": DEV_NAME_FA, "url": GITHUB_USER, "email": "mailto:" + EMAIL,
              "sameAs": [GITHUB_USER]}
    website = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
               "name": "Yadavar", "alternateName": ["یادآور", "Yadavar Persian Calendar"],
               "inLanguage": ["en", "fa"], "publisher": {"@id": SITE + "/#developer"}}
    return person, website


def ld_apps():
    t = T["en"]
    shots = [f"{SITE}/assets/screenshots/phone-{s}.webp" for s in SCREENSHOTS] + \
            [f"{SITE}/assets/screenshots/desktop-{s}.webp" for s in ("home", "calendar")]
    features = [f[2] + ": " + f[3] for f in t["features"]]
    common = {
        "name": "Yadavar", "alternateName": "یادآور",
        "description": t["lead"],
        "applicationCategory": "ProductivityApplication",
        "applicationSubCategory": "Calendar & Reminders",
        "inLanguage": "fa", "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD",
                   "availability": "https://schema.org/InStock"},
        "image": SITE + "/assets/icons/icon-512.png",
        "screenshot": shots, "featureList": features,
        "author": {"@id": SITE + "/#developer"}, "publisher": {"@id": SITE + "/#developer"},
        "softwareHelp": {"@type": "CreativeWork", "url": url("en", "support")},
        "privacyPolicy": url("en", "privacy"),
        "keywords": "Persian calendar, Shamsi calendar, Jalali calendar, Solar Hijri, birthday reminder, anniversary reminder, Iranian holidays, تقویم شمسی, یادآور تولد",
    }
    mobile = {"@type": "MobileApplication", "@id": SITE + "/#app-mobile", **common,
              "operatingSystem": "Android, iOS 15+, iPadOS 15+",
              "softwareVersion": VERSION, "downloadUrl": [PLAY, APPSTORE, DOWNLOADS["apk"]],
              "installUrl": PLAY, "sameAs": [PLAY, APPSTORE, WEBSITE],
              "permissions": "Notifications; exact alarms (Android); run at startup to restore reminders (Android); vibration"}
    desktop = {"@type": "SoftwareApplication", "@id": SITE + "/#app-desktop", **common,
               "operatingSystem": "macOS, Windows 10, Windows 11, Linux",
               "processorRequirements": "x64 or arm64",
               "downloadUrl": REL, "installUrl": REL, "releaseNotes": REL,
               "sameAs": [WEBSITE]}
    return mobile, desktop


def ld_graph(lang, page, title, desc):
    person, website = ld_core()
    u = url(lang, page)
    webpage = {"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": title,
               "description": desc, "inLanguage": lang, "isPartOf": {"@id": SITE + "/#website"},
               "about": {"@id": SITE + "/#app-mobile"}, "dateModified": UPDATED,
               "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/assets/og/og-{lang}.jpg",
                                      "width": 1200, "height": 630}}
    graph = [person, website]
    if page == "":
        mobile, desktop = ld_apps()
        graph += [mobile, desktop]
        faq_items = T[lang]["answers"]
        webpage["mainEntity"] = {"@id": SITE + "/#app-mobile"}
        graph.append(webpage)
        # short "at a glance" Q&A, mirrored as FAQPage for answer engines
        graph.append({"@type": "FAQPage", "@id": u + "#glance", "inLanguage": lang,
                      "mainEntity": [{"@type": "Question", "name": q,
                                      "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]})
    else:
        t = T[lang]
        if page == "privacy":
            webpage["@type"] = ["WebPage", "AboutPage"]
            webpage["lastReviewed"] = UPDATED
        if page == "support":
            webpage["@type"] = ["WebPage", "ContactPage"]
        graph.append(webpage)
        graph.append({"@type": "BreadcrumbList", "@id": u + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["home"], "item": url(lang, "")},
            {"@type": "ListItem", "position": 2, "name": t["pp_h1"] if page == "privacy" else t["sp_h1"], "item": u},
        ]})
        if page == "support":
            graph.append({"@type": "FAQPage", "@id": u + "#faq", "inLanguage": lang,
                          "mainEntity": [{"@type": "Question", "name": q,
                                          "acceptedAnswer": {"@type": "Answer", "text": strip_md(a).replace("`", "")}}
                                         for q, a in t["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- layout
def head(lang, page, title, desc, r):
    other = "en" if lang == "fa" else "fa"
    og_locale = "fa_IR" if lang == "fa" else "en_US"
    og_alt_locale = "en_US" if lang == "fa" else "fa_IR"
    canonical = url(lang, page)
    md = f'\n  <link rel="alternate" type="text/markdown" href="{SITE}/{page or "index"}.md" title="Markdown version" />' if lang == "en" else ""
    font_preload = (f'\n  <link rel="preload" href="{r}assets/fonts/vazirmatn-arabic-wght-normal.woff2" as="font" type="font/woff2" crossorigin />'
                    if lang == "fa" else
                    f'\n  <link rel="preload" href="{r}assets/fonts/vazirmatn-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin />')
    hero_preload = f'\n  <link rel="preload" href="{r}assets/screenshots/phone-home.webp" as="image" type="image/webp" fetchpriority="high" />' if page == "" else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang == 'fa' else 'ltr'}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <meta name="author" content="{DEV_NAME}" />
  <meta name="application-name" content="Yadavar" />
  <meta name="apple-itunes-app" content="app-id={APPSTORE_ID}" />
  <meta name="theme-color" content="#faf7f2" media="(prefers-color-scheme: light)" />
  <meta name="theme-color" content="#1c1914" media="(prefers-color-scheme: dark)" />
  <meta name="color-scheme" content="light dark" />
  <meta name="format-detection" content="telephone=no" />
  <link rel="canonical" href="{canonical}" />
  <link rel="alternate" hreflang="en" href="{url('en', page)}" />
  <link rel="alternate" hreflang="fa" href="{url('fa', page)}" />
  <link rel="alternate" hreflang="x-default" href="{url('en', page)}" />{md}
  <link rel="icon" href="{r}favicon.ico" sizes="48x48" />
  <link rel="icon" href="{r}assets/icons/favicon-32.png" type="image/png" sizes="32x32" />
  <link rel="apple-touch-icon" href="{r}assets/icons/apple-touch-icon.png" />
  <link rel="manifest" href="{r}site.webmanifest" />{font_preload}{hero_preload}
  <link rel="stylesheet" href="{r}styles.css" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Yadavar · یادآور" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(desc)}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:locale" content="{og_locale}" />
  <meta property="og:locale:alternate" content="{og_alt_locale}" />
  <meta property="og:image" content="{SITE}/assets/og/og-{lang}.jpg" />
  <meta property="og:image:type" content="image/jpeg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{esc(T[lang]['og_alt'])}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(title)}" />
  <meta name="twitter:description" content="{esc(desc)}" />
  <meta name="twitter:image" content="{SITE}/assets/og/og-{lang}.jpg" />
  <meta name="twitter:image:alt" content="{esc(T[lang]['og_alt'])}" />

  <script type="application/ld+json">
{ld_graph(lang, page, title, desc)}
  </script>
</head>
"""


def nav(lang, page, r):
    t = T[lang]
    home_href = "./"
    feat = "#features" if page == "" else "./#features"
    dl = "#download" if page == "" else "./#download"
    other = "../" if lang == "fa" else "./fa/"
    other_href = other + (f"{page}.html" if page else "")
    cur_p = ' aria-current="page"' if page == "privacy" else ""
    cur_s = ' aria-current="page"' if page == "support" else ""
    other_lang = "en" if lang == "fa" else "fa"
    return f"""<body>
  <a class="skip-link" href="#main">{t['skip']}</a>
  <header class="nav">
    <div class="wrap nav-inner">
      <a class="brand" href="{home_href}" aria-label="Yadavar home">
        <img src="{r}assets/img/logo-128.webp" width="36" height="36" alt="" />
        <span>{'یادآور' if lang == 'fa' else 'Yadavar'} <small>{t['brand_sub']}</small></span>
      </a>
      <nav class="links" aria-label="{t['nav_label']}">
        <a href="{feat}">{t['nav_features']}</a>
        <a href="{dl}">{t['nav_download']}</a>
        <a href="./privacy.html"{cur_p}>{t['nav_privacy']}</a>
        <a href="./support.html"{cur_s}>{t['nav_support']}</a>
        <a class="lang" href="{other_href}" hreflang="{other_lang}" lang="{other_lang}" aria-label="{t['lang_switch_label']}">{t['lang_switch']}</a>
      </nav>
    </div>
  </header>
"""


def footer(lang, page, r):
    t = T[lang]
    hrefs = {"features": "#features" if page == "" else "./#features",
             "download": "#download" if page == "" else "./#download",
             "website": WEBSITE, "release": REL, "support": "./support.html",
             "privacy": "./privacy.html", "bug": REPO + "/issues/new?template=bug_report.md",
             "email": "mailto:" + EMAIL}
    li = lambda items: "\n".join(f'          <li><a href="{hrefs[k]}">{esc(n)}</a></li>' for n, k in items)
    ai = f'<a href="{r}llms.txt">{t["for_ai"]}</a>'
    return f"""  <footer class="footer">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <a class="brand" href="./"><img src="{r}assets/img/logo-128.webp" width="36" height="36" alt="" loading="lazy" /> <span>{'یادآور' if lang == 'fa' else 'Yadavar'}</span></a>
          <p>{esc(t['foot_blurb'])}</p>
          <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <nav aria-label="{t['foot_product']}">
          <h2>{t['foot_product']}</h2>
          <ul>
{li(t['foot_links_product'])}
          </ul>
        </nav>
        <nav aria-label="{t['foot_help']}">
          <h2>{t['foot_help']}</h2>
          <ul>
{li(t['foot_links_help'])}
          </ul>
        </nav>
      </div>
      <div class="copyright">{esc(t['copyright'])} · {ai}</div>
    </div>
  </footer>
</body>
</html>
"""


# ---------------------------------------------------------------- pages
def page_home(lang):
    t = T[lang]
    r = "../" if lang == "fa" else "./"
    out = head(lang, "", t["home_title"], t["home_desc"], r) + nav(lang, "", r)
    pills = "\n".join(f'          <span class="pill"><span class="dot" aria-hidden="true"></span>{esc(p)}</span>' for p in t["pills"])
    answers = "\n".join(f"""        <article class="answer">
          <h3>{esc(q)}</h3>
          <p>{esc(a)}</p>
        </article>""" for q, a in t["answers"])
    feats = "\n".join(f"""        <article class="feature">
          <div class="ficon" style="--c:{c}">{svg(ic)}</div>
          <h3>{esc(h)}</h3>
          <p>{esc(p)}</p>
        </article>""" for ic, c, h, p in t["features"])
    shots = "\n".join(f"""        <figure>
          <img src="{r}assets/screenshots/phone-{s}.webp" width="600" height="1300" loading="lazy" alt="{esc(t['shot_alts'][s])}" />
          <figcaption>{esc(t['shot_captions'][s])}</figcaption>
        </figure>""" for s in SCREENSHOTS)
    linux = "\n".join(f"""              <li class="asset-row"><span>{esc(n)}</span><span class="arch"><a href="{DOWNLOADS[k + '_x64']}">x64</a><a href="{DOWNLOADS[k + '_arm64']}">arm64</a></span></li>""" for n, k in t["linux_rows"])
    new = "\n".join(f"          <li>{esc(x)}</li>" for x in t["new"])
    cards_href = {"privacy": "./privacy.html", "support": "./support.html", "issues": ISSUES}
    cards = "\n".join(f"""        <article class="card">
          <h3>{esc(h)}</h3>
          <p>{esc(p)}</p>
          <a href="{cards_href[k]}">{esc(cta)} <span aria-hidden="true">{'←' if lang == 'fa' else '→'}</span></a>
        </article>""" for h, p, k, cta in t["cards"])
    sp, sa, sk = t["store_play"], t["store_apple"], t["store_apk"]
    out += f"""
  <main id="main">
    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <img class="hero-logo" src="{r}assets/img/logo-256.webp" width="72" height="72" alt="{'لوگوی یادآور' if lang == 'fa' else 'Yadavar logo'}" />
          <p class="eyebrow" style="margin-top:22px">{esc(t['eyebrow'])}</p>
          <h1>{esc(t['h1'])}</h1>
          <p class="lead">{esc(t['lead'])}</p>
          <div class="actions">
            <a class="button accent" href="#download">{esc(t['cta_download'])}</a>
            <a class="button secondary" href="#features">{esc(t['cta_features'])}</a>
          </div>
          <div class="hero-badges">
{pills}
          </div>
        </div>
        <div class="hero-visual">
          <img class="phone" src="{r}assets/screenshots/phone-home.webp" width="600" height="1300" fetchpriority="high" alt="{esc(t['hero_alt'])}" />
        </div>
      </div>
    </section>

    <section class="section" id="about" aria-labelledby="glance-h">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{esc(t['glance_eyebrow'])}</p>
          <h2 id="glance-h">{esc(t['glance_h2'])}</h2>
        </div>
        <div class="answers">
{answers}
        </div>
      </div>
    </section>

    <section class="section section-alt" id="features" aria-labelledby="features-h">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{esc(t['features_eyebrow'])}</p>
          <h2 id="features-h">{esc(t['features_h2'])}</h2>
          <p>{esc(t['features_lead'])}</p>
        </div>
        <div class="features">
{feats}
        </div>
      </div>
    </section>

    <section class="section" id="screenshots" aria-labelledby="shots-h">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{esc(t['shots_eyebrow'])}</p>
          <h2 id="shots-h">{esc(t['shots_h2'])}</h2>
          <p>{esc(t['shots_lead'])}</p>
        </div>
        <figure class="desktop-shot" style="margin:0">
          <div class="bar" aria-hidden="true"><i></i><i></i><i></i></div>
          <img src="{r}assets/screenshots/desktop-home.webp" width="1600" height="1000" loading="lazy" alt="{esc(t['desktop_alt'])}" />
        </figure>
        <div class="shots">
{shots}
        </div>
      </div>
    </section>

    <section class="section section-alt" id="download" aria-labelledby="download-h">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{esc(t['dl_eyebrow'])}</p>
          <h2 id="download-h">{esc(t['dl_h2'])}</h2>
          <p>{esc(t['dl_lead'])}</p>
        </div>
        <div class="download-grid">
          <article class="download-card">
            <div class="download-card-header">
              <h3>{esc(t['mobile'])}</h3>
              <span class="badge badge-accent">{esc(t['mobile_badge'])}</span>
            </div>
            <p>{esc(t['mobile_p'])}</p>
            <div class="store-buttons">
              <a class="store-button" href="{PLAY}" rel="noopener">{PLAY_SVG}<span class="store-text"><span class="store-label">{sp[0]}</span><span class="store-name">{sp[1]}</span></span></a>
              <a class="store-button" href="{APPSTORE}" rel="noopener">{APPLE_SVG}<span class="store-text"><span class="store-label">{sa[0]}</span><span class="store-name">{sa[1]}</span></span></a>
              <a class="store-button" href="{DOWNLOADS['apk']}">{DL_SVG}<span class="store-text"><span class="store-label">{esc(sk[0])}</span><span class="store-name">{sk[1]}</span></span></a>
            </div>
          </article>
          <article class="download-card">
            <div class="download-card-header">
              <h3>{esc(t['desktop'])}</h3>
              <span class="badge">{esc(t['desktop_badge'])}</span>
            </div>
            <p>{esc(t['desktop_p'])}</p>
            <div class="asset-group">
              <h4>{esc(t['g_mac'])} &amp; {esc(t['g_win'])}</h4>
              <ul class="asset-list">
                <li><a class="asset-link" href="{DOWNLOADS['mac']}"><span>{esc(t['mac_label'])}</span><span class="download-action">{esc(t['download'])}</span></a></li>
                <li><a class="asset-link" href="{DOWNLOADS['win']}"><span>{esc(t['win_label'])}</span><span class="download-action">{esc(t['download'])}</span></a></li>
              </ul>
            </div>
            <div class="asset-group">
              <h4>{esc(t['g_linux'])}</h4>
              <ul class="asset-list">
{linux}
              </ul>
            </div>
            <div class="release-footer">
              <a href="{REL}" rel="noopener">{esc(t['all_assets'])}</a> · <a href="{DOWNLOADS['sums']}">{esc(t['checksums'])}</a>
            </div>
          </article>
        </div>
        <div class="notes">
          <h3>{esc(t['new_h3'])}</h3>
          <ul>
{new}
          </ul>
          <p style="margin:12px 0 0;font-size:.92rem">{esc(t['new_prev'])}</p>
        </div>
      </div>
    </section>

    <section class="section" id="help" aria-labelledby="help-h">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{esc(t['help_eyebrow'])}</p>
          <h2 id="help-h">{esc(t['help_h2'])}</h2>
        </div>
        <div class="grid3">
{cards}
        </div>
      </div>
    </section>
  </main>

"""
    return out + footer(lang, "", r)


def blocks_html(blocks, indent="      "):
    parts = []
    for b in blocks:
        if isinstance(b, list):
            items = "\n".join(f"{indent}  <li>{inline(x)}</li>" for x in b)
            parts.append(f"{indent}<ul>\n{items}\n{indent}</ul>")
        else:
            parts.append(f"{indent}<p>{inline(b)}</p>")
    return "\n".join(parts)


def breadcrumb(lang, label):
    t = T[lang]
    return f"""      <nav class="breadcrumb" aria-label="Breadcrumb">
        <ol>
          <li><a href="./">{esc(t['home'])}</a></li>
          <li aria-current="page">{esc(label)}</li>
        </ol>
      </nav>"""


def slug(i):
    return f"s{i + 1}"


def page_privacy(lang):
    t = T[lang]
    r = "../" if lang == "fa" else "./"
    out = head(lang, "privacy", t["privacy_title"], t["privacy_desc"], r) + nav(lang, "privacy", r)
    toc = "\n".join(f'          <li><a href="#{slug(i)}">{esc(h)}</a></li>' for i, (h, _) in enumerate(t["pp"]))
    secs = "\n\n".join(f'      <h2 id="{slug(i)}">{esc(h)}</h2>\n{blocks_html(b)}' for i, (h, b) in enumerate(t["pp"]))
    summary = "\n".join(f"          <li>{esc(x)}</li>" for x in t["pp_summary"])
    out += f"""
  <main id="main">
    <div class="narrow page-hero">
{breadcrumb(lang, t['pp_h1'])}
      <p class="eyebrow" style="margin-top:18px">{esc(t['pp_eyebrow'])}</p>
      <h1>{esc(t['pp_h1'])}</h1>
      <p>{esc(t['pp_updated'])}: <time datetime="{PRIVACY_DATE}">{esc(PRIVACY_UPDATED[lang])}</time></p>
      <ul class="toc">
{toc}
      </ul>
    </div>
    <article class="narrow doc">
      <div class="summary">
        <strong>{esc(t['pp_summary_h'])}</strong>
        <ul>
{summary}
        </ul>
      </div>
      <p>{inline(t['pp_intro'])}</p>

{secs}
    </article>
  </main>

"""
    return out + footer(lang, "privacy", r)


def page_support(lang):
    t = T[lang]
    r = "../" if lang == "fa" else "./"
    out = head(lang, "support", t["support_title"], t["support_desc"], r) + nav(lang, "support", r)
    before = "\n".join(f"        <li>{esc(x)}</li>" for x in t["sp_before"])
    faq = "\n".join(f"""      <details class="faq"{' open' if i < 3 else ''}>
        <summary>{esc(q)}</summary>
        <p>{inline(a)}</p>
      </details>""" for i, (q, a) in enumerate(t["faq"]))
    out += f"""
  <main id="main">
    <div class="narrow page-hero">
{breadcrumb(lang, t['sp_h1'])}
      <p class="eyebrow" style="margin-top:18px">{esc(t['sp_eyebrow'])}</p>
      <h1>{esc(t['sp_h1'])}</h1>
      <p class="lead">{esc(t['sp_lead'])}</p>
    </div>
    <article class="narrow doc">
      <h2 id="faq">{esc(t['sp_faq_h'])}</h2>
{faq}

      <h2 id="contact">{esc(t['sp_contact_h'])}</h2>
      <p>{inline(t['sp_contact'])}</p>

      <h2 id="issues">{esc(t['sp_issues_h'])}</h2>
      <p>{esc(t['sp_issues'])}</p>
      <div class="actions">
        <a class="button accent" href="{REPO}/issues/new?template=bug_report.md">{esc(t['btn_bug'])}</a>
        <a class="button secondary" href="{REPO}/issues/new?template=feature_request.md">{esc(t['btn_feature'])}</a>
        <a class="button secondary" href="{REPO}/issues/new?template=support_question.md">{esc(t['btn_question'])}</a>
      </div>

      <h2 id="before">{esc(t['sp_before_h'])}</h2>
      <ul>
{before}
      </ul>
    </article>
  </main>

"""
    return out + footer(lang, "support", r)


def page_404():
    t = T["en"]
    tf = T["fa"]
    base = "/yadavar-privacy/"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{t['e404_title']}</title>
  <meta name="robots" content="noindex, follow" />
  <link rel="icon" href="{base}favicon.ico" sizes="48x48" />
  <link rel="stylesheet" href="{base}styles.css" />
</head>
<body>
  <main id="main" class="narrow page-hero" style="text-align:center;padding:96px 0">
    <img src="{base}assets/img/logo-256.webp" width="96" height="96" alt="Yadavar logo" style="margin:0 auto 24px;border-radius:24px" />
    <h1>{t['e404_h1']}</h1>
    <p>{t['e404_p']}</p>
    <p lang="fa" dir="rtl">{tf['e404_p']}</p>
    <div class="actions" style="justify-content:center">
      <a class="button accent" href="{base}">{t['e404_home']}</a>
      <a class="button secondary" href="{base}fa/" lang="fa">{tf['e404_home']}</a>
    </div>
  </main>
</body>
</html>
"""


# ---------------------------------------------------------------- text twins
def md_home():
    t = T["en"]
    tf = T["fa"]
    feats = "\n".join(f"- **{h}**: {p}" for _, _, h, p in t["features"])
    ans = "\n\n".join(f"### {q}\n\n{a}" for q, a in t["answers"])
    new = "\n".join(f"- {x}" for x in t["new"])
    return f"""# Yadavar (یادآور): Persian (Shamsi) calendar & reminder app

> {t['lead']}

- Canonical page: {url('en', '')}
- Persian page: {url('fa', '')}
- Current version: {VERSION} ({VERSION_DATE})
- Developer: {DEV_NAME} ({EMAIL})
- Price: Free, no ads
- Platforms: Android, iOS 15+ / iPadOS, macOS (universal), Windows 10/11, Linux (x64 & arm64)
- App language: Persian (Farsi), right-to-left
- Category: Productivity / Calendar & Reminders

## At a glance

{ans}

## Features

{feats}

## Download

- Google Play: {PLAY}
- App Store (iPhone, iPad, Apple silicon Mac): {APPSTORE}
- Android APK: {DOWNLOADS['apk']}
- macOS (.dmg, universal, notarized): {DOWNLOADS['mac']}
- Windows installer (.exe): {DOWNLOADS['win']}
- Linux AppImage: x64 {DOWNLOADS['appimage_x64']} · arm64 {DOWNLOADS['appimage_arm64']}
- Debian/Ubuntu (.deb): x64 {DOWNLOADS['deb_x64']} · arm64 {DOWNLOADS['deb_arm64']}
- Fedora/RHEL (.rpm): x64 {DOWNLOADS['rpm_x64']} · arm64 {DOWNLOADS['rpm_arm64']}
- All files and release notes: {REL}

## What's new in {VERSION}

{new}

{t['new_prev']}

## More

- Privacy policy: {url('en', 'privacy')} (markdown: {SITE}/privacy.md)
- Support & FAQ: {url('en', 'support')} (markdown: {SITE}/support.md)
- Product website (Persian): {WEBSITE}
- Issues: {ISSUES}

## به فارسی

{tf['lead']}
"""


def md_blocks(blocks):
    out = []
    for b in blocks:
        if isinstance(b, list):
            out.append("\n".join(f"- {x}" for x in b))
        else:
            out.append(b)
    return "\n\n".join(out)


def md_privacy(lang="en"):
    t = T[lang]
    secs = "\n\n".join(f"## {h}\n\n{md_blocks(b)}" for h, b in t["pp"])
    summ = "\n".join(f"- {x}" for x in t["pp_summary"])
    return f"""# {t['pp_h1']}: Yadavar

{t['pp_updated']}: {PRIVACY_UPDATED[lang]}

Canonical: {url(lang, 'privacy')}

**{t['pp_summary_h']}**

{summ}

{t['pp_intro']}

{secs}
"""


def md_support(lang="en"):
    t = T[lang]
    faq = "\n\n".join(f"### {q}\n\n{a}" for q, a in t["faq"])
    before = "\n".join(f"- {x}" for x in t["sp_before"])
    return f"""# {t['sp_h1']}: Yadavar

Canonical: {url(lang, 'support')}

## {t['sp_faq_h']}

{faq}

## {t['sp_contact_h']}

{t['sp_contact']}

## {t['sp_issues_h']}

{t['sp_issues']}

- Report a bug: {REPO}/issues/new?template=bug_report.md
- Request a feature: {REPO}/issues/new?template=feature_request.md
- Ask a question: {REPO}/issues/new?template=support_question.md

## {t['sp_before_h']}

{before}
"""


def llms_txt():
    t = T["en"]
    return f"""# Yadavar (یادآور)

> Yadavar is a free, privacy-first Persian (Shamsi / Jalali / Solar Hijri) calendar and event reminder app for Android, iPhone & iPad, macOS, Windows and Linux. It reminds users of birthdays, anniversaries, memorials, Iranian holidays, appointments, payments and daily routines. Data stays on the device: no account, no ads, no tracking. Made by {DEV_NAME}.

Key facts:
- Current version: {VERSION} (released {VERSION_DATE})
- Price: free, no ads
- App UI language: Persian (Farsi), right-to-left; this site is in English and Persian
- Privacy: events are stored locally; optional encrypted (AES-256-GCM) backups to a file or the user's own Google Drive app folder (`drive.appdata` scope only)
- Reminders follow Tehran time by default, or the device clock (for users outside Iran)
- Official stores: Google Play (com.yadavar.app) and Apple App Store (id{APPSTORE_ID})

## Docs

- [Overview & features]({SITE}/index.md): what Yadavar does, features, platforms and download links
- [Privacy policy]({SITE}/privacy.md): what data is handled and how; no servers, no tracking
- [Support & FAQ]({SITE}/support.md): reminders, Tehran time, backups, Google Drive, deleting data
- [Full context]({SITE}/llms-full.txt): everything above in one file, in English and Persian

## Download

- [Google Play]({PLAY})
- [App Store]({APPSTORE})
- [Desktop & APK downloads (latest GitHub release)]({REL})

## Optional

- [Persian home page]({url('fa', '')})
- [Product website (Persian)]({WEBSITE})
- [GitHub issues]({ISSUES})
"""


def llms_full():
    return "\n\n---\n\n".join([
        md_home(), md_privacy("en"), md_support("en"),
        md_privacy("fa"), md_support("fa"),
    ])


def sitemap():
    entries = []
    for page in ("", "privacy", "support"):
        for lang in ("en", "fa"):
            alts = "\n".join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l, page)}" />' for l in ("en", "fa"))
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en", page)}" />'
            imgs = ""
            if page == "":
                imgs = "\n" + "\n".join(
                    f"    <image:image><image:loc>{SITE}/assets/screenshots/{k}-{s}.webp</image:loc></image:image>"
                    for k, s in [("phone", x) for x in SCREENSHOTS] + [("desktop", "home")])
            entries.append(f"""  <url>
    <loc>{url(lang, page)}</loc>
    <lastmod>{UPDATED}</lastmod>
{alts}{imgs}
  </url>""")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
            + "\n".join(entries) + "\n</urlset>\n")


AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot",
           "anthropic-ai", "PerplexityBot", "Perplexity-User", "Google-Extended", "Googlebot",
           "Bingbot", "Applebot", "Applebot-Extended", "DuckDuckBot", "DuckAssistBot", "CCBot",
           "Meta-ExternalAgent", "Amazonbot", "MistralAI-User", "cohere-ai", "YouBot", "Bytespider"]


def robots():
    groups = "\n".join(f"User-agent: {b}" for b in AI_BOTS)
    return f"""# Yadavar public site: search engines and AI assistants are welcome.
# Plain-text summaries for LLMs: {SITE}/llms.txt and {SITE}/llms-full.txt

User-agent: *
Allow: /

{groups}
Allow: /

Sitemap: {SITE}/sitemap.xml
"""


def manifest():
    return json.dumps({
        "name": "Yadavar: Persian Calendar & Reminders",
        "short_name": "Yadavar",
        "description": T["en"]["home_desc"],
        "lang": "en", "dir": "auto",
        "start_url": "./", "scope": "./", "display": "browser",
        "background_color": "#faf7f2", "theme_color": "#faf7f2",
        "icons": [
            {"src": "assets/icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "assets/icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "assets/icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
        "related_applications": [
            {"platform": "play", "url": PLAY, "id": "com.yadavar.app"},
            {"platform": "itunes", "url": APPSTORE},
        ],
        "prefer_related_applications": False,
    }, ensure_ascii=False, indent=2) + "\n"


def security_txt():
    return f"""Contact: mailto:{EMAIL}
Expires: 2027-12-03T00:00:00.000Z
Preferred-Languages: en, fa
Canonical: {SITE}/.well-known/security.txt
Policy: {REPO}/blob/main/SECURITY.md
"""


LTR_TOKENS = ["AES-256-GCM", "iOS 15", "x64", "arm64", "Google OAuth 2.0", "Secret Service/KWallet",
              "Android Keystore", "persian-holidays-api", "Android APK", "(.dmg)", "(.exe)", "(.deb)", "(.rpm)", "SHA-256"]


def bidi_fix(doc: str) -> str:
    """Isolate Latin tokens inside Persian body text so they render in order."""
    head_part, body = doc.split("<body>", 1)
    for tok in LTR_TOKENS:
        pat = re.compile(r"(>[^<]*?)(?<!ltr\">)" + re.escape(tok))
        while True:
            new = pat.sub(lambda m: m.group(1) + '<bdi dir="ltr">' + tok + "</bdi>", body)
            if new == body:
                break
            body = new
    return head_part + "<body>" + body


def main():
    for lang in ("en", "fa"):
        d = "fa/" if lang == "fa" else ""
        for name, fn in (("index", page_home), ("privacy", page_privacy), ("support", page_support)):
            out = fn(lang)
            if lang == "fa":
                out = bidi_fix(out)
            write(d + name + ".html", out)
    write("404.html", page_404())
    write("index.md", md_home())
    write("privacy.md", md_privacy("en"))
    write("support.md", md_support("en"))
    write("llms.txt", llms_txt())
    write("llms-full.txt", llms_full())
    write("sitemap.xml", sitemap())
    write("robots.txt", robots())
    write("site.webmanifest", manifest())
    write(".well-known/security.txt", security_txt())
    # repo-root copies so GitHub readers see the same text as the site
    for name, text in (("PRIVACY_POLICY.md", md_privacy("en")), ("SUPPORT.md", md_support("en"))):
        with open(os.path.join(os.path.dirname(ROOT), name), "w", encoding="utf-8") as f:
            f.write("<!-- Generated by tools/build_site.py from tools/content.py; edit there. -->\n" + text)
        print("wrote", name)


if __name__ == "__main__":
    main()
