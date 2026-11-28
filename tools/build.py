#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generates the static pages. Edit the text here, then run: python3 tools/build.py"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_URL = "https://apps.apple.com/app/id6818980274"
YEAR = "2026"

def L(en, th):
    return f'<span class="en">{en}</span><span class="th">{th}</span>'

def page(name, title_en, title_th, body, extra_js="", desc_en=""):
    nav = [("index.html", "Home", "หน้าแรก"), ("dashboard.html", "Dashboard", "แดชบอร์ด"),
           ("support.html", "Support", "ช่วยเหลือ"), ("privacy.html", "Privacy", "ความเป็นส่วนตัว")]
    cur = ' aria-current="page"'
    links = "".join(
        '<a href="%s"%s>%s</a>' % (h, cur if h == name else "", L(e, t)) for h, e, t in nav)
    return f"""<!doctype html>
<html lang="en" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title_en)} · JN-PLAY M3U</title>
<meta name="description" content="{html.escape(desc_en or 'JN-PLAY M3U: your videos and playlists on iPhone and in the car.')}">
<meta name="color-scheme" content="dark">
<link rel="icon" href="assets/icon.png">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="top">
  <a class="brand" href="index.html"><img src="assets/icon.png" alt="" width="34" height="34"><span>JN-PLAY M3U</span></a>
  <nav aria-label="Main">{links}</nav>
  <button class="lang" id="lang" type="button" aria-label="Language / ภาษา">EN · ไทย</button>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div>{L('JN-PLAY M3U is an independent app. YouTube, Netflix, Spotify, Disney+ and other service names belong to their owners and are not affiliated with this app. CarPlay and App Store are trademarks of Apple Inc.',
          'JN-PLAY M3U เป็นแอปอิสระ ชื่อบริการ เช่น YouTube, Netflix, Spotify, Disney+ เป็นของเจ้าของ และไม่มีส่วนเกี่ยวข้องกับแอปนี้ CarPlay และ App Store เป็นเครื่องหมายการค้าของ Apple Inc.')}</div>
  <div class="foot-links"><a href="privacy.html">{L('Privacy', 'ความเป็นส่วนตัว')}</a> · <a href="support.html">{L('Support', 'ช่วยเหลือ')}</a> · <span>© {YEAR} JN-PLAY</span></div>
  <div class="small">{L('This site uses no cookies and no analytics.', 'เว็บนี้ไม่ใช้คุกกี้และไม่มีระบบวิเคราะห์ผู้เข้าชม')}</div>
</footer>
<script src="assets/site.js"></script>
{extra_js}
</body>
</html>
"""

def write(name, content):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(content)

# ---------------------------------------------------------------- home
features = [
 ("🎞️", "Your library", "คลังของคุณ", "Add videos from Files or Photos and import M3U playlists. Pick up where you left off.", "เพิ่มวิดีโอจาก Files หรือ Photos และนำเข้าเพลย์ลิสต์ M3U เล่นต่อจากจุดที่ค้างไว้ได้"),
 ("🌐", "Browser", "เบราว์เซอร์", "Open the sites you use with a desktop layout and pinned favourites.", "เปิดเว็บที่คุณใช้ในมุมมองเดสก์ท็อป พร้อมปักหมุดรายการโปรด"),
 ("🚗", "Watch in Car", "ดูในรถ", "On the CarPlay screen, open your services and watch video when safely parked. A safety notice appears on every connection.", "บนจอ CarPlay เปิดบริการและดูวิดีโอเมื่อจอดรถในที่ปลอดภัย มีข้อความเตือนความปลอดภัยทุกครั้งที่เชื่อมต่อ"),
 ("🪞", "Screen mirroring", "สะท้อนหน้าจอ", "Mirror your iPhone screen to the car display on iOS 27.2 and later.", "สะท้อนหน้าจอ iPhone ไปยังจอรถบน iOS 27.2 ขึ้นไป"),
 ("🧭", "Navigation", "นำทาง", "Turn-by-turn directions on iPhone with spoken instructions.", "นำทางทีละเส้นทางบน iPhone พร้อมเสียงบอกทาง"),
 ("🌏", "Seven languages", "เจ็ดภาษา", "English, ไทย, 简体中文, 日本語, 한국어, ລາວ and မြန်မာ.", "อังกฤษ ไทย จีนตัวย่อ ญี่ปุ่น เกาหลี ลาว และพม่า"),
]
cards = "".join(f'<article class="card"><div class="ico" aria-hidden="true">{i}</div><h3>{L(e, t)}</h3><p>{L(de, dt)}</p></article>'
                for i, e, t, de, dt in features)

rows = [
 ("CarPlay web browsing", "ท่องเว็บบน CarPlay", '<span data-limit="browsing"></span>', "Unlimited", "ไม่จำกัด"),
 ("CarPlay screen mirroring", "สะท้อนหน้าจอบน CarPlay", '<span data-limit="mirroring"></span>', "Unlimited", "ไม่จำกัด"),
 ("Pinned service shortcuts", "ปักหมุดทางลัดบริการ", "5", "Unlimited", "ไม่จำกัด"),
 ("Service sets", "ชุดบริการ", "—", "✓", "✓"),
 ("Rename and organise playlists", "เปลี่ยนชื่อและจัดลำดับเพลย์ลิสต์", "—", "✓", "✓"),
 ("In-app ads", "โฆษณาในแอป", "Banner ads", "None", "ไม่มี"),
]
trs = ""
for e, t, free, pe, pt in rows:
    free_cell = free if free.startswith("<") or free in ("5", "—") else L(free, free)
    if free == "Banner ads": free_cell = L("Banner ads", "แบนเนอร์โฆษณา")
    prem = pe if pe == "✓" else L(pe, pt)
    trs += f'<tr><th scope="row">{L(e, t)}</th><td>{free_cell}</td><td class="prem">{prem}</td></tr>'

home = f"""
<section class="hero">
  <div class="hero-text">
    <p class="eyebrow">{L('For iPhone and CarPlay', 'สำหรับ iPhone และ CarPlay')}</p>
    <h1>{L('Your videos and playlists, on iPhone and in the car.', 'วิดีโอและเพลย์ลิสต์ของคุณ บน iPhone และในรถ')}</h1>
    <p class="lead">{L('Import your own videos and M3U playlists, browse the sites you like, and watch on the CarPlay screen when the vehicle is parked.',
                       'นำเข้าวิดีโอและเพลย์ลิสต์ M3U ของคุณเอง เปิดเว็บที่ชอบ และดูบนจอ CarPlay ขณะจอดรถ')}</p>
    <div class="cta">
      <a class="btn primary" href="{APP_URL}">{L('Download on the App Store', 'ดาวน์โหลดบน App Store')}</a>
      <a class="btn" href="dashboard.html">{L('See the live dashboard', 'ดูแดชบอร์ดสด')}</a>
    </div>
    <p class="rating" id="rating" hidden></p>
  </div>
  <div class="shots" aria-hidden="true">
    <img src="assets/02-library-en.jpg" alt="" width="414" height="900" loading="eager">
    <img src="assets/01-carplay-en.jpg" alt="" width="414" height="900" loading="eager">
  </div>
</section>

<section>
  <h2>{L('What it does', 'ทำอะไรได้บ้าง')}</h2>
  <div class="grid">{cards}</div>
</section>

<section>
  <h2>{L('Free and Premium', 'ฟรีและ Premium')}</h2>
  <p class="muted">{L('The free plan is fully usable. Premium removes the daily limits and ads. Limits shown here are live.',
                      'แผนฟรีใช้งานได้เต็มรูปแบบ Premium ปลดข้อจำกัดรายวันและโฆษณา ตัวเลขด้านล่างอัปเดตสด')}</p>
  <div class="table-wrap"><table>
    <thead><tr><th></th><th>{L('Free', 'ฟรี')}</th><th class="prem">Premium</th></tr></thead>
    <tbody>{trs}</tbody>
  </table></div>
  <p class="small">{L('Plans: weekly, monthly or one-time lifetime. Offer codes can be redeemed in Settings. Prices are shown in the app in your local currency.',
                      'แพ็กเกจ: รายสัปดาห์ รายเดือน หรือจ่ายครั้งเดียวตลอดชีพ แลกโค้ดได้ในหน้าตั้งค่า ราคาแสดงในแอปตามสกุลเงินของคุณ')}</p>
</section>

<section class="notice">
  <h2>{L('Drive safely', 'ขับขี่อย่างปลอดภัย')}</h2>
  <p>{L('Please watch video only when the vehicle is safely parked, or let a passenger view where local rules allow. The app shows a safety notice each time CarPlay connects.',
        'โปรดดูวิดีโอเมื่อจอดรถในที่ปลอดภัยเท่านั้น หรือให้ผู้โดยสารเป็นผู้ชมเมื่อกฎหมายท้องถิ่นอนุญาต แอปแสดงข้อความเตือนความปลอดภัยทุกครั้งที่เชื่อมต่อ CarPlay')}</p>
</section>
"""
write("index.html", page("index.html", "Your videos and playlists on iPhone and in the car", "วิดีโอและเพลย์ลิสต์ของคุณ", home,
      extra_js='<script src="assets/data.js"></script><script>JNData.home();</script>',
      desc_en="Import your own videos and M3U playlists, browse the sites you like, and watch on the CarPlay screen when parked."))

# ---------------------------------------------------------------- dashboard
dash = f"""
<section class="page-head">
  <h1>{L('Public dashboard', 'แดชบอร์ดสาธารณะ')}</h1>
  <p class="lead">{L('Live, public facts about JN-PLAY M3U. Everything here comes straight from Apple’s public App Store data and from this site’s settings file. We collect no usage data, so there are no download or user counts to show.',
                     'ข้อมูลสาธารณะแบบสดของ JN-PLAY M3U ทั้งหมดมาจากข้อมูลสาธารณะของ App Store และไฟล์ตั้งค่าของเว็บนี้โดยตรง เราไม่เก็บข้อมูลการใช้งาน จึงไม่มีตัวเลขดาวน์โหลดหรือจำนวนผู้ใช้')}</p>
  <p class="small" id="asof"></p>
</section>

<section>
  <h2>{L('App Store', 'App Store')}</h2>
  <div class="stats" id="store">
    <div class="stat"><span class="k">{L('Rating', 'คะแนน')}</span><span class="v" id="s-rating">—</span><span class="s" id="s-count"></span></div>
    <div class="stat"><span class="k">{L('Version', 'เวอร์ชัน')}</span><span class="v" id="s-version">—</span><span class="s" id="s-updated"></span></div>
    <div class="stat"><span class="k">{L('Price', 'ราคา')}</span><span class="v" id="s-price">—</span><span class="s">{L('In-app Premium optional', 'Premium ในแอปเป็นทางเลือก')}</span></div>
    <div class="stat"><span class="k">{L('Size', 'ขนาด')}</span><span class="v" id="s-size">—</span><span class="s" id="s-ios"></span></div>
  </div>
  <dl class="facts">
    <div><dt>{L('Category', 'หมวดหมู่')}</dt><dd id="f-genre">—</dd></div>
    <div><dt>{L('Age rating', 'เรตอายุ')}</dt><dd id="f-age">—</dd></div>
    <div><dt>{L('Languages on the App Store', 'ภาษาบน App Store')}</dt><dd id="f-langs">—</dd></div>
    <div><dt>{L('First released', 'ปล่อยครั้งแรก')}</dt><dd id="f-released">—</dd></div>
  </dl>
  <h3>{L('Latest release notes', 'บันทึกการอัปเดตล่าสุด')}</h3>
  <pre class="notes" id="notes">—</pre>
</section>

<section>
  <h2>{L('Free plan limits right now', 'ข้อจำกัดของแผนฟรีตอนนี้')}</h2>
  <div class="stats two">
    <div class="stat"><span class="k">{L('CarPlay web browsing', 'ท่องเว็บบน CarPlay')}</span><span class="v"><span data-limit="browsing">—</span></span><span class="s">{L('Resets at midnight, local time', 'รีเซ็ตตอนเที่ยงคืนตามเวลาท้องถิ่น')}</span></div>
    <div class="stat"><span class="k">{L('CarPlay screen mirroring', 'สะท้อนหน้าจอบน CarPlay')}</span><span class="v"><span data-limit="mirroring">—</span></span><span class="s">{L('Resets at midnight, local time', 'รีเซ็ตตอนเที่ยงคืนตามเวลาท้องถิ่น')}</span></div>
  </div>
  <p class="small">{L('These numbers come from a public file the app reads: ', 'ตัวเลขนี้มาจากไฟล์สาธารณะที่แอปอ่าน: ')}<a href="config.json">config.json</a>. {L('If the file cannot be reached, the app uses built-in values of 40 and 20 minutes.', 'ถ้าเข้าถึงไฟล์ไม่ได้ แอปใช้ค่าในตัวคือ 40 และ 20 นาที')}</p>
</section>

<section>
  <h2>{L('Where the app is available', 'ประเทศที่ดาวน์โหลดได้')}</h2>
  <p class="muted" id="avail-sum">{L('Checking App Store storefronts…', 'กำลังตรวจสอบ App Store ในแต่ละประเทศ…')}</p>
  <div class="chips" id="avail"></div>
  <p class="small">{L('A selection of major storefronts, checked live. Availability can change.', 'เลือกตรวจประเทศหลักแบบสด สถานะอาจเปลี่ยนแปลงได้')}</p>
</section>

<section>
  <h2>{L('Your data', 'ข้อมูลของคุณ')}</h2>
  <div class="grid three">
    <article class="card"><h3>{L('On your device', 'ในเครื่องของคุณ')}</h3><p>{L('Links, history, bookmarks and preferences stay on your iPhone. There is no JN-PLAY account or sync server.', 'ลิงก์ ประวัติ บุ๊กมาร์ก และการตั้งค่าอยู่ในเครื่อง ไม่มีบัญชี JN-PLAY และไม่มีเซิร์ฟเวอร์ซิงก์')}</p></article>
    <article class="card"><h3>{L('Third parties', 'บุคคลที่สาม')}</h3><p>{L('Apple and RevenueCat handle purchases. Google Mobile Ads serves banner ads to free users, with consent where required.', 'Apple และ RevenueCat จัดการการซื้อ Google Mobile Ads แสดงแบนเนอร์ให้ผู้ใช้ฟรี โดยขอความยินยอมตามที่กฎหมายกำหนด')}</p></article>
    <article class="card"><h3>{L('This site', 'เว็บไซต์นี้')}</h3><p>{L('No cookies, no analytics, no trackers. The dashboard reads public data in your browser.', 'ไม่มีคุกกี้ ไม่มีระบบวิเคราะห์ ไม่มีตัวติดตาม แดชบอร์ดอ่านข้อมูลสาธารณะในเบราว์เซอร์ของคุณ')}</p></article>
  </div>
  <p><a class="btn" href="privacy.html">{L('Read the privacy policy', 'อ่านนโยบายความเป็นส่วนตัว')}</a></p>
</section>
"""
write("dashboard.html", page("dashboard.html", "Public dashboard", "แดชบอร์ดสาธารณะ", dash,
      extra_js='<script src="assets/data.js"></script><script>JNData.dashboard();</script>',
      desc_en="Live public facts about JN-PLAY M3U: App Store rating, version, availability and the free plan limits."))

# ---------------------------------------------------------------- privacy
def sec(en_h, th_h, en_p, th_p):
    return f'<section class="doc"><h2>{L(en_h, th_h)}</h2><p>{L(en_p, th_p)}</p></section>'

priv = f"""
<section class="page-head">
  <h1>{L('Privacy policy', 'นโยบายความเป็นส่วนตัว')}</h1>
  <p class="small">{L('Effective 28 November 2026. Applies to JN-PLAY M3U for iPhone.', 'มีผล 28 พฤศจิกายน 2569 ใช้กับ JN-PLAY M3U สำหรับ iPhone')}</p>
</section>
{sec('Summary', 'สรุป',
     'JN-PLAY has no account system and no server that collects your personal data. Most data stays on your device. Some third-party services you use through the app, such as websites, purchases and ads, process data under their own policies, as described below.',
     'JN-PLAY ไม่มีระบบบัญชีและไม่มีเซิร์ฟเวอร์ที่เก็บข้อมูลส่วนบุคคลของคุณ ข้อมูลส่วนใหญ่อยู่ในเครื่อง บริการของบุคคลที่สามที่คุณใช้ผ่านแอป เช่น เว็บไซต์ การซื้อ และโฆษณา ประมวลผลข้อมูลตามนโยบายของตนเอง ตามรายละเอียดด้านล่าง')}
{sec('On-device data', 'ข้อมูลในเครื่อง',
     'JN-PLAY stores YouTube links, favourites, recent links, searches, bookmarks, your media library and preferences on this device. This version has no JN-PLAY account or cloud-sync server. You can clear these records in Settings. Clearing website data signs you out of websites in the in-app browser; it does not cancel Apple subscriptions.',
     'JN-PLAY เก็บลิงก์ YouTube รายการโปรด ลิงก์ล่าสุด คำค้นหา บุ๊กมาร์ก คลังสื่อ และการตั้งค่าไว้ในเครื่องนี้ เวอร์ชันนี้ไม่มีบัญชี JN-PLAY หรือเซิร์ฟเวอร์ซิงก์ คุณล้างข้อมูลเหล่านี้ได้ในหน้าตั้งค่า การล้างข้อมูลเว็บจะออกจากระบบเว็บไซต์ในเบราว์เซอร์ของแอป ไม่ได้ยกเลิกการสมัครสมาชิกของ Apple')}
{sec('External websites', 'เว็บไซต์ภายนอก',
     'When a website opens in the app, its provider may receive your IP address, browser information, cookies, account details and what you enter, under that website’s policy. JN-PLAY has no password database of its own; websites and WebKit may keep session data. YouTube link thumbnails are requested from YouTube’s image servers, which involves a connection to that service.',
     'เมื่อเปิดเว็บไซต์ในแอป ผู้ให้บริการเว็บไซต์อาจได้รับที่อยู่ IP ข้อมูลเบราว์เซอร์ คุกกี้ รายละเอียดบัญชี และข้อมูลที่คุณป้อน ตามนโยบายของเว็บไซต์นั้น JN-PLAY ไม่มีฐานข้อมูลรหัสผ่านของตนเอง เว็บไซต์และ WebKit อาจเก็บข้อมูลเซสชัน ภาพตัวอย่างลิงก์ YouTube โหลดจากเซิร์ฟเวอร์ภาพของ YouTube จึงมีการเชื่อมต่อกับบริการนั้น')}
{sec('Settings file', 'ไฟล์ตั้งค่า',
     'The app periodically downloads a small public settings file containing only numbers, such as the free daily time limits, from this website (hosted on GitHub Pages). No personal data is sent, but the host sees your IP address as in any connection.',
     'แอปดาวน์โหลดไฟล์ตั้งค่าสาธารณะขนาดเล็กที่มีแต่ตัวเลข เช่น เวลาใช้งานฟรีรายวัน จากเว็บไซต์นี้ (โฮสต์บน GitHub Pages) เป็นระยะ โดยไม่ส่งข้อมูลส่วนบุคคล แต่ผู้โฮสต์เห็นที่อยู่ IP ตามปกติของการเชื่อมต่อ')}
{sec('Purchases', 'การซื้อ',
     'Apple handles payment. RevenueCat processes purchase history, an anonymous app user identifier and subscription entitlement data to validate and restore purchases and for subscription reporting. JN-PLAY does not receive your payment card number. See the RevenueCat privacy policy at revenuecat.com/privacy.',
     'Apple จัดการการชำระเงิน RevenueCat ประมวลผลประวัติการซื้อ รหัสผู้ใช้แบบไม่ระบุชื่อ และข้อมูลสิทธิ์สมาชิก เพื่อตรวจสอบและกู้คืนการซื้อ และรายงานการสมัครสมาชิก JN-PLAY ไม่ได้รับหมายเลขบัตรของคุณ ดูนโยบายของ RevenueCat ที่ revenuecat.com/privacy')}
{sec('Advertising', 'โฆษณา',
     'Free users see banner ads served by Google Mobile Ads in the Library, Browser and Watch in Car tabs. Google may process IP address, device identifiers, approximate location, advertising data, interactions, performance and crash data to serve and measure ads. iOS may ask for tracking permission so Google can use the advertising identifier; you can decline and keep using the app, and ads may still appear without it. Where required, consent and privacy choices are handled through Google’s User Messaging Platform, and you can review them in the app.',
     'ผู้ใช้ฟรีเห็นแบนเนอร์โฆษณาที่แสดงโดย Google Mobile Ads ในแท็บคลัง เบราว์เซอร์ และดูในรถ Google อาจประมวลผลที่อยู่ IP ตัวระบุอุปกรณ์ ตำแหน่งโดยประมาณ ข้อมูลโฆษณา การโต้ตอบ ประสิทธิภาพ และข้อมูลการขัดข้อง เพื่อแสดงและวัดผลโฆษณา iOS อาจขออนุญาตติดตามเพื่อให้ Google ใช้ตัวระบุโฆษณา คุณปฏิเสธและใช้แอปต่อได้ โฆษณายังอาจแสดงโดยไม่มีตัวระบุนี้ ตามที่กฎหมายกำหนด การขอความยินยอมและตัวเลือกความเป็นส่วนตัวจัดการผ่าน User Messaging Platform ของ Google และตรวจสอบได้ในแอป')}
{sec('Location', 'ตำแหน่งที่ตั้ง',
     'Location is used only for the map and turn-by-turn directions when you request them, including while navigating. It is not sent to JN-PLAY servers because there are none.',
     'ตำแหน่งที่ตั้งใช้เฉพาะแผนที่และการนำทางเมื่อคุณสั่ง รวมถึงขณะนำทาง ไม่ถูกส่งไปยังเซิร์ฟเวอร์ของ JN-PLAY เพราะไม่มีเซิร์ฟเวอร์ดังกล่าว')}
{sec('Background playback and third-party services', 'การเล่นเบื้องหลังและบริการของบุคคลที่สาม',
     'Background playback applies only to videos imported into your library. Premium does not include memberships or background-playback rights for YouTube, Netflix or other services, and does not grant CarPlay permission from Apple.',
     'การเล่นเบื้องหลังครอบคลุมเฉพาะวิดีโอที่นำเข้าในคลังของคุณ Premium ไม่รวมสมาชิกหรือสิทธิ์เล่นเบื้องหลังของ YouTube, Netflix และบริการอื่น และไม่ใช่การให้สิทธิ์ CarPlay จาก Apple')}
{sec('Contact and changes', 'การติดต่อและการเปลี่ยนแปลง',
     'To contact the developer, open Settings → Privacy and support → Contact the developer in the app. We may update this policy; the effective date above will change when we do.',
     'หากต้องการติดต่อผู้พัฒนา เปิดการตั้งค่า → ความเป็นส่วนตัวและการช่วยเหลือ → ติดต่อผู้พัฒนา ในแอป เราอาจปรับปรุงนโยบายนี้ และจะเปลี่ยนวันที่มีผลด้านบนเมื่อมีการปรับปรุง')}
"""
write("privacy.html", page("privacy.html", "Privacy policy", "นโยบายความเป็นส่วนตัว", priv))

# ---------------------------------------------------------------- support
faqs = [
 ("How do I add videos?", "เพิ่มวิดีโอได้อย่างไร",
  "Open the Library tab, tap Add media and choose a video from Files or Photos. You can also import an M3U playlist from a file or a URL. Only add media you have the right to use.",
  "เปิดแท็บคลัง แตะเพิ่มสื่อ แล้วเลือกวิดีโอจาก Files หรือ Photos นำเข้าเพลย์ลิสต์ M3U จากไฟล์หรือ URL ได้เช่นกัน เพิ่มเฉพาะสื่อที่คุณมีสิทธิ์ใช้"),
 ("JN-PLAY does not appear on the CarPlay screen", "ไม่เห็น JN-PLAY บนจอ CarPlay",
  "Update iOS, reconnect CarPlay, then check Settings → General → CarPlay → your car → Customize and make sure JN-PLAY M3U is shown. Some vehicles limit video; availability follows the vehicle.",
  "อัปเดต iOS เชื่อมต่อ CarPlay ใหม่ แล้วตรวจที่การตั้งค่า → ทั่วไป → CarPlay → รถของคุณ → ปรับแต่ง ว่าแสดง JN-PLAY M3U อยู่ รถบางรุ่นจำกัดวิดีโอ การใช้งานขึ้นกับตัวรถ"),
 ("Why is video unavailable while driving?", "ทำไมดูวิดีโอขณะขับไม่ได้",
  "Video in the car is meant for when the vehicle is safely parked. The app shows a safety notice on every connection, and the vehicle decides when video can be shown.",
  "วิดีโอในรถมีไว้สำหรับตอนจอดรถในที่ปลอดภัย แอปแสดงข้อความเตือนความปลอดภัยทุกครั้งที่เชื่อมต่อ และตัวรถเป็นผู้กำหนดว่าจะแสดงวิดีโอได้เมื่อใด"),
 ("What are the free limits?", "แผนฟรีมีข้อจำกัดอะไรบ้าง",
  "The free plan includes <span data-limit-text=\"browsing\">40 minutes</span> of CarPlay web browsing and <span data-limit-text=\"mirroring\">20 minutes</span> of screen mirroring per day, resetting at midnight, and up to 5 pinned services. Premium removes these limits and ads.",
  "แผนฟรีท่องเว็บบน CarPlay ได้ <span data-limit-text=\"browsing\">40 นาที</span> และสะท้อนหน้าจอ <span data-limit-text=\"mirroring\">20 นาที</span> ต่อวัน รีเซ็ตตอนเที่ยงคืน และปักหมุดได้ 5 บริการ Premium ปลดข้อจำกัดและโฆษณา"),
 ("Restore purchases or redeem a code", "กู้คืนการซื้อหรือแลกโค้ด",
  "Open the Premium screen and tap Restore. To redeem an offer code, go to Settings → Redeem an offer code and enter it in Apple’s sheet. It can take a minute to appear.",
  "เปิดหน้า Premium แล้วแตะกู้คืน หากต้องการแลกโค้ด ไปที่ตั้งค่า → แลกรับสิทธิ์ด้วยโค้ด แล้วกรอกในหน้าต่างของ Apple อาจใช้เวลาสักครู่กว่าจะแสดงผล"),
 ("Ads and privacy choices", "โฆษณาและตัวเลือกความเป็นส่วนตัว",
  "Free users see banner ads. If privacy options are available for your region, they appear in Settings. See the privacy policy for details.",
  "ผู้ใช้ฟรีเห็นแบนเนอร์โฆษณา หากภูมิภาคของคุณมีตัวเลือกความเป็นส่วนตัว จะแสดงในหน้าตั้งค่า ดูรายละเอียดในนโยบายความเป็นส่วนตัว"),
 ("Contact the developer", "ติดต่อผู้พัฒนา",
  "In the app, open Settings → Privacy and support → Contact the developer. Please include your iPhone model, iOS version and what happened.",
  "ในแอป เปิดการตั้งค่า → ความเป็นส่วนตัวและการช่วยเหลือ → ติดต่อผู้พัฒนา โปรดแจ้งรุ่น iPhone เวอร์ชัน iOS และสิ่งที่เกิดขึ้น"),
]
items = "".join(f'<details class="faq"><summary>{L(qe, qt)}</summary><p>{L(ae, at)}</p></details>' for qe, qt, ae, at in faqs)
sup = f"""
<section class="page-head">
  <h1>{L('Support', 'ช่วยเหลือ')}</h1>
  <p class="lead">{L('Answers to common questions about JN-PLAY M3U.', 'คำตอบสำหรับคำถามที่พบบ่อยเกี่ยวกับ JN-PLAY M3U')}</p>
</section>
<section class="faqs">{items}</section>
"""
write("support.html", page("support.html", "Support", "ช่วยเหลือ", sup,
      extra_js='<script src="assets/data.js"></script><script>JNData.limitsOnly();</script>'))
print("built")
