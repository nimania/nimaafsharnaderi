#!/usr/bin/env python3
"""سازندهٔ سایت. متن‌ها همین‌جا هستند؛ پس از تغییر: python3 build.py
برای اتصال دامنهٔ تازه فقط ORIGIN را عوض کنید (همهٔ لینک‌های داخلی نسبی‌اند)."""
import datetime, hashlib, html, json, pathlib, re

ORIGIN = "https://nimania.github.io/nimaafsharnaderi"
YT = "https://www.youtube.com/@nimaafsharnaderi"
N = "https://nimania.net"
TG = "https://t.me/nimaafsharnaderi"
ROLE = "روزنامه‌نگار و تحلیلگر رفتار و استراتژی"
ROOT = pathlib.Path(__file__).parent


# While the site is being edited on github.io, keep search engines out. nimania.net sets its own robots tag.
DRAFT = True

LOGOS = {
    "kalam-tv": "کلام‌تی‌وی", "asia": "روزنامهٔ آسیا", "retro": "هات‌داگ رترو", "pendar": "پندار", "payam-ma": "روزنامهٔ پیام ما",
    "payam-jadval": "پیام جدول", "pishkhan": "پیشخوان کتاب", "badbadak": "بادبادک",
    "meshki-media": "مشکی مدیا", "graffiti": "نمایشگاه گرافیتی",
    "isar": "کمپین ایثار", "unesco": "یونسکو", "cheshmeh": "نشر چشمه",
    "rasht-municipality": "شهرداری رشت", "tehran-municipality": "شهرداری تهران",
    "maktab-tehran": "مکتب تهران", "cinere": "سینره",
    "bukhara": "مجلهٔ بخارا", "pendarbazaar": "پنداربازار",
    "tabiat-zendeh": "طبیعت زنده", "zardband": "زردبند", "inlay": "این‌لی",
}

# نشان‌های عمودی یا مربعی که در ارتفاع معمول خوانا نیستند
TALL = {"kalam-tv", "rasht-municipality", "tehran-municipality", "cheshmeh", "maktab-tehran", "tabiat-zendeh"}


def logos(up, *names):
    """Official logo files only, from assets/logos/. A name without a file is left out."""
    items = []
    for n in names:
        for ext in ("svg", "png", "webp"):
            if (ROOT / f"assets/logos/{n}.{ext}").exists():
                tall = ' class="tall"' if n in TALL else ""
                items.append(f'<li><img{tall} src="{up}assets/logos/{n}.{ext}" alt="لوگوی {LOGOS[n]}"></li>')
                break
    return f'<ul class="logos">{"".join(items)}</ul>' if items else ""


VER = {f: hashlib.sha256((ROOT / "assets" / f).read_bytes()).hexdigest()[:8] for f in ("site.js", "site.css")}  # نسخهٔ قدیمی از حافظهٔ مرورگر خوانده نشود


def shell(path, title, desc, body, up="", schema=None, index=True):
    script = f'\n<script src="{up}assets/site.js?v={VER["site.js"]}" defer></script>' if "data-telegram" in body or "data-video" in body or "data-filter" in body or "data-search" in body else ""
    home = up or "./"
    cur = {p: ' aria-current="page"' if path.startswith(p) else "" for p in ("videos/", "writing/", "ketab/", "jostoju/", "about/", "projects/", "social-responsibility/", "jadval/", "nameh/")}
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if schema else ""
    robots = "" if index and not DRAFT else '<meta name="robots" content="noindex">'
    return f"""<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">{robots}
<link rel="canonical" href="{ORIGIN}/{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fa_IR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{ORIGIN}/{path}">
<meta property="og:image" content="{ORIGIN}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1b1c1e">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/Estedad.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css?v={VER["site.css"]}">
{ld}
</head>
<body>
<a class="skip" href="#main">رفتن به محتوا</a>
<header class="top"><div class="wrap">
<a class="name" href="{home}">نیما افشارنادری</a>
<nav aria-label="ناوبری اصلی"><ul>
<li><a href="{up}videos/"{cur["videos/"]}>ویدئوها</a></li>
<li><a href="{up}writing/"{cur["writing/"]}>نوشته‌ها</a></li>
<li><a href="{up}ketab/"{cur["ketab/"]}>کتاب‌ها</a></li>
<li><a href="{up}projects/"{cur["projects/"]}>پروژه‌ها</a></li>
<li><a href="{up}jadval/"{cur["jadval/"]}>جدول</a></li>
<li><a href="{up}social-responsibility/"{cur["social-responsibility/"]}>مسئولیت اجتماعی</a></li>
<li><a href="{N}/diner/">نیما داینر</a></li>
<li><a href="{up}nameh/"{cur["nameh/"]}>نامه</a></li>
<li><a href="{up}about/"{cur["about/"]}>دربارهٔ من</a></li>
<li><a href="#contact">تماس</a></li>
<li class="find-link"><a href="{up}jostoju/"{cur["jostoju/"]}>جست‌وجو</a></li>
</ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot" id="contact"><div class="wrap">
<h2>تماس</h2>
<p>برای همکاری، گفت‌وگو و سفارش کتاب یا مشاوره، در تلگرام پیام بدهید.</p>
<div class="actions"><a class="btn" href="{TG}">پیام در تلگرام</a></div>
<ul class="links">
<li><a href="{YT}">یوتیوب</a></li>
<li><a href="https://shows.acast.com/audio-novel">پادکست</a></li>
<li><a href="https://t.me/thenimaafsharnaderi">کانال تلگرام</a></li>
<li><a href="https://www.instagram.com/nima.afsharnaderi">اینستاگرام</a></li>
<li><a href="https://x.com/nimania">ایکس</a></li>
<li><a href="{N}/photography/">عکاسی</a></li>
<li><a href="{N}/jan-kalam/">جان کلام</a></li>
<li><a href="{N}/jan-e-majara/">جان ماجرا</a></li>
<li><a href="{N}/noktehaye-nima/">نکته‌های نیما</a></li>
<li><a href="{N}/media/">آرشیو آثار</a></li>
</ul>
</div></footer>{script}
</body>
</html>
"""


FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
MONTHS = "فروردین اردیبهشت خرداد تیر مرداد شهریور مهر آبان آذر دی بهمن اسفند".split()


def jalali(iso):
    """تاریخ میلادی ISO (زمان جهانی یا فقط روز) به تاریخ شمسی تهران."""
    d = datetime.datetime.fromisoformat(iso)
    if "T" in iso:
        d = d + datetime.timedelta(hours=3, minutes=30)
    y, m, day = d.year, d.month, d.day
    n = 355666 + 365 * y + ((y + (m > 2)) + 3) // 4 - ((y + (m > 2)) + 99) // 100 + ((y + (m > 2)) + 399) // 400 + day + [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334][m - 1]
    jy = -1595 + 33 * (n // 12053); n %= 12053
    jy += 4 * (n // 1461); n %= 1461
    if n > 365:
        jy += (n - 1) // 365; n = (n - 1) % 365
    jm, jd = (1 + n // 31, 1 + n % 31) if n < 186 else (7 + (n - 186) // 30, 1 + (n - 186) % 30)
    return f"{jd} {MONTHS[jm - 1]} {jy}".translate(FA)


VCFG = json.loads((ROOT / "content/video-programs.json").read_text("utf-8"))
VIDEOS = json.loads((ROOT / "content/videos.json").read_text("utf-8"))
PROGRAMS = {p["key"]: p for p in VCFG["programs"]}
WCFG = json.loads((ROOT / "content/writing-sources.json").read_text("utf-8"))
WRITING = json.loads((ROOT / "content/writing.json").read_text("utf-8"))
KINDS = [("press", "یادداشت‌های مطبوعاتی"), ("nokteha", "نکته‌های نیما"), ("review", "نقد رستوران و کافه"), ("matn", "جان کلام و جان ماجرا")]


def vtitle(v):
    """نام برنامه جدا نشان داده می‌شود؛ پس از انتهای عنوان برداشته می‌شود."""
    name = PROGRAMS.get(v["program"], {}).get("name")
    t = re.sub(rf"\s*\|\s*{re.escape(name)}( با نیما افشارنادری)?\s*$", "", v["title"]) if name else v["title"]
    return html.escape(t.replace("\u200c ", " ").strip("\u200c "))


def vmeta(v):
    name = PROGRAMS.get(v["program"], {}).get("name")
    return f'{name}، {jalali(v["published"])}' if name else jalali(v["published"])


def vcard(v, up, h="h3", play=True):
    # صفحهٔ اول مستقیم به یوتیوب می‌رود (play=False)؛ در آرشیو، ویدئو همان‌جا پخش می‌شود.
    act = f'data-video="{v["id"]}"' if play else 'target="_blank" rel="noopener"'
    return (f'<li data-k="{v["program"] or "other"}"><a {act} href="https://www.youtube.com/watch?v={v["id"]}"><img src="{up}assets/videos/{v["id"]}.webp" alt="" width="640" height="360" loading="lazy">'
            f'<{h}>{vtitle(v)}</{h}></a><p class="meta">{vmeta(v)}</p></li>')


def wcard(w, h="h3"):
    return (f'<li data-k="{w["kind"]}"><p class="meta">{w["label"]}، {jalali(w["date"])}</p><{h}><a href="{w["url"]}">{html.escape(w["title"])}</a></{h}><p>{html.escape(w["summary"])}</p></li>')


def filters(items, label):
    """دکمه‌های دسته‌بندی؛ بدون جاوااسکریپت پنهان می‌مانند و همهٔ فهرست دیده می‌شود."""
    b = "".join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if not k else "false"}">{t}</button>' for k, t in [("", "همه")] + items)
    return f'<div class="filters" role="group" aria-label="{label}" hidden>{b}</div>'


feat_v = next((v for v in VIDEOS if v["id"] == VCFG["featured"]), VIDEOS[0])
latest_v = [v for v in VIDEOS if v is not feat_v][:6]



FIDIBO = "https://fidibo.com/book/67054-%DA%A9%D8%AA%D8%A7%D8%A8-%D8%B9%DA%A9%D8%B3-%D9%86%D8%A7%D8%A8"
BOOKS = [("01", "مرجع جامع مدیریت رستوران"), ("02", "کوچک شروع کن"), ("03", "دوام بیاور"),
         ("06", "شف"), ("05", "منوی سودده")]
books = "".join(f'<li><a href="{N}/library/{n}/"><img src="assets/book-{n}.webp" alt="کتاب {t}" width="200" height="284" loading="lazy"></a></li>' for n, t in BOOKS)

HOME = f"""<section class="hero"><div class="wrap">
<div class="hero-copy">
<h1>کشف منطق پنهان پشت اتفاقات آشکار</h1>
<p class="role">{ROLE}</p>
<p class="lead">جان کلامِ آن‌چه هر روز می‌فهمم را با شما در میان می‌گذارم.</p>
<div class="actions"><a class="btn" href="{YT}">تماشا در یوتیوب</a><a class="btn line" href="about/">دربارهٔ من</a><a class="btn line" href="#contact">تماس</a></div>
</div>
<img src="assets/portrait.webp" alt="پرترهٔ نیما افشارنادری" width="720" height="720" fetchpriority="high">
</div></section>

<section class="sec" id="videos"><div class="wrap">
<div class="head"><h2>ویدئوها</h2><a class="more" href="videos/">همهٔ ویدئوها</a></div>
<a class="vfeat" target="_blank" rel="noopener" href="https://www.youtube.com/watch?v={feat_v["id"]}"><img src="assets/videos/{feat_v["id"]}.webp" alt="" width="640" height="360" loading="lazy"><span><strong>{vtitle(feat_v)}</strong><span class="note">{VCFG["featured_note"]}</span><span class="meta">{vmeta(feat_v)}</span></span></a>
<h3 class="sub">تازه‌ترین‌ها</h3>
<ul class="vgrid">{"".join(vcard(v, "", "h4", False) for v in latest_v)}</ul>
</div></section>

<section class="sec" id="pages"><div class="wrap">
<h2>صفحه‌ها</h2>
<ul class="dir">
<li id="books"><a href="ketab/"><h3>کتاب‌ها</h3><p>عکاسی، ترجمه، پژوهش و کتاب‌های رستوران‌داری</p></a></li>
<li id="projects"><a href="projects/"><h3>پروژه‌ها</h3><p>هات‌داگ رترو، پندار، پیشخوان کتاب، مستند، نقاشی و گرافیتی</p></a></li>
<li id="websites"><a href="projects/websites/"><h3>طراحی و مدیریت وب‌سایت</h3><p>خدمات راه‌اندازی رسانه، فروشگاه و وب‌سایت سازمانی</p></a></li>
<li><a href="writing/"><h3>نوشته‌ها</h3><p>یادداشت‌ها، نکته‌ها و نقد رستوران و کافه</p></a></li>
<li id="social"><a href="social-responsibility/"><h3>مسئولیت اجتماعی</h3><p>همکاری با یونسکو، کمپین ایثار و ترویج کتاب‌خوانی</p></a></li>
<li id="more"><a href="jadval/"><h3>جدول و سرگرمی</h3><p>حل آنلاین و سفارش جدول</p></a></li>
<li><a href="nameh/"><h3>نامه</h3><p>عضویت با ایمیل و انتخاب موضوع</p></a></li>
</ul>
</div></section>

<section class="diner" id="diner"><div class="wrap">
<div><h2>نیما داینر</h2><p>کتاب، ابزار و مشاوره برای رستوران و کافه</p></div>
<div class="actions" id="get-book"><a class="btn dark" href="{N}/diner/">سایت نیما داینر</a><a class="btn line" href="{N}/consultation/">مشاوره</a><a class="btn line" href="{N}/library/">کتابخانه</a><a class="btn line" href="{N}/diner/advertising/">آگهی و همکاری</a></div>
</div></section>"""

KETAB = f"""<div class="wrap page list">
<h1>کتاب‌ها</h1>
<section><h2>عکاسی، ترجمه و پژوهش</h2>
<div class="bookrow">
<figure><img src="../assets/ordinary-people.webp" alt="پرترهٔ مردی خندان با سربند، از کتاب آدم‌های معمولی ایران" width="803" height="1138" loading="lazy"><figcaption>سنندج، از کتاب آدم‌های معمولی ایران</figcaption></figure>
<ul class="pieces">
<li><p class="meta">کتاب عکس، شورآفرین، ۱۳۹۵</p><h2 class="big">آدم‌های معمولی ایران</h2><p>عکس‌هایم از زندگی روزمرهٔ آدم‌هایی که نه بازیگرند، نه سیاستمدار، نه ورزشکار؛ از تهران و سنندج تا جواهرده و بندر ترکمن.</p></li>
<li class="withcover"><img src="../assets/book-aks-e-nab.webp" alt="جلد کتاب عکس ناب" width="211" height="289" loading="lazy"><div><p class="meta">ترجمه، شورآفرین، ۱۳۹۴</p><h2><a href="{FIDIBO}">عکس ناب</a></h2><p>۷۱ نکته برای عکاسی، نوشتهٔ الین رانتاکرانس و توبیاس هاگبرگ. <a href="https://x.com/nimania/status/1763240745710788920">متن کامل، رایگان</a></p></div></li>
<li class="publication-mark"><img src="../assets/logos/iran-book-house.png" alt="نشان مؤسسه خانهٔ کتاب" width="598" height="806" loading="lazy" decoding="async"><div><p class="meta">پژوهش، خانه کتاب، ۱۳۹۶</p><h2><a href="../projects/reading-research/">ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی</a></h2><p>ناشر، کتاب‌فروش و مروج کتاب از شبکه‌های اجتماعی چه استفاده‌ای می‌توانند بکنند.</p></div></li>
</ul>
</div>
</section>
<section><h2>رستوران‌داری</h2>
<div><ul class="books shelf">{books.replace('src="assets/', 'src="../assets/')}</ul>
<p class="intro">کتاب‌های نیما داینر برای صاحبان رستوران و کافه. <a href="{N}/library/">دیدن همه و سفارش</a></p></div>
</section>
</div>"""

ABOUT = f"""<div class="wrap page">
<h1>دربارهٔ من</h1>
<div class="about-lead"><p class="intro">نیما افشارنادری هستم، {ROLE}. موضوع کارم از سیاست و رسانه تا فرهنگ و رستوران عوض می‌شود، اما پرسشم معمولاً یکی است: چه انگیزه‌ها و محدودیت‌هایی این اتفاق را ساخته‌اند؟</p><figure class="about-portrait"><img src="../assets/nima-professional-2026.webp" width="826" height="1100" decoding="async" alt="پرترهٔ تازهٔ نیما افشارنادری"><figcaption>آذر ۱۴۰۵</figcaption></figure></div>

<section><h2>امروز</h2><div class="prose"><ul>
<li><h3>یوتیوب</h3><p>هر روز در <a href="{YT}">کانالم</a> خبر، تحلیل و جان کلام منتشر می‌کنم. نسخهٔ صوتی‌شان در <a href="https://shows.acast.com/audio-novel">پادکست</a> هست.</p></li>
<li><h3>نیما داینر</h3><p>دربارهٔ رستوران‌داری <a href="{N}/library/">کتاب</a> می‌نویسم و به صاحبان رستوران و کافه <a href="{N}/consultation/">مشاوره</a> می‌دهم.</p></li>
<li><h3>مشکی مدیا</h3><p>ری‌کپ سریال‌های ترکی و تحلیل ریتینگ روزانهٔ آن‌ها. <a href="../projects/#meshki">شرح</a></p></li>
<li><h3>همایش ملی مسئولیت اجتماعی و حاکمیت شرکتی کرمان</h3><p>۱۴۰۵؛ مدیر تولید محتوا و مسئول طراحی، راه‌اندازی و مدیریت وب‌سایت رسمی سومین دورهٔ همایش و نمایشگاه. <a href="../projects/#kerman-csr">شرح فعالیت</a> · <a href="https://kermancsr.ir/?organizers=1">معرفی رسمی تیم اجرایی</a></p></li>
<li><h3>یادداشت و جدول</h3><p>برای روزنامهٔ پیام ما یادداشت می‌نویسم و جدول کلمات متقاطع طراحی می‌کنم. <a href="../jadval/">نمونه و سفارش</a></p>{logos("../", "payam-ma")}</li>
</ul></div></section>

<section><h2>کتاب‌ها</h2><div class="prose"><ul>
<li><h3>آدم‌های معمولی ایران</h3><p>کتاب عکس، شورآفرین، ۱۳۹۵.</p></li>
<li><h3>عکس ناب</h3><p>ترجمه، شورآفرین، ۱۳۹۴. <a href="https://x.com/nimania/status/1763240745710788920">متن کامل، رایگان</a>، یا نسخهٔ الکترونیکی در <a href="{FIDIBO}">فیدیبو</a>.</p></li>
<li class="publication-mark"><img src="../assets/logos/iran-book-house.png" alt="نشان مؤسسه خانهٔ کتاب" width="598" height="806" loading="lazy" decoding="async"><div><h3><a href="../projects/reading-research/">ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی</a></h3><p>پژوهش، خانه کتاب، ۱۳۹۶.</p></div></li>
<li><h3>کتابخانهٔ نیما داینر</h3><p>مجموعهٔ کتاب‌هایم دربارهٔ رستوران‌داری، در <a href="{N}/library/">سایت نیما داینر</a>.</p></li>
</ul></div></section>

<section><h2>پیش از این</h2><figure class="career-portrait"><img src="../assets/nima-archival.webp" width="600" height="400" loading="lazy" decoding="async" alt="پرترهٔ آرشیوی نیما افشارنادری با کت و کراوات"><figcaption>پرترهٔ آرشیوی</figcaption></figure><div class="prose"><ul>
<li><h3>پندار</h3><p>سایت و مؤسسهٔ فرهنگی‌هنری، از ۱۳۷۹. <a href="../projects/pendar/">شرح</a></p></li>
<li><h3>پادکست پندار</h3><p>تهیه‌کنندهٔ یکی از نخستین پادکست‌های فارسی، از ۱۳۸۴. <a href="../projects/pendar/#podcast">شرح</a></p></li>
<li><h3>وبلاگ‌نویسی</h3><p>از نسل آغازین وبلاگ‌نویسان فارسی در ۱۳۸۰؛ سلمان جریری در خاطرات بیستمین سالگرد وبلاگ فارسی به معرفی وبلاگ من در هفته‌های نخست و نقش پندار اشاره کرده است. <a href="https://www.globalpersian.com/salman/weblog.html">روایت سلمان جریری</a>.</p></li>
<li><h3>همکاری با یونسکو</h3><p>مدیر دورهٔ آموزش روزنامه‌نگاری در ۱۲ مدرسهٔ تهران، ۱۳۸۸. <a href="../social-responsibility/unesco/">شرح و مدارک</a></p></li>
<li><h3>پاتوق، مجلهٔ زیگزاگ</h3><p>ستون نقد رستوران، ۱۳۷۹ تا ۱۳۸۱.</p></li>
<li><h3>دنیای کامپیوتر و ارتباطات</h3><p>مطلب «گوشه و کنار»، شهریور ۱۳۸۳. <a href="https://www.magiran.com/volume/9242">فهرست شمارهٔ ۲۵، صفحهٔ ۷۰</a>.</p></li>
<li><h3>سایت‌نامه، روزنامهٔ اعتماد</h3><p>بررسی وب‌سایت‌ها و رسانه‌های دیجیتال؛ نمونهٔ مستند: سایت‌نامهٔ تابناک، ۲۳ بهمن ۱۳۹۱. <a href="https://www.magiran.com/newspapertoc/24739">شمارهٔ ۲۶۱۴ اعتماد</a>.</p></li>
<li><h3>نوشتن به انگلیسی</h3><p>مقاله دربارهٔ فرصت‌ها و محدودیت‌های زبان فارسی در اینترنت و رقابت پلتفرم‌های دیجیتال، ۲۰ دسامبر ۲۰۲۳. <a href="https://nimania.medium.com/cage-fighting-soaring-for-the-local-languages-cda2ef5011d6">متن در Medium</a> · <a href="https://nimania.medium.com/">آرشیو نوشته‌های انگلیسی</a>.</p></li>
<li><h3>عکاسی و تصویرسازی</h3><p>نمونه‌کارهای تصویری در حوزهٔ طبیعت، فرهنگ، زندگی روزمره، معماری و غذا. <a href="https://www.shutterstock.com/nb/g/nimania">آرشیو حرفه‌ای Shutterstock</a> · <a href="{N}/photography/">عکاسی در سایت</a>.</p></li>
<li><h3>روزنامهٔ آسیا</h3><p>مسئول راه‌اندازی و مدیریت وب‌سایت‌های فارسی و انگلیسی روزنامهٔ آسیا، ۱۳۸۵ تا ۱۳۸۶. <a href="../projects/#asia">شرح</a></p>{logos("../", "asia")}</li>
<li><h3>نشانی: مالزی</h3><p>مرجع خبری ایرانیان مالزی، ۱۳۹۰ تا ۱۳۹۲.</p></li>
<li><h3>پیشخوان کتاب</h3><p>برنامهٔ ویدئویی، صفحهٔ فیس‌بوک و سه فروشگاه کتاب. <a href="../projects/pishkhan/">شرح</a></p></li>
<li><h3>بادبادک</h3><p>برنامهٔ ویدئویی سبک زندگی، ۱۳۹۰. <a href="../projects/badbadak/">شرح</a></p>{logos("../", "badbadak")}</li>
<li><h3>مشاورهٔ شبکه‌های اجتماعی</h3><p>شرکت طبیعت زنده، برای برندهایی مثل سینره، زردبند و این‌لی.</p>{logos("../", "tabiat-zendeh", "cinere", "zardband", "inlay")}</li>
<li><h3>نقاشی و طراحی</h3><p>بیشتر چهره می‌کشم. <a href="../projects/#painting">شرح</a></p></li>
<li><h3>گرافیتی‌ها</h3><p>عکس‌هایی از دیوارنوشته‌های تهران، ۱۳۸۵ و ۱۳۸۶. <a href="../projects/graffiti/">شرح</a></p></li>
<li><h3>مستندسازی</h3><p>کارگردانی مشترک مستند عبدالرحیم جعفری، و دستیاری کارگردان در «کی می‌رسد باران؟» دربارهٔ نیما یوشیج. <a href="../projects/#documentary">شرح</a></p></li>
<li><h3>پنداربازار</h3><p>فروشگاه آنلاین کتاب‌های پیشخوان کتاب، ۱۳۹۳. <a href="../projects/pishkhan/">شرح</a></p></li>
<li><h3>آی‌چشمه</h3><p>طراحی و راه‌اندازی کتاب‌فروشی آنلاین، با نشر چشمه، ۱۳۹۴. <a href="../projects/websites/">نمونه‌کارهای وب</a></p>{logos("../", "cheshmeh")}</li>
</ul></div></section>

<section><h2>داوری و افتخارات</h2><div class="prose"><ul class="shops">
<li><strong>داوری جشنواره‌ها</strong> جشنوارهٔ وبلاگ‌نویسی و جشنوارهٔ وب و موبایل ایران.</li>
<li><strong>ذره‌بین طلایی، ۱۳۸۵</strong> برگزیده‌شدن پندار در حوزهٔ بهینه‌سازی برای موتورهای جست‌وجو (SEO). <a href="https://emshabtv.blogspot.com/2006/09/pendarnet-istaghah.html">گزارش هم‌زمان</a></li>
<li><strong>ترویج کتاب‌خوانی</strong> دریافت جایزهٔ ترویج کتاب برای پیشخوان کتاب.</li>
<li><strong>فتوبلاگ برگزیده، ۱۳۸۶</strong> به‌همراه مهران افشارنادری، در جشنوارهٔ قورباغه طلایی ۲۰۰۶؛ <a href="https://gerdbad.blogfa.com/post/62">گزارش مراسم ۶ اردیبهشت ۱۳۸۶</a>.</li>
</ul><p class="meta">سال و عنوان دقیق برخی دوره‌های داوری و جایزهٔ پیشخوان در آرشیو تکمیل خواهد شد.</p><p><a href="../projects/websites/">خدمات طراحی، راه‌اندازی و مدیریت وب‌سایت</a></p></div></section>
<section><h2>چطور کار می‌کنم</h2><div class="prose">
<p>از مسئله شروع می‌کنم، نه از نظریه. واقعیت، نقل‌قول، فرضیه و نظر خودم را از هم جدا می‌کنم و جایی که شواهد کافی نیست، همان را می‌گویم.</p>
<p>در جان کلام، حرفِ گوینده را روایت می‌کنم. نقل یک دیدگاه به معنی تأیید آن نیست.</p>
</div></section>
</div>"""

MAP = (ROOT / "map-iran.svg.html").read_text("utf-8")
PROJECTS = f"""<div class="wrap page">
<h1>پروژه‌ها</h1>
<nav class="index" aria-label="فهرست پروژه‌ها"><ul><li><a href="#retro">هات‌داگ رترو</a></li><li><a href="#meshki">مشکی مدیا</a></li><li><a href="#pendar">پندار</a></li><li><a href="#asia">روزنامهٔ آسیا</a></li><li><a href="#kerman-csr">همایش کرمان</a></li><li><a href="../projects/websites/">طراحی و مدیریت وب‌سایت</a></li><li><a href="#pishkhan">پیشخوان کتاب</a></li><li><a href="#badbadak">بادبادک</a></li><li><a href="#documentary">مستندسازی</a></li><li><a href="#consulting">مشاوره</a></li><li><a href="#painting">نقاشی و طراحی</a></li><li><a href="#graffiti">گرافیتی‌ها</a></li><li><a href="../jadval/">جدول و سرگرمی</a></li></ul></nav>

<section id="retro"><h2><a href="../projects/retro/">هات‌داگ رترو</a></h2><div class="prose">
{logos("../", "retro")}
<p class="meta">نوشهر، ۱۴۰۵. از ایده تا اجرا</p>
<a href="../projects/retro/" tabindex="-1" aria-hidden="true"><img class="lead-img" src="../assets/retro-room.webp" alt="" width="1200" height="851" loading="lazy"></a>
<p>رستورانی ۱۶ صندلی با حال‌وهوای داینرهای دههٔ ۱۹۵۰ و ۱۹۶۰؛ از داستان و تم تا منو، فضا، بسته‌بندی و روال کار.</p>
<p><a href="../projects/retro/">صفحهٔ هات‌داگ رترو</a></p>
</div></section>

<section id="meshki"><h2>مشکی مدیا</h2><div class="prose">
{logos("../", "meshki-media")}
<p>کانال یوتیوبی دربارهٔ سریال‌های ترکی، با دو بخش:</p>
<ul class="dots">
<li>ری‌کپ و پاورقی: داستان هر قسمت به فارسی تعریف می‌شود.</li>
<li>ارزیابی و تحلیل: ریتینگ روزانهٔ سریال‌ها چه می‌گوید و کدام سریال بالا یا پایین رفته است.</li>
</ul>
<p><a href="https://www.youtube.com/@meshkimedia">مشکی مدیا در یوتیوب</a></p>
</div></section>

<section id="pendar"><h2><a href="../projects/pendar/">پندار</a></h2><div class="prose" id="podcast">
{logos("../", "pendar")}
<p class="meta">تهران، از ۱۳۷۹. بنیان‌گذار و سردبیر سایت</p>
<p>سایتی فرهنگی‌هنری از سال‌های اول وب فارسی، یکی از نخستین پادکست‌های فارسی و مؤسسه‌ای با همین نام.</p>
<p><a href="../projects/pendar/">صفحهٔ پندار</a></p>
</div></section>

<section id="asia"><h2>روزنامهٔ آسیا</h2><div class="prose">
{logos("../", "asia")}
<p class="meta">تهران، ۱۳۸۵ تا ۱۳۸۶</p>
<p>مسئول راه‌اندازی و مدیریت وب‌سایت روزنامهٔ اقتصادی آسیا در دو نسخهٔ فارسی و انگلیسی بودم.</p>
<p>این همکاری در دورهٔ سردبیری ایرج جمشیدی و با همراهی آیدین جمشیدی انجام شد.</p>
<h3>همکاران پروژه</h3><ul class="shops"><li><strong>مدیر فنی:</strong> امین رجایی</li><li><strong>بخش انگلیسی:</strong> سحر اکبریان</li><li><strong>تحریریه:</strong> آرمان اسلامبولچی و مهدی رشیدی</li></ul>
</div></section>

<section id="kerman-csr"><h2>سومین همایش و نمایشگاه ملی مسئولیت اجتماعی و حاکمیت شرکتی در صنایع و معادن</h2><div class="prose">
<p class="meta">کرمان، ۱۴۰۵. مدیر تولید محتوا</p>
<p>طراحی، راه‌اندازی و مدیریت وب‌سایت رسمی همایش، معماری اطلاعات و سامان‌دهی محتوای برنامه‌ها، کارگاه‌ها، بازدیدهای میدانی و نمایشگاه؛ توسعهٔ سامانهٔ ثبت‌نام و پیگیری متقاضیان.</p>
<p>در این پروژه، اطلاعات رویداد، معرفی سخنرانان و برگزارکنندگان و فرم‌های مستقل حضور و نمایشگاه در یک سامانهٔ عمومی یکپارچه شده‌اند.</p>
<p><a href="https://kermancsr.ir/">وب‌سایت رسمی همایش</a> · <a href="https://kermancsr.ir/?organizers=1">معرفی رسمی تیم اجرایی</a> · <a href="../projects/websites/">نمونه‌کارهای وب</a></p>
</div></section>

<section id="websites"><h2><a href="../projects/websites/">طراحی، راه‌اندازی و مدیریت وب‌سایت</a></h2><div class="prose"><p>تجربهٔ بیش از دو دهه در پروژه‌های شخصی، رسانه‌ای، فروشگاهی و رویدادی؛ از طراحی تا راه‌اندازی و مدیریت، متناسب با نیاز پروژه.</p><p><a href="../projects/websites/">خدمات و هفت نمونه‌کار</a></p></div></section>
<section id="pishkhan"><h2><a href="../projects/pishkhan/">پیشخوان کتاب</a></h2><div class="prose">
{logos("../", "pishkhan")}
<p class="meta">پروژه‌ای از پندار</p>
<p>برنامهٔ ویدئویی، صفحهٔ بزرگ کتاب در فیس‌بوک، سه فروشگاه در رشت، تهران و کرمان، و فروشگاه آنلاین پنداربازار.</p>
<p><a href="../projects/pishkhan/">صفحهٔ پیشخوان کتاب</a></p>
</div></section>

<section id="badbadak"><h2><a href="../projects/badbadak/">بادبادک</a></h2><div class="prose">
{logos("../", "badbadak", "kalam-tv", "cinere")}
<p class="meta">۱۳۹۰</p>
<p>برنامه‌ای ویدئویی دربارهٔ سبک زندگی، با محوریت جوان‌ها: از معرفی پاتوق‌ها و کافه‌ها تا فیلم و رویدادهای روز.</p>
<p>برنامه را با مهران افشارنادری می‌ساختم. مجری‌هایش مهرنوش گرگانی و مهران افشارنادری بودند. کلام‌تی‌وی اولین پلتفرم توزیع ویدئوهای بادبادک بود.</p><p><a href="https://www.facebook.com/badbadakmedia">بادبادک در فیسبوک</a></p>
<p>بعدها وب‌سایت بادبادک با همکاری سینره، برند شرکت طبیعت زنده، کار کرد. سایت امروز فعال نیست.</p>
<figure class="archive-site"><a href="../assets/badbadak-site-1396.png"><img src="../assets/badbadak-site-1396.png" alt="تصویر آرشیوی صفحهٔ نخست وب‌سایت بادبادک در ۱۳ خرداد ۱۳۹۶" width="1742" height="1520" loading="lazy" decoding="async"></a><figcaption>صفحهٔ نخست وب‌سایت بادبادک، ۱۳ خرداد ۱۳۹۶. <a href="../assets/badbadak-site-1396.png">مشاهدهٔ تصویر کامل</a></figcaption></figure><p><a href="../projects/badbadak/">پروندهٔ کامل بادبادک و آرشیو</a></p>
</div></section>

<section id="documentary"><h2>مستندسازی</h2><div class="prose">
<h3>مستند عبدالرحیم جعفری</h3>
{logos("../", "cheshmeh")}
<p>دربارهٔ بنیان‌گذار انتشارات امیرکبیر، ۱۳۹۰. من و مهران افشارنادری با هم کارگردانی‌اش کردیم، با همراهی نشر چشمه.</p>
<h3>کی می‌رسد باران؟</h3>
<p>مستندی دربارهٔ نیما یوشیج به کارگردانی علاء محسنی، ۲۰۰۸. دستیار کارگردان بودم.</p>
<p><a href="https://www.youtube.com/watch?v=w0udGZzgTr4">تماشا در یوتیوب</a></p>
</div></section>

<section id="consulting"><h2>مشاورهٔ شبکه‌های اجتماعی</h2><div class="prose">
{logos("../", "tabiat-zendeh", "cinere", "zardband", "inlay")}
<p>مشاور شبکه‌های اجتماعی شرکت طبیعت زنده بودم، برای برندهایی مثل سینره، زردبند و این‌لی.</p>
</div></section>

<section id="painting"><h2>نقاشی و طراحی</h2><div class="prose">
<p>بیشتر چهره می‌کشم: شاعرها، نویسنده‌ها و آدم‌های تاریخ معاصر.</p>
<p>بهرام بهرامی در نشریهٔ شهروند کانادا دربارهٔ من و نقاشی‌هایم نوشته است: <a href="https://x.com/nimania/status/1763484132472955273">«شروع کن به دویدن، می‌خواهم طرحت زنده باشد»</a>. شمارهٔ ۱۶۹۵، ۳۰ فروردین ۱۳۹۷.</p>
<ul class="shots">
<li><a href="https://x.com/nimania/status/1763484132472955273"><img src="../assets/shahrvand-1695.webp" alt="جلد شمارهٔ ۱۶۹۵ شهروند با عکس نیما افشارنادری و عنوان «شروع کن به دویدن، می‌خواهم طرحت زنده باشد»" width="900" height="1175" loading="lazy"></a></li>
<li><img src="../assets/painting-iraj-mirza.webp" alt="نقاشی سیاه و سفید چهرهٔ ایرج‌میرزا با کلاه بلند و سبیل" width="900" height="1336" loading="lazy"></li>
</ul>
</div></section>

<section id="graffiti"><h2><a href="../projects/graffiti/">گرافیتی‌ها</a></h2><div class="prose">
<p class="meta">تهران، ۱۳۸۵ و ۱۳۸۶. عکاسی</p>
<p>عکس‌هایم از نوشته‌ها و نقاشی‌های روی دیوارهای تهران، و شرکت در نمایشگاه گروهی «گرافیتی ایرانی».</p>
<ul class="shots">
<li class="wide"><img src="../assets/graffiti-eye.webp" alt="پیکری زرد و آبی که چشمی بزرگ در دست دارد، کنار نوشته‌ای سبز" width="1000" height="665" loading="lazy"></li>
</ul>
<p><a href="../projects/graffiti/">دیدن همهٔ عکس‌ها</a></p>
</div></section>
</div>"""

BACK = '<p class="meta"><a href="../../projects/">پروژه‌ها</a></p>'

RETRO = f"""<div class="wrap page">
{BACK}
<h1>هات‌داگ رترو</h1>
{logos("../../", "retro")}
<p class="intro">رستورانی ۱۶ صندلی در نوشهر، با حال‌وهوای داینرهای دههٔ ۱۹۵۰ و ۱۹۶۰. از داستان و تم شروع کردم و همان را تا منو، فضا، بسته‌بندی و روال کار آشپزخانه و سالن پیش بردم. ۱۴۰۵.</p>
<img class="wide-img" src="../../assets/retro-room.webp" alt="سالن رترو؛ دیوار قرمز و آبی و میز دونفره" width="1200" height="851">

<section><h2>داستان و تم</h2><div class="prose">
<p>یک غذای ساده، در جایی که دلیلی برای نشستن بدهد. رترو از دورانی الهام گرفت که غذای سریع با سرویس گرم و طراحی جسور همراه بود.</p>
<p>چند نشانه همه‌جا تکرار شد تا برند زود شناخته شود: فیروزه‌ای، قرمز، زرد خردلی و طرح شطرنجی. موسیقی هم از همان سال‌ها بود: بلوز، راک‌اندرول و بوگی‌ووگی.</p>
</div></section>

<section><h2>فضا</h2><div class="prose">
<p>با ۱۶ صندلی، هر متر حساب داشت: میزهای دونفره، دیوار دورنگ، کاشی شطرنجی و تابلوی نئونی که شب از خیابان دیده می‌شد.</p>
<ul class="shots">
<li><img src="../../assets/retro-neon.webp" alt="تابلوی نئون هات‌داگ رترو در شب" width="1000" height="750" loading="lazy"></li>
<li><img src="../../assets/retro-drawings.webp" alt="نقاشی‌های ماژیکی از هات‌داگ و سس رترو، چسبیده به یخچال رستوران" width="1000" height="750" loading="lazy"></li>
</ul>
</div></section>

<section><h2>منو</h2><div class="prose">
<p>منو کوتاه بود، با هات‌داگ در مرکز، تا آشپزخانهٔ کوچک از پسش بربیاید: هات‌داگ با سس‌های مخصوص خود رترو، کاری‌ورست آلمانی و قهوهٔ دمی.</p>
</div></section>

<section><h2>بسته‌بندی</h2><div class="prose">
<p>جعبه‌ها همان داستان را بیرون از رستوران می‌بردند: قرمز و سفید، حاشیهٔ شطرنجی و هات‌داگ‌هایی که در فضا سفر می‌کنند.</p>
<ul class="shots">
<li><img src="../../assets/retro-box.webp" alt="جعبهٔ قرمز و سفید هات‌داگ رترو با تصویرسازی فضایی" width="1000" height="750" loading="lazy"></li>
<li><img src="../../assets/retro-sleeve.webp" alt="جعبهٔ کشویی سفید و قرمز رترو روی میز چوبی" width="1000" height="750" loading="lazy"></li>
</ul>
</div></section>

<section><h2>اجرا</h2><div class="prose">
<p>پیگیری ساخت و تجهیز، نوشتن روال‌های کاری و باز کردن رستوران.</p>
<p>شعبهٔ نوشهر امروز به‌صورت خودگردان به کارش ادامه می‌دهد.</p>
</div></section>

<section><h2>همکاران</h2><div class="prose"><ul class="dots">
<li><strong>ایده و کانسپت:</strong> نیما افشارنادری و صوفیا عبداللهی</li>
<li><strong>سس‌های دورهٔ اول:</strong> صوفیا عبداللهی</li>
<li><strong>طراحی:</strong> موحد شکیبا و ابراهیم گرانپایه</li>
<li><strong>سرمایه‌گذار شعبهٔ نخست:</strong> مهدی محمدی</li>
<li><strong>راهنمایی:</strong> عیسی بهزادی، بنیان‌گذار باروک نوشهر</li>
</ul></div></section>
</div>"""

PENDAR = f"""<div class="wrap page">
{BACK}
<h1>پندار</h1>
{logos("../../", "pendar")}
<p class="meta">تهران، از ۱۳۷۹. بنیان‌گذار و سردبیر سایت</p>

<section><h2>سایت پندار (پندارنت)</h2><div class="prose">
<p>سایتی فرهنگی‌هنری دربارهٔ ادبیات، موسیقی، سینما و نمایش و هنرهای تجسمی، از سال‌های اول وب فارسی. در طرح «پندار ۸۳» بخش‌های زندگی و فناوری اطلاعات هم به آن اضافه شد و قرار شد هر مطلب بتواند عکس، صدا، فیلم و نظر خواننده داشته باشد.</p>
<p>گفت‌وگوی دویچه‌وله با من دربارهٔ پندار، ۱۳۸۶: <a href="https://x.com/nimania/status/1763472676708921766">«توقف فعالیت سایت فرهنگی پندار»</a>.</p>
</div></section>

<section><h2>سیر تحول و افتخارات</h2><div class="prose"><ul class="case-timeline">
<li><strong>۲ خرداد ۱۳۷۹</strong> راه‌اندازی رسمی پندارنت؛ ثبت دامنه در اردیبهشت همان سال، به روایت بنیان‌گذار.</li>
<li><strong>آبان ۱۳۷۹</strong> گزارش اختصاصی پیرامون درگذشت فریدون مشیری؛ سپس مصاحبه‌های فرهنگی.</li>
<li><strong>۱۳۸۱ تا ۱۳۸۳</strong> تأسیس مؤسسه و توسعهٔ سیستم مدیریت محتوای اختصاصی.</li>
<li><strong>۱۳۸۵</strong> پندارنت و ایستگاه به عنوان برندگان سومین دورهٔ ذره‌بین طلایی معرفی شدند؛ جایزهٔ ایران سئو (Iran SEO) با تمرکز بر دیده‌شدن در موتورهای جست‌وجو و معیارهای فنی سایت‌ها. گزارش هم‌زمان از پندار به‌عنوان رسانه‌ای با گزارش مستقل، پادکست و درگاه شخصی‌شونده یاد می‌کند.</li>
<li><strong>۱۳۸۹</strong> گزارش منتشرشده دربارهٔ سومین جشنوارهٔ وب فارسی، پندار را برگزیدهٔ حوزهٔ فرهنگی معرفی کرده است.</li>
</ul><p class="case-sources"><a href="https://emshabtv.blogspot.com/2006/09/pendarnet-istaghah.html">گزارش بهنام ناطقی، ۱۹ سپتامبر ۲۰۰۶</a> · <a href="https://www.sarkhat.com/fa/group/sthwuy/">بازنشر گفت‌وگو با بنیان‌گذار</a> · <a href="https://disna.blogfa.com/post/1608">گزارش جشنواره، ۱۳۸۹</a></p></div></section>
<section id="web-archive"><h2>آلبوم نسخه‌های آرشیوی پندارنت</h2><div class="prose"><p>نخستین ثبت آرشیو از ۲۷ مهر ۱۳۷۹ (۱۸ اکتبر ۲۰۰۰) است. نسخه‌های زیر بازپخش‌های واقعی و تاریخ‌دار Internet Archive هستند؛ روی هر عنوان کلیک کنید تا همان نسخهٔ ثبت‌شده را ببینید. در نسخه‌های اولیه ممکن است عکس‌ها یا بخش‌هایی از طراحی بارگذاری نشوند.</p><ul class="case-timeline">
<li><strong>۹ آذر ۱۳۸۰</strong><h3><a href="https://web.archive.org/web/20011130234749/http://pendar.net/" target="_blank" rel="noopener noreferrer">نخستین طراحی‌های پندارنت ↗</a></h3><p>نشان و منوی دوزبانه؛ بخشی از تصاویر در آرشیو باقی نمانده است.</p><small dir="ltr">2001-11-30 · Wayback Machine</small></li>
<li><strong>۶ فروردین ۱۳۸۱</strong><h3><a href="https://web.archive.org/web/20020326023611/http://pendar.net/" target="_blank" rel="noopener noreferrer">نسخهٔ ستون‌های فرهنگی ↗</a></h3><p>چیدمان چندستونه، نوار کناری کرم و نشان پندار.</p><small dir="ltr">2002-03-26 · Wayback Machine</small></li>
<li><strong>۲۸ تیر ۱۳۸۲</strong><h3><a href="https://web.archive.org/web/20030719100023/http://pendar.net/" target="_blank" rel="noopener noreferrer">نسخهٔ آبی ↗</a></h3><p>سربرگ آبی تیره و منوی ادبیات، موسیقی و سینما.</p><small dir="ltr">2003-07-19 · Wayback Machine</small></li>
<li><strong>۱۱ تیر ۱۳۸۳</strong><h3><a href="https://web.archive.org/web/20040701135636/http://pendar.net/" target="_blank" rel="noopener noreferrer">پندار ۸۳ ↗</a></h3><p>چیدمان تازهٔ چندستونه؛ برخی اجزای گرافیکی در آرشیو ناقص‌اند.</p><small dir="ltr">2004-07-01 · Wayback Machine</small></li>
<li><strong>۱۱ آبان ۱۳۸۴</strong><h3><a href="https://web.archive.org/web/20051102041043/http://www.pendar.net/" target="_blank" rel="noopener noreferrer">رسانهٔ چندرسانه‌ای ↗</a></h3><p>سربرگ و نشان اصلی، خبرنامه، RSS، افغانستان و بخش پادکست و انگلیسی.</p><small dir="ltr">2005-11-02 · Wayback Machine</small></li>
<li><strong>۲۳ خرداد ۱۳۸۵</strong><h3><a href="https://web.archive.org/web/20060613074239/http://pendar.net/" target="_blank" rel="noopener noreferrer">پادکست و RSS ↗</a></h3><p>یادداشت «لزوم وجود یک خبرخوان فارسی» با نام نیما افشارنادری در نسخهٔ آرشیوی.</p><small dir="ltr">2006-06-13 · Wayback Machine</small></li>
<li><strong>۷ بهمن ۱۳۸۵</strong><h3><a href="https://web.archive.org/web/20070127092337/http://www.pendar.net/" target="_blank" rel="noopener noreferrer">طراحی تازهٔ پندار ↗</a></h3><p>صفحهٔ نخست با چیدمان جدید، نشان پندار و تصویر طنز گل‌آقا.</p><small dir="ltr">2007-01-27 · Wayback Machine</small></li>
<li><strong>۱۳ بهمن ۱۳۸۷</strong><h3><a href="https://web.archive.org/web/20090201183349/http://pendar.net/" target="_blank" rel="noopener noreferrer">نسخهٔ پس از ۱۳۸۶ ↗</a></h3><p>ساختار سایت و پادکست قابل مشاهده است؛ تعدادی از تصاویر ناقص‌اند.</p><small dir="ltr">2009-02-01 · Wayback Machine</small></li>
<li><strong>۲۰ فروردین ۱۳۹۱</strong><h3><a href="https://web.archive.org/web/20120408174302/http://www.pendar.net/" target="_blank" rel="noopener noreferrer">پیشخوان و بادبادک ↗</a></h3><p>سربرگ آبی و معرفی پروژه‌های «پیشخوان کتاب» و «بادبادک».</p><small dir="ltr">2012-04-08 · Wayback Machine</small></li>
<li><strong>۱۹ مهر ۱۳۹۵</strong><h3><a href="https://web.archive.org/web/20161010022839/http://pendar.news/" target="_blank" rel="noopener noreferrer">گذار به پندار نیوز ↗</a></h3><p>دامنهٔ پندارنت در این تاریخ به pendar.news هدایت می‌شد؛ بازپخش ناقص است.</p><small dir="ltr">2016-10-10 · Wayback Machine</small></li>
<li><strong>۷ خرداد ۱۴۰۱</strong><h3><a href="https://web.archive.org/web/20220528112523/https://pendar.net/" target="_blank" rel="noopener noreferrer">نسخهٔ متأخر ↗</a></h3><p>عنوان‌ها در دسترس‌اند؛ تعدادی از تصاویر در بازپخش نمایش داده نمی‌شوند.</p><small dir="ltr">2022-05-28 · Wayback Machine</small></li>
</ul><p class="case-sources"><a href="https://web.archive.org/web/20000915000000*/pendar.net" target="_blank" rel="noopener noreferrer">تقویم کامل آرشیو پندارنت در Wayback Machine</a></p></div></section>

<section id="podcast"><h2>پادکست پندار</h2><div class="prose">
<p>از ۱۳۸۴، از نخستین پادکست‌های فارسی. تهیه‌کننده‌اش بودم. علاء محسنی در اپیزودهایی از نمایش‌های روی صحنهٔ تهران می‌گفت و یارعلی پورمقدم، نویسنده و صاحب کافه شوکا، داستان‌هایش را با صدای خودش می‌خواند.</p>
<p><a href="https://weblog.hamidreza.com/archives/theatre/3918.php">نوشتهٔ وبلاگ حمیدرضا دربارهٔ اپیزودهای تئاتر، شهریور ۱۳۸۴</a></p>
</div></section>

<section><h2>مؤسسهٔ فرهنگی هنری پندار</h2><div class="prose">
<p>مؤسسه از ۱۳۸۱ کار کرد و من مدیرش بودم. <a href="../../projects/pishkhan/">پیشخوان کتاب</a>، <a href="../../social-responsibility/unesco/">آموزش روزنامه‌نگاری در مدرسه</a> و <a href="../../social-responsibility/isar/">کمپین ایثار</a> از پروژه‌های آن بود.</p>
</div></section>

<section><h2>شب ادبیات افغانستان</h2><div class="prose">
{logos("../../", "bukhara")}
<p>بیست‌وهشتمین شب از شب‌های بخارا به مناسبت انتشار کتاب «فرهنگ داستان‌نویسی افغانستان» با همکاری مجلهٔ اینترنتی پندار و انتشارات شهاب برگزار شد؛ ۱۹ فروردین ۱۳۸۶، تالار بتهوون خانهٔ هنرمندان ایران. <a href="https://zamaaneh.com/literature/2007/04/post_232.html">گزارش رادیو زمانه از مراسم</a>.</p>
<figure class="historical-posters"><div><a href="../../assets/pendar-afghan-literature-poster.jpg"><img src="../../assets/pendar-afghan-literature-poster.jpg" alt="پوستر عمودی شب ادبیات افغانستان" width="203" height="244" loading="lazy" decoding="async"></a><a href="../../assets/pendar-afghan-literature-invitation.jpg"><img src="../../assets/pendar-afghan-literature-invitation.jpg" alt="دعوت‌نامهٔ شب ادبیات افغانستان، با عنوان فارسی و انگلیسی" width="406" height="236" loading="lazy" decoding="async"></a></div><figcaption>پوستر و دعوت‌نامهٔ تاریخی شب ادبیات افغانستان، ۱۳۸۶؛ از آرشیو نیما افشارنادری.</figcaption></figure>
</div></section>
</div>"""

GRAFFITI = f"""<div class="wrap page">
{BACK}
<h1>گرافیتی‌ها</h1>
{logos("../../", "graffiti")}
<p class="meta">تهران، ۱۳۸۵ و ۱۳۸۶. عکاسی</p>

<section><h2>عکس‌ها</h2><div class="prose">
<p>عکس‌هایم از نوشته‌ها و نقاشی‌های روی دیوارهای تهران: اسم‌ها، امضاها و صورت‌هایی که آدم‌ها با اسپری و ماژیک در شهر جا گذاشته بودند.</p>
<ul class="shots">
<li class="wide"><img src="../../assets/graffiti-eye.webp" alt="پیکری زرد و آبی که چشمی بزرگ در دست دارد، کنار نوشته‌ای سبز" width="1000" height="665" loading="lazy"></li>
<li><img src="../../assets/graffiti-elina.webp" alt="نام Elina با اسپری نارنجی روی دیوار بتنی" width="1000" height="750" loading="lazy"></li>
<li><img src="../../assets/graffiti-telesm.webp" alt="نوشته‌هایی با ماژیک و اسپری روی جعبهٔ فلزی کنار پیاده‌رو" width="1000" height="750" loading="lazy"></li>
<li class="wide"><img src="../../assets/graffiti-face.webp" alt="طرح سادهٔ صورتی عینکی با اسپری سیاه روی دیوار" width="1200" height="920" loading="lazy"></li>
<li><img src="../../assets/graffiti-nima.webp" alt="نام Nima با حروف سفید روی دیوار قرمز و آبی" width="750" height="1125" loading="lazy"></li>
<li><img src="../../assets/graffiti-amir.webp" alt="نام Amir با حروف قرمز و سیاه روی دیوار" width="750" height="1125" loading="lazy"></li>
<li class="wide"><img src="../../assets/graffiti-bulb.webp" alt="برچسب لامپی با دو چشم روی زمینهٔ نارنجی" width="750" height="500" loading="lazy"></li>
</ul>
</div></section>

<section><h2>نمایشگاه</h2><div class="prose">
<p>یکی از شرکت‌کنندگان نمایشگاه گروهی «گرافیتی ایرانی» در گالری مهروای تهران بودم. نمایشگاه ۲۶ مرداد ۱۳۸۶ افتتاح شد؛ مریم فخیمی، محسن رسول‌اف، کیوان حیدری و نیما افشارنادری از مشارکت‌کنندگان بودند. در اعلان آن زمان، نمایشگاه به‌عنوان نخستین نمایشگاه گرافیتی در ایران معرفی شده بود.</p>
<h3>اسناد تصویری نمایشگاه</h3><div class="historical-posters"><div><figure class="case-archive" style="margin:0;max-width:285px"><a href="../../assets/graffiti-exhibition-poster.jpg"><img src="../../assets/graffiti-exhibition-poster.jpg" alt="پوستر اصلی نمایشگاه گروهی عکس گرافیتی در گالری مهروا" width="285" height="214" loading="lazy" decoding="async"></a><figcaption>پوستر اصلی نمایشگاه گرافیتی، گالری مهروا، ۱۳۸۶.</figcaption></figure><figure class="case-archive" style="margin:0;max-width:285px"><a href="../../assets/graffiti-exhibited-nima.jpg"><img src="../../assets/graffiti-exhibited-nima.jpg" alt="عکس گرافیتی چهره‌ای با اشک آبی و لب قرمز، اثر نیما افشارنادری" width="285" height="404" loading="lazy" decoding="async"></a><figcaption>یکی از عکس‌های به‌نمایش‌درآمده؛ عکاس: نیما افشارنادری.</figcaption></figure><figure class="case-archive" style="margin:0;max-width:285px"><a href="../../assets/graffiti-gallery-mehran.jpg"><img src="../../assets/graffiti-gallery-mehran.jpg" alt="حاضران و آثار روی دیوارهای گالری مهروا در نمایشگاه گرافیتی" width="285" height="190" loading="lazy" decoding="async"></a><figcaption>نمای عمومی نمایشگاه در گالری مهروا؛ عکاس: مهران افشارنادری.</figcaption></figure></div></div>
<p class="case-sources"><a href="https://zamaaneh.com/radiocity/2007/08/post_234.html">گفت‌وگو و گزارش رادیو زمانه، ۱ شهریور ۱۳۸۶</a> · <a href="https://gerdbad.blogfa.com/post/184">اعلان نمایشگاه، ۲۴ مرداد ۱۳۸۶</a></p>
</div></section>
</div>"""

PISHKHAN = f"""<div class="wrap page">
{BACK}
<h1>پیشخوان کتاب</h1>
{logos("../../", "pishkhan", "pendar", "cheshmeh", "rasht-municipality", "maktab-tehran")}
<p class="meta">پروژه‌ای از پندار؛ دریافت جایزهٔ ترویج کتاب</p>

<section><h2>برنامهٔ ویدئویی</h2><div class="prose">
<p>از نخستین برنامه‌های مستقل فرهنگی یوتیوب که داخل ایران ساخته شد. هر قسمت سه کتاب تازه را با حضور نویسنده یا شاعرش معرفی می‌کرد. در ۱۳۹۰ با همکاری نشر چشمه منتشر می‌شد. برنامه را با <strong>مهران افشارنادری</strong> می‌ساختم. روایت‌های منتشرشدهٔ نویسندگان در تیر و مهر ۱۳۹۰، دو قسمت «خوان یازدهم» و «خوان هفدهم» را مستند می‌کنند.</p>
<p class="case-sources"><a href="https://raziehansari.blogfa.com/post/262">روایت راضیه انصاری از خوان یازدهم</a> · <a href="https://mankhabdideham.blogfa.com/category/11/دو-کام-حبس">روایت مریم منصوری از خوان هفدهم</a> · <a href="https://raahak.com/?page_id=218">معرفی پروژه در راهک</a></p>
</div></section>

<section><h2>همخوان</h2><div class="prose">
<p>شش هفته نشست کتاب‌خوانی گروهی در کافه‌کتاب‌های تهران، دربارهٔ کتاب‌های کارآفرینی، با همکاری کانون کارآفرینی ایران.</p>
<figure class="case-archive"><img src="../../assets/hamkhwan-archive.webp" alt="طرح آرشیوی همخوان، کافه‌کتاب استارتاپی با نشان پندار و کانون کارآفرینی ایران" width="800" height="154" loading="lazy"><figcaption>طرح آرشیوی اطلاع‌رسانی نشست‌های همخوان.</figcaption></figure>
<p>فعالیت رسانه‌ای جداگانهٔ #همخوان در ۱۳۹۴، با پرسش «آخرین کتابی که خواندید چیست؟»، در گزارش‌های ایران‌وایر با حضور رخشان بنی‌اعتماد و فاطمه معتمدآریا نیز ثبت شده است.</p>
<p class="case-sources"><a href="https://iranwire.com/fa/blogs/6474/">۲۸ اردیبهشت ۱۳۹۴</a> · <a href="https://iranwire.com/fa/blogs/6522/">۱۴ خرداد ۱۳۹۴</a></p>
</div></section>

<section><h2>مدیا و رسانه‌ها</h2><div class="prose">
<p class="meta">همکار بخش مدیا و رسانه‌ها: صوفیا عبداللهی</p>
<h3>صفحهٔ فیس‌بوک</h3>
<p>رسانه‌ای برای خبر و معرفی کتاب، گفت‌وگو و نظرسنجی از خواننده‌ها. در فرم معرفی فعالیت‌ها در سال ۱۳۹۴ حدود ۱۶۲ هزار دنبال‌کننده اعلام شده بود؛ این عدد خودگزارشی تاریخی است، نه آمار حسابرسی‌شده یا امروز.</p>
</div></section>

<section><h2>سه فروشگاه</h2><div class="prose">
<p>پیشخوان کتاب در سه شهر هم فروشگاه داشت. امروز هیچ‌کدام فعال نیستند.</p>
{MAP}
<ul class="shops">
<li><strong>رشت</strong> با همکاری شهرداری رشت</li>
<li><strong>تهران</strong> با همکاری مکتب تهران</li>
<li><strong>کرمان</strong> مستقل، با همکاری مجتبی عبداللهی</li>
</ul>
</div></section>

<section><h2>پنداربازار</h2><div class="prose">
{logos("../../", "pendarbazaar")}
<p>فروشگاه آنلاینی که در ۱۳۹۳ راه انداختم تا کتاب‌های فروشگاه‌های پیشخوان کتاب روی اینترنت هم فروخته شود. در معرفی سازمانی آن زمان، همکاری با بیش از ۲۵ ناشر گزارش شده است. <a href="https://ph.linkedin.com/company/pendar-bazaar">معرفی پنداربازار</a>.</p><p>پژوهش مرتبط: <a href="../../projects/reading-research/">ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی</a>.</p>
</div></section>
</div>"""

BADBADAK = f"""<div class="wrap page">
{BACK}<h1>بادبادک</h1>{logos("../../", "badbadak", "kalam-tv", "cinere")}
<p class="meta">از ۱۳۹۰؛ تولید و توسعهٔ رسانهٔ سبک زندگی</p>
<p class="intro">یک برنامهٔ ویدئویی برای جوانان، که بعدها به وب‌سایتی دربارهٔ فرهنگ و زندگی روزمره توسعه پیدا کرد.</p>
<section><h2>از ویدئو تا وب‌سایت</h2><div class="prose"><p>در سال ۱۳۹۰ برنامه را با مهران افشارنادری می‌ساختیم؛ مهرنوش گرگانی و مهران اجرا می‌کردند. موضوعات از پاتوق‌ها و کافه‌ها تا فیلم و رویدادهای روز بودند. کلام‌تی‌وی نخستین پلتفرم توزیع ویدئوهای بادبادک بود.</p><p><a href="https://www.facebook.com/badbadakmedia">صفحهٔ بادبادک در فیسبوک</a></p><p>در ادامه، وب‌سایت بادبادک با همکاری سینره، برند طبیعت زنده، فعالیت کرد. نمونهٔ زیر از صفحهٔ نخست در ۱۳ خرداد ۱۳۹۶ است؛ وب‌سایت اکنون فعال نیست.</p>
<figure class="case-archive"><a href="../../assets/badbadak-site-1396.png"><img src="../../assets/badbadak-site-1396.png" alt="صفحهٔ اول وب‌سایت بادبادک در ۱۳ خرداد ۱۳۹۶" width="1742" height="1520" loading="lazy"></a><figcaption>تصویر تاریخی سایت؛ برای دیدن جزئیات روی عکس کلیک کنید.</figcaption></figure></div></section>
<section><h2>تجربهٔ رسانه و برند</h2><div class="prose">{logos("../../", "tabiat-zendeh", "cinere", "zardband", "inlay")}<p>در دورهٔ همکاری با طبیعت زنده، مشاورهٔ شبکه‌های اجتماعی برای سینره، زردبند و این‌لی نیز انجام دادم. بادبادک نمونه‌ای از تجربهٔ ساخت رسانه، طراحی محتوا و همکاری با برند است.</p><p class="meta">مستندات: تصویر تاریخی سایت، نشان پروژه و سابقهٔ همکاری ثبت‌شده در آرشیو شخصی؛ ادعایی دربارهٔ میزان اثرگذاری تجاری یا فروش مطرح نشده است.</p></div></section></div>"""

ISAR = f"""<div class="wrap page">
<p class="meta"><a href="../../social-responsibility/">مسئولیت اجتماعی</a></p><h1>کمپین ایثار</h1>{logos("../../", "isar", "pendar", "tehran-municipality")}
<p class="meta">۱۳۹۳ و ۱۳۹۴؛ طراحی و اجرای رسانه‌ای با مؤسسهٔ پندار، در همکاری با شهرداری تهران</p>
<p class="intro">بازتعریف ایثار در زندگی روزمره: کنش‌های کوچک شهروندی، مراقبت از دیگران و مشارکت اجتماعی.</p>
<section><h2>طراحی و اجرا</h2><div class="prose"><p>محتوا با هدف شنیدن روایت مخاطبان و طرح پرسش‌های روزمره دربارهٔ معنای ایثار طراحی شد. متن، تصویر، لینک و بعدتر ویدئو در شبکه‌های اجتماعی آزموده شدند؛ واکنش‌ها، گفت‌وگوها و اصطلاحات مرتبط برای بهبود شیوهٔ روایت بررسی می‌شدند.</p><ul class="case-timeline"><li><strong>آذر ۱۳۹۳</strong> گزارش آغاز و پایش فعالیت‌های رسانه‌ای</li><li><strong>دی ۱۳۹۳</strong> ثبت روند انتشار و بررسی واکنش مخاطب در گزارش پروژه</li><li><strong>اسفند ۱۳۹۳ تا فروردین ۱۳۹۴</strong> افزودن قالب ویدئو و ادامهٔ مستندسازی</li></ul><p class="meta">منبع: گزارش‌های داخلی تاریخ‌دار آذر و دی ۱۳۹۳ و فروردین ۱۳۹۴ در آرشیو پروژه. این پرونده بر مبنای آن‌ها تهیه شده، نه ارزیابی مستقل اثر اجتماعی. اطلاعات خصوصی یا متن قراردادها منتشر نشده است.</p></div></section></div>"""

READING = f"""<div class="wrap page">
{BACK}<h1>ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی</h1>
<div class="publication-mark"><img src="../../assets/logos/iran-book-house.png" alt="نشان خانه کتاب" width="598" height="806" loading="lazy"><p class="meta">پژوهش: نیما افشارنادری؛ خانه کتاب، ۱۳۹۶</p></div>
<p class="intro">بررسی ظرفیت‌های رسانه‌های دیجیتال و شبکه‌های اجتماعی برای نشر، ترویج مطالعه و ارتباط میان کتاب، ناشر و خواننده.</p>
<div class="case-facts"><div><strong>۱۳۹۴</strong><span>نسخهٔ پژوهشی</span></div><div><strong>۱۳۹۶</strong><span>انتشار کتاب</span></div><div><strong>۹۲</strong><span>صفحه</span></div></div>
<section><h2>محورهای پژوهش</h2><div class="prose"><ul class="dots"><li>داده‌کاوی، نشر و چرخهٔ اقتصادی کتاب در بسترهای دیجیتال</li><li>تجربه‌های جهانی و تاریخ شبکه‌های اجتماعی فارسی</li><li>ترویج هدفمند و شناخت مخاطب</li><li>بازاریابی دیجیتال، شبکه‌های کتاب‌محور و Goodreads</li><li>پیشنهادهای اجرایی: جست‌وجو، رویداد آنلاین، ویدئو، خبرنامه و مدیریت موجودی</li></ul></div></section>
<section><h2>شناسنامه و مدارک</h2><div class="prose"><p>پژوهش اولیه در ۱۳۹۴ در چارچوب دفتر مطالعات فرهنگی و کتابخوانی و برنامه‌ریزی وزارت فرهنگ و ارشاد اسلامی تهیه شد. کتاب در ۱۸ مهر ۱۳۹۶ توسط خانه کتاب منتشر شده است؛ ویراستار مهدی حشمتی، زیر نظر علی‌اصغر سیدآبادی.</p><p dir="ltr">ISBN: 978-600-222-405-7</p><p class="case-sources"><a href="https://samanketab.roshdmag.ir/fa/news/2785/">خبر و معرفی کتاب</a> · <a href="https://www.bookdiplo.org/IR/authority-%D8%AA%D8%B1%D9%88%DB%8C%D8%AC%20%D9%85%D8%B7%D8%A7%D9%84%D8%B9%D9%87">رکورد کتاب‌شناختی</a></p><p><a href="../../projects/pishkhan/">پروژهٔ مرتبط: پیشخوان کتاب</a></p></div></section></div>"""

WEBSITES = f"""<div class="wrap page">
{BACK}
<h1>طراحی، راه‌اندازی و مدیریت وب‌سایت</h1>
<p class="intro">از وب‌سایت شخصی تا رسانهٔ خبری، فروشگاه آنلاین و سامانهٔ رویداد. تجربهٔ کار حرفه‌ای با وب از سال‌های نخست وب فارسی، و همراهی در چرخهٔ طراحی، راه‌اندازی و مدیریت محتوا.</p>
<div class="actions"><a class="btn dark" href="{TG}">گفت‌وگو دربارهٔ پروژهٔ شما</a></div>
<section><h2>خدمات</h2><div class="prose"><ul class="shops">
<li><strong>طراحی</strong> شناخت مخاطب و هدف، معماری اطلاعات، هویت بصری و تجربهٔ کاربری موبایل و دسکتاپ.</li>
<li><strong>راه‌اندازی</strong> پیاده‌سازی وب‌سایت، ساختار انتشار محتوا و امکانات موردنیاز، آماده‌سازی دامنه و انتشار.</li>
<li><strong>مدیریت و توسعه</strong> مدیریت محتوا و به‌روزرسانی، توسعهٔ تدریجی ساختار و بهبود دیده‌شدن در موتورهای جست‌وجو، متناسب با توافق پروژه.</li>
</ul></div></section>
<section><h2>نمونه‌کارهای منتخب</h2><div class="prose"><p>نقش من در اغلب این پروژه‌ها طراحی، راه‌اندازی و مدیریت وب‌سایت بوده است، با همکاری تیم‌های متفاوت در هر پروژه.</p>
<ul class="case-timeline">
<li><strong>۱۳۸۰</strong><h3>جمال رحمتی</h3><p>وب‌سایت شخصی.</p></li>
<li><strong>۱۳۸۱</strong><h3>اردشیر رستمی</h3><p>وب‌سایت شخصی.</p></li>
<li><strong>۱۳۸۲</strong><h3>خبرگزاری اقتصادی ایران</h3><p>وب‌سایت رسانهٔ خبری اقتصادی.</p></li>
<li><strong>۱۳۸۴</strong><h3>انتخاب ۹</h3><p>راه‌اندازی پرتال انتخاباتی.</p></li>
<li><strong>۱۳۸۵–۱۳۸۶</strong><h3><a href="../../projects/#asia">روزنامهٔ آسیا</a></h3>{logos("../../", "asia")}<p>راه‌اندازی و مدیریت نسخه‌های فارسی و انگلیسی.</p></li>
<li><strong>۱۳۹۳</strong><h3>هفتهٔ فناوری اطلاعات و ارتباطات پارسی‌زبانان</h3><p>وب‌سایت رویداد.</p></li>
<li><strong>۱۳۹۴</strong><h3>کتاب‌فروشی آنلاین آی‌چشمه</h3>{logos("../../", "cheshmeh")}<p>طراحی و راه‌اندازی فروشگاه آنلاین با نشر چشمه.</p></li>
<li><strong>۱۴۰۵</strong><h3><a href="https://kermancsr.ir/">سومین همایش و نمایشگاه ملی مسئولیت اجتماعی و حاکمیت شرکتی در صنایع و معادن</a></h3><p>طراحی، راه‌اندازی و مدیریت وب‌سایت رسمی رویداد؛ معرفی برنامه و برگزارکنندگان، سامانهٔ ثبت‌نام حضور، کارگاه و نمایشگاه و پیگیری متقاضیان. همچنین مدیر تولید محتوای همایش. <a href="../../projects/#kerman-csr">شرح فعالیت</a></p></li>
</ul></div></section>
<section><h2>دیگر نمونه‌کارهای وب</h2><div class="prose"><ul class="shops"><li><strong>وب‌سایت انتخاباتی مصطفی هاشمی‌طبا</strong> راه‌اندازی وب‌سایت مربوط به نامزدی ریاست‌جمهوری؛ نمونه‌ای از سابقهٔ حرفه‌ای راه‌اندازی وب‌سایت.</li></ul></div></section>
<section><h2>تجربهٔ مرتبط</h2><div class="prose"><p><a href="../../projects/pendar/">پندار</a> در سال ۱۳۸۵ برندهٔ جایزهٔ ذره‌بین طلایی، با تمرکز بر سئو و معیارهای فنی وب شد. <a href="https://emshabtv.blogspot.com/2006/09/pendarnet-istaghah.html">گزارش هم‌زمان</a>. همچنین در جشنواره‌های وبلاگ‌نویسی و وب و موبایل تجربهٔ داوری داشته‌ام.</p></div></section>
<section><h2>درخواست همکاری</h2><div class="prose"><p>برای شروع، نوع وب‌سایت، هدف اصلی، مخاطب و امکاناتی را که لازم دارید در پیام بفرستید. بر اساس نیاز پروژه، دامنهٔ کار و شیوهٔ همکاری را مشخص می‌کنیم.</p><div class="actions"><a class="btn dark" href="{TG}">ارسال درخواست در تلگرام</a></div></div></section>
</div>"""

VPAGE = f"""<div class="wrap page list" data-list>
<h1>ویدئوها</h1>
<p class="intro">ویدئوهای تازهٔ کانال یوتیوبم، بر اساس برنامه. <a href="{YT}/videos">آرشیو کامل در یوتیوب</a></p>
{filters([(p["key"], p["name"]) for p in VCFG["programs"] if any(v["program"] == p["key"] for v in VIDEOS)] + ([("other", "دیگر ویدئوها")] if any(not v["program"] for v in VIDEOS) else []), "برنامه‌ها")}
{"".join(f'<p class="about" data-about="{p["key"]}" hidden>{p["about"]}</p>' for p in VCFG["programs"] if p["about"])}
<ul class="vgrid">{"".join(vcard(v, "../", "h2") for v in VIDEOS)}</ul>
</div>"""

WPAGE = f"""<div class="wrap page list" data-list>
<h1>نوشته‌ها</h1>
<p class="intro">یادداشت‌های مطبوعاتی، نکته‌ها، نقد رستوران و کافه از سال‌های اولیهٔ وب فارسی تا امروز، و متن‌های جان کلام و جان ماجرا.</p>
<section><h2>آرشیو رسانه و فناوری</h2><div class="prose"><ul class="shops">
<li><strong>گوشه و کنار</strong> ماهنامهٔ دنیای کامپیوتر و ارتباطات، شمارهٔ ۲۵، شهریور ۱۳۸۳، صفحهٔ ۷۰. <a href="https://www.magiran.com/volume/9242">فهرست شماره</a>.</li>
<li><strong>سایت‌نامه</strong> بررسی وب‌سایت‌ها در روزنامهٔ اعتماد؛ نمونهٔ تابناک در شمارهٔ ۲۶۱۴، ۲۳ بهمن ۱۳۹۱، صفحهٔ ۹. <a href="https://www.magiran.com/newspapertoc/24739">فهرست شماره</a>.</li>
<li><strong>زبان‌های محلی و رقابت پلتفرم‌ها</strong> مقالهٔ انگلیسی دربارهٔ زبان فارسی در اینترنت، ۲۰ دسامبر ۲۰۲۳. <a href="https://nimania.medium.com/cage-fighting-soaring-for-the-local-languages-cda2ef5011d6" lang="en" dir="ltr">The Cage Fighting, Soaring for the Local Languages</a>.</li>
</ul><p><a href="https://nimania.medium.com/">سایر نوشته‌های انگلیسی در Medium</a></p></div></section>
<p class="series"><strong>مجموعه‌ها:</strong> <a href="{N}/jan-kalam/">جان کلام</a> <a href="{N}/jan-e-majara/">جان ماجرا</a> <a href="{N}/noktehaye-nima/">نکته‌های نیما</a> <a href="{N}/media/">آرشیو آثار</a></p>
{filters([k for k in KINDS if any(w["kind"] == k[0] for w in WRITING)], "دسته‌ها")}
<ul class="wlist">{"".join(wcard(w, "h2") for w in WRITING)}</ul>
</div>"""

SOCIAL = f"""<div class="wrap page">
<h1>مسئولیت اجتماعی</h1>
<p class="intro">پروژه‌هایی که در آن‌ها رسانه وسیلهٔ آموزش و مشارکت بوده است.</p>

<section id="kerman-csr"><h2>همایش ملی مسئولیت اجتماعی و حاکمیت شرکتی کرمان</h2><div class="prose">
<p class="meta">۱۴۰۵. مدیر تولید محتوا</p>
<p>همکاری در سومین دورهٔ همایش و نمایشگاه ملی صنایع و معادن، با تمرکز بر تولید محتوا و توسعهٔ زیرساخت اطلاع‌رسانی و ثبت‌نام رویداد.</p>
<p><a href="../projects/#kerman-csr">شرح فعالیت</a> · <a href="https://kermancsr.ir/">وب‌سایت رسمی</a></p>
</div></section>

<section id="school"><h2><a href="../social-responsibility/unesco/">همکاری با یونسکو</a></h2><div class="prose">
{logos("../", "unesco", "pendar")}
<p class="meta">تهران، بهمن ۱۳۸۸. مدیر پروژه</p>
<p>۶۰ دانش‌آموز از ۱۲ مدرسهٔ دخترانه و پسرانه در سه هفته یاد گرفتند خبر و گزارش بنویسند، مصاحبه کنند و روزنامه‌دیواری خودشان را دربیاورند.</p>
<p><a href="../social-responsibility/unesco/">شرح کارگاه‌ها، گزارش و کتابچه</a></p>
</div></section>

<section id="isar"><h2><a href="../social-responsibility/isar/">کمپین ایثار</a></h2><div class="prose">
{logos("../", "isar", "pendar", "tehran-municipality")}
<p class="meta">۱۳۹۳ و ۱۳۹۴. طراحی و اجرا</p>
<p>کمپینی آنلاین که ایثار را در کارهای کوچک و روزمره نشان می‌داد: ترمز کردن برای عابر، یا یک دقیقه وقت گذاشتن برای کمک به کسی.</p>
<p>وب‌سایت و صفحه‌های کمپین را راه انداختیم و با متن، عکس و ویدئو سراغ مخاطب رفتیم. از مردم می‌پرسیدیم ایثار برایشان چه معنایی دارد و واکنششان به هر قالب را می‌سنجیدیم.</p>
<p>اجرا با مؤسسهٔ پندار بود، با همکاری شهرداری تهران.</p><p><a href="../social-responsibility/isar/">شرح پروژه و روند مستندشده</a></p>
</div></section>

<section id="reading"><h2>ترویج کتاب‌خوانی</h2><div class="prose">
<h3><a href="../projects/pishkhan/">پیشخوان کتاب</a></h3>
<p>رسانه و جمعی آنلاین برای کتاب‌خوان‌های ایرانی: خبر و ویدئوی کتاب، گفت‌وگو و نظرسنجی از خواننده‌ها.</p>
<h3>همخوان</h3>
<p>شش هفته نشست کتاب‌خوانی گروهی در کافه‌کتاب‌های تهران، دربارهٔ کتاب‌های کارآفرینی.</p>
<h3>پژوهش</h3>
<p><a href="../projects/reading-research/">«ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی»</a>، که خانه کتاب در ۱۳۹۶ منتشر کرد.</p>
</div></section>
</div>"""

UNESCO = f"""<div class="wrap page">
<p class="meta"><a href="../../social-responsibility/">مسئولیت اجتماعی</a></p>
<h1>همکاری با یونسکو</h1>
{logos("../../", "unesco", "pendar")}
<p class="meta">تهران، بهمن ۱۳۸۸. مدیر پروژه</p>
<p class="intro">آموزش روزنامه‌نگاری در ۱۲ مدرسهٔ دخترانه و پسرانه، از دبستان تا دبیرستان.</p>
<div class="case-facts" aria-label="خلاصه پروژه"><div><strong>۱۲</strong><span>مدرسه</span></div><div><strong>۶۰</strong><span>دانش‌آموز</span></div><div><strong>۳</strong><span>هفته</span></div><div><strong>۴۲+</strong><span>ساعت حضور کارشناسان</span></div></div>
<figure class="case-archive"><a href="../../assets/unesco-workshop-archive.webp"><img src="../../assets/unesco-workshop-archive.webp" alt="کتابچه‌های فارسی و انگلیسی و لوح‌های فشردهٔ طرح روزنامه‌دیواری" width="1053" height="1100" loading="lazy"></a><figcaption>کتابچه‌ها و لوح‌های فشردهٔ طرح، ۱۰ مارس ۲۰۱۰؛ برش از عکس آرشیوی نیما افشارنادری.</figcaption></figure>

<section><h2>پروژه</h2><div class="prose">
<p>از هر مدرسه گروهی پنج‌نفره در کارگاه بود؛ روی هم ۶۰ دانش‌آموز. در سه هفته یاد گرفتند خبر و گزارش بنویسند، مصاحبه کنند و روزنامه‌دیواری خودشان را دربیاورند.</p>
<p>طراحی و اجرا با مؤسسهٔ پندار بود، با پشتیبانی دفتر منطقه‌ای یونسکو در ایران و همکاری آموزش و پرورش. یونسکو دوربین و ضبط صوت خبرنگاری در اختیار مدرسه‌ها گذاشت. برای رابطان مدرسه‌ها هم راهنمای کارگاه تهیه کردیم و یک جلسهٔ آموزشی چهارساعته گذاشتیم.</p>
</div></section>

<section><h2>مسیر اجرا</h2><div class="prose"><ul class="case-timeline">
<li><strong>مهر ۱۳۸۷</strong> طراحی و ارائهٔ طرح به یونسکو</li>
<li><strong>۱۲ ژانویه ۲۰۱۰</strong> توافق برای اجرای طرح</li>
<li><strong>۱۹ ژانویه</strong> آموزش چهارساعتهٔ رابطان مدرسه‌ها</li>
<li><strong>۲۳ ژانویه</strong> آغاز کلاس‌ها در پنج دبستان، یک راهنمایی و شش دبیرستان؛ شامل شش مدرسهٔ دخترانه و شش پسرانه</li>
<li><strong>۲۰ فوریه</strong> تحویل ۱۲ روزنامه‌دیواری</li>
<li><strong>مارس ۲۰۱۰</strong> تنظیم گزارش و مستندسازی</li></ul></div></section>
<section><h2>چهار جلسه</h2><div class="prose">
<ul class="shops">
<li><strong>جلسهٔ اول</strong> خبر، گزارش و مصاحبه؛ اخلاق روزنامه‌نگاری و انصاف؛ انتخاب سوژه</li>
<li><strong>جلسهٔ دوم</strong> خواندن و نقد گزارش‌ها؛ انتخاب نام و لوگوی روزنامه</li>
<li><strong>جلسهٔ سوم</strong> اصلاح گزارش‌ها تا متن آمادهٔ انتشار</li>
<li><strong>جلسهٔ چهارم</strong> شورای تیتر؛ انتخاب مطلب اول و چیدن صفحه</li>
</ul>
</div></section>

<section><h2>نتیجه</h2><div class="prose">
<p>گروه‌های دانش‌آموزی خودشان موضوع‌های واقعی مدرسه، نام و نشان نشریه، خبرها و تیترها را انتخاب می‌کردند؛ مربی نقش تسهیل‌گر داشت. جلسات دبستان ۶۰ و دیگر دوره‌ها ۹۰ دقیقه بود.</p>
<p>کارگاه‌ها با ۱۲ روزنامه‌دیواری تمام شد، از هر مدرسه یکی. مربیان پندار بیش از ۴۲ ساعت در مدرسه‌ها بودند.</p>
<p>گزارش پایانی، مشکل‌ها را هم ثبت کرده است: چهار ساعت آموزش برای رابطان کم بود و پیشنهاد شد برای رابطان چهار تا شش جلسه و برای دانش‌آموزان شش تا ده جلسه در نظر گرفته شود؛ همچنین انتخاب دانش‌آموزان شفاف‌تر و کار عملی پررنگ‌تر شود.</p>
</div></section>

<section><h2>مدارک</h2><div class="prose">
<ul class="shops">
<li><a href="../../social-responsibility/report-2010/">متن کامل گزارش پروژه، مارس ۲۰۱۰</a></li>
<li><a href="../../assets/docs/wall-newspaper-report-2010.pdf">نسخهٔ PDF گزارش</a></li>
<li><a href="../../assets/docs/wall-newspaper-guide-1388.pdf">کتابچهٔ راهنمای کارگاه، PDF، ۲۴ صفحه</a></li>
</ul>
<p class="meta">مدیر پروژه: نیما افشارنادری؛ پشتیبان طرح: دفتر منطقه‌ای یونسکو در ایران؛ تهیه‌شده در مؤسسهٔ فرهنگی هنری پندار. کتابچه: نوشتهٔ ولی‌الله خلیلی. اجرای پروژه: بهناز جلالی‌پور و مهران افشارنادری. ترجمه: فاطمه ضرابی و سحر اکبریان. گرافیک: زهرا رشید.</p>
</div></section>
</div>"""

REPORT = f"""<div class="wrap page">
<p class="meta"><a href="../../social-responsibility/unesco/">همکاری با یونسکو</a></p>
<h1>گزارش کارگاه روزنامه‌دیواری</h1>
<p class="intro">گزارش مؤسسهٔ پندار از پروژهٔ آزمایشی سال ۱۳۸۸، با همان متن اصلی. <a href="../../assets/docs/wall-newspaper-report-2010.pdf">دریافت PDF</a></p>
{(ROOT / "report-2010.html").read_text("utf-8")}
</div>"""

PJ = "https://nimania.github.io/payamejadval/"
RESULT = f"""<div class="result" hidden>
<label class="label" for="ID">متن آماده است</label>
<textarea id="ID" rows="7" readonly></textarea>
<div class="actions"><button type="button" class="btn dark" data-copy>کپی متن</button><a class="btn" href="{TG}" target="_blank" rel="noopener">باز کردن تلگرام</a></div>
<p class="hint" role="status"></p>
</div>"""


def opts(name, items, kind="checkbox"):
    return "".join(f'<label class="opt"><input type="{kind}" name="{name}" value="{v}"><span>{v}</span></label>' for v in items)


across = ["نجیبِ چهارنعل", "قفل بی آن باز نمی‌شود", "درخشان", "سرباز و وزیرِ شطرنج", "نیمهٔ روشن شبانه‌روز"]
down = ["خرما به زبان عربی", "پیچیده در سکنجبین", "رشته‌کوهی که دماوند دارد", "رنگ خانه‌های بستهٔ همین جدول", "تن"]
clue = lambda items: "".join(f"<li>{'۱۲۳۴۵'[i]}. {c}</li>" for i, c in enumerate(items))

JADVAL = f"""<div class="wrap page">
<h1>جدول و سرگرمی</h1>
<p class="intro">جدول کلمات متقاطع، سودوکو و سرگرمی فارسی طراحی می‌کنم؛ برای روزنامه و مجله، و برای کسب‌وکاری که می‌خواهد مشتری‌اش چند دقیقه سرگرم شود.</p>
<div class="actions"><a class="btn dark" href="#order">سفارش جدول</a><a class="btn line" href="#play">حل جدول</a></div>

<section id="work"><h2>نمونه‌کارها</h2><div class="prose">
{logos("../", "payam-ma")}
<h3>جدول روزانهٔ پیام ما</h3>
<p>شنبه تا چهارشنبه در روزنامهٔ پیام ما، با چاشنی محیط زیست و توسعهٔ پایدار. پاسخ‌نامه در شمارهٔ بعد چاپ می‌شود.</p>
<p><a href="https://payamema.ir/%d8%ac%d8%af%d9%88%d9%84-%d8%a7%d9%85%d8%b1%d9%88%d8%b2/">جدول امروز</a>، <a href="https://payamema.ir/jadval/">آرشیو جدول‌ها</a></p>
</div></section>

<section id="play"><h2>حل جدول</h2><div class="prose">
<h3>جدول کوچک</h3>
<div class="mini" data-mini="##اسب|#کلید|تابان|مهره#|روز##">
<div class="mini-wrap">
<div><div class="mini-grid" role="group" aria-label="جدول پنج در پنج"></div>
<div class="actions"><button type="button" class="btn dark" data-check>بررسی</button><button type="button" class="btn line" data-show>پاسخ</button><button type="button" class="btn line" data-clear>پاک کردن</button></div>
<p role="status"></p></div>
<div><h3>افقی</h3><ul class="clues">{clue(across)}</ul><h3>عمودی</h3><ul class="clues">{clue(down)}</ul></div>
</div>
<noscript><p>برای حل آنلاین، جاوااسکریپت مرورگر باید روشن باشد.</p></noscript>
</div>
<h3>بازی‌های بیشتر</h3>
<ul class="shops">
<li><a href="{PJ}?type=sudoku">سودوکوی روزانه در سه سطح</a></li>
<li><a href="{PJ}kalamechin.html">کلمه‌چین</a></li>
<li><a href="{PJ}kids.html">جدول کودک</a></li>
<li><a href="{PJ}">همهٔ بازی‌ها در سایت پیام جدول</a></li>
</ul>
</div></section>

<section id="types"><h2>انواع جدول</h2><div class="prose">
<ul class="dots">
<li><strong>متقاطع:</strong> از ۵ در ۵ تا ۱۵ در ۱۵، با موضوع دلخواه.</li>
<li><strong>شرح در متن:</strong> سؤال‌ها داخل خانه‌های جدول‌اند.</li>
<li><strong>سودوکو:</strong> ۶ در ۶ و ۹ در ۹.</li>
<li><strong>ابجد و آشفته:</strong> برای مجله و ویژه‌نامه.</li>
<li><strong>جدول کودک:</strong> با واژه‌های ساده.</li>
</ul>
<ul class="shots"><li><img src="../assets/jadval-sudoku.webp" alt="نمونهٔ سودوکوی شش در شش با لوگوی پیام جدول" width="900" height="1125" loading="lazy"></li></ul>
</div></section>

<section id="offers"><h2>برای کسب‌وکارها</h2><div class="prose">
<ul class="offers">
<li><h3>رستوران و کافه</h3><p>جدول روی زیربشقابی یا پشت منو، با واژه‌های غذا، قهوه و خود شما.</p></li>
<li><h3>روزنامه، مجله و سایت</h3><p>جدول روزانه، هفتگی یا ماهانه با پاسخ‌نامه؛ برای چاپ یا حل آنلاین.</p></li>
<li><h3>برند و سازمان</h3><p>جدول اختصاصی برای تقویم، بسته‌بندی، مناسبت یا نشریهٔ داخلی.</p></li>
<li><h3>همایش و آموزش</h3><p>جدول با واژه‌ها و مفهوم‌های همان موضوع.</p></li>
<li><h3>شبکه‌های اجتماعی</h3><p>جدول کوچک و سودوکو در قالب تصویر آمادهٔ انتشار.</p></li>
</ul>
</div></section>

<section id="order"><h2>سفارش جدول</h2><div class="prose">
<p>این چند مورد را پر کنید و در تلگرام برایم بفرستید. قیمت و زمان تحویل را بعد از دیدن سفارش می‌گویم.</p>
<form class="form" data-telegram data-title="سفارش جدول">
<div class="field"><label class="label" for="o-who">نام و کسب‌وکار</label><input id="o-who" type="text" name="نام و کسب‌وکار" required></div>
<div class="field"><label class="label" for="o-type">نوع جدول</label><select id="o-type" name="نوع جدول"><option>متقاطع</option><option>شرح در متن</option><option>سودوکو</option><option>ابجد</option><option>آشفته</option><option>جدول کودک</option><option>هنوز نمی‌دانم</option></select></div>
<div class="field"><label class="label" for="o-topic">موضوع <span class="hint">اختیاری</span></label><input id="o-topic" type="text" name="موضوع"></div>
<div class="field"><label class="label" for="o-count">تعداد یا دورهٔ انتشار</label><input id="o-count" type="text" name="تعداد" required></div>
<fieldset><legend>کجا استفاده می‌شود؟</legend>{opts("کاربرد", ["چاپ", "سایت", "شبکه‌های اجتماعی"])}</fieldset>
<div class="field"><label class="label" for="o-when">تا چه تاریخی لازم دارید؟ <span class="hint">اختیاری</span></label><input id="o-when" type="text" name="زمان"></div>
<div class="actions"><button class="btn dark">آماده کردن متن سفارش</button></div>
{RESULT.replace("ID", "o-out")}
</form>
</div></section>
</div>"""

# نشانی /exec از signup/README.md؛ خالی یعنی فرم متن آماده برای تلگرام می‌دهد
SIGNUP = "https://script.google.com/macros/s/AKfycby7V4o7kg7T1_K0flr2cadC7QPycaI6xmIyyL4mpii_DNSIEd01V3XAV8rnB1sgZeGd/exec"
WHO = ["رستوران یا کافه دارم", "در صنعت غذا کار می‌کنم", "می‌خواهم رستوران یا کافه راه بیندازم", "آشپزی را دوست دارم", "ویدئوها و نوشته‌هایتان را دنبال می‌کنم"]
TOPICS = [
    ("رستوران و صنعت غذا", ["راه‌اندازی و مدیریت رستوران", "منو و قیمت‌گذاری", "بازاریابی و شبکه‌های اجتماعی رستوران", "آشپزی و دستور غذا"]),
    ("رفتار و رسانه", ["اقتصاد رفتاری و تصمیم‌گیری", "تحلیل خبر و رسانه", "جان کلام و کتاب"]),
    ("هنر و سرگرمی", ["عکاسی", "نقاشی و روایت‌های شخصی", "جدول و معما"]),
]
topics = "".join(f'<div class="group"><p class="label">{g}</p>{opts("موضوع‌ها", items)}</div>' for g, items in TOPICS)
SOCIALS = [("instagram", "اینستاگرام"), ("telegram", "تلگرام"), ("x", "ایکس (توییتر)"), ("youtube", "یوتیوب"), ("facebook", "فیسبوک"), ("linkedin", "لینکدین"), ("site", "وب‌سایت یا صفحهٔ دیگر")]
# هر دو فهرست از assets/iran-cities.json (برگرفته از بستهٔ iran-cities-json، مجوز MIT)
PROVINCES = "".join(f"<option>{p}</option>" for p in json.loads((ROOT / "assets/iran-cities.json").read_text("utf-8")))
socials = "".join(f'<div class="field"><label class="label" for="n-{k}">{t}</label><input id="n-{k}" type="text" name="{t}" data-key="{k}" data-social dir="ltr" autocapitalize="off" spellcheck="false" maxlength="200"></div>' for k, t in SOCIALS)
PRIVACY = ("<p>اطلاعاتتان در فهرستی خصوصی در حساب گوگل من ثبت می‌شود و روی سایت نمی‌آید.</p>" if SIGNUP else
           "<p>این صفحه چیزی را ذخیره نمی‌کند. متن درخواست در مرورگر خودتان ساخته می‌شود و خودتان آن را در تلگرام برای من می‌فرستید.</p>")

NAMEH = f"""<div class="wrap page">
<h1>نامه</h1>
<p class="intro">بگویید به چه چیزهایی علاقه دارید تا بعداً دربارهٔ همان‌ها برایتان بنویسم: از رستوران‌داری و آشپزی تا عکاسی و اقتصاد رفتاری.</p>
<div class="actions"><a class="btn dark" href="#join">عضو می‌شوم</a></div>

<section id="join"><h2>عضویت</h2><div class="prose">
<p>فعلاً نامه‌ای نمی‌فرستم. علاقه‌مندی‌ها و نشانی‌تان را بگذارید تا هر وقت شروع کردم، برایتان بفرستم.</p>
<form class="form" data-telegram data-endpoint="{SIGNUP}" data-title="می‌خواهم نامه بگیرم">
<fieldset><legend>کدام دربارهٔ شما درست است؟ <span class="hint">اختیاری</span></legend>
{opts("دربارهٔ من", WHO)}</fieldset>
<fieldset data-min-one><legend>دربارهٔ چه چیزهایی برایتان بفرستم؟</legend>
<div class="groups">{topics}</div>
<p class="err" role="alert"></p></fieldset>
<div class="field"><label class="label" for="n-other">موضوع دیگری در نظر دارید؟ <span class="hint">اختیاری</span></label><input id="n-other" type="text" name="موضوع دیگر" data-key="other_topic" maxlength="200"></div>
<div class="field"><label class="label" for="n-mail">ایمیل</label><input id="n-mail" type="email" name="ایمیل" data-key="email" dir="ltr" autocomplete="email" maxlength="254" required></div>
<div class="field"><label class="label" for="n-name">نام و نام خانوادگی <span class="hint" data-optional>اختیاری</span></label><input id="n-name" type="text" name="نام" data-key="name" autocomplete="name" maxlength="100"></div>
<fieldset><legend>صفحه‌های شما در شبکه‌های اجتماعی <span class="hint">همه اختیاری</span></legend>
<p class="hint">نام کاربری یا لینک صفحه را بنویسید.</p>
<div class="pair">{socials}</div></fieldset>
<fieldset><legend>نامهٔ کاغذی</legend>
<label class="opt"><input type="checkbox" name="نامهٔ کاغذی" value="بله" data-key="paper" data-paper><span>اگر روزی نامهٔ کاغذی فرستادید، برای من هم بفرستید.</span></label>
<p class="hint">قولش را نمی‌دهم، اما شاید یک روز پستچی نامه‌ای از من برایتان بیاورد.</p>
<div class="postal" data-paper-fields hidden><div class="pair">
<div class="field"><label class="label" for="n-prov">استان</label><select id="n-prov" name="استان" data-key="province" data-need><option value="">انتخاب کنید</option>{PROVINCES}<option>خارج از ایران</option></select></div>
<div class="field" data-city-list><label class="label" for="n-city">شهر</label><select id="n-city" name="شهر" data-need disabled><option value="">اول استان را انتخاب کنید</option></select></div>
<div class="field" data-city-text hidden><label class="label" for="n-city2">نام شهر</label><input id="n-city2" type="text" name="نام شهر" data-need autocomplete="off" maxlength="80"></div>
</div>
<div class="field"><label class="label" for="n-addr">بقیهٔ نشانی</label><textarea id="n-addr" name="نشانی" data-key="street" data-need rows="3" autocomplete="street-address" maxlength="300" aria-describedby="n-addr-h"></textarea><p class="hint" id="n-addr-h">خیابان، کوچه، پلاک و واحد</p></div>
<div class="pair">
<div class="field"><label class="label" for="n-zip">کد پستی <span class="hint">اختیاری</span></label><input id="n-zip" type="text" name="کد پستی" data-key="postal_code" dir="ltr" inputmode="numeric" autocomplete="postal-code" maxlength="20"></div>
<div class="field"><label class="label" for="n-tel">شمارهٔ تلفن <span class="hint">اختیاری، برای پستچی</span></label><input id="n-tel" type="tel" name="تلفن" data-key="phone" dir="ltr" autocomplete="tel" maxlength="30"></div>
</div></div></fieldset>
<label class="opt"><input type="checkbox" name="رضایت" value="بله" data-key="consent" required><span>موافقم نامه و اطلاعات مربوط به این موضوع‌ها برایم فرستاده شود.</span></label>
<div class="trap" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div>
<div class="actions"><button class="btn dark">{"عضو می‌شوم" if SIGNUP else "آماده کردن درخواست"}</button></div>
<p class="done" role="status"></p>
{RESULT.replace("ID", "n-out")}
</form>
</div></section>

<section id="what"><h2>نامه چیست؟</h2><div class="prose">
<p>نوشته‌ای است از من به شما، نه از یک رسانه به مخاطبانش. چیزی را می‌نویسم که در ویدئو جا نمی‌شود، همراه با اطلاعات و تجربه‌هایی از موضوع‌هایی که انتخاب کرده‌اید.</p>
<h3>چه فرقی با خبرنامه دارد؟</h3>
<ul class="dots">
<li>خبرنامه خبر کارهای تازه را می‌دهد. نامه خودش نوشته‌ای تازه است.</li>
<li>خبرنامه برای همه یکی است. محتوای نامه به انتخاب شما بستگی دارد.</li>
<li>خبرنامه یک‌طرفه است. به نامه می‌شود جواب داد.</li>
</ul>
</div></section>

<section id="privacy"><h2>اطلاعات شما</h2><div class="prose">
{PRIVACY}
<p>فقط برای فرستادن نامه از آن استفاده می‌کنم و به کسی نمی‌دهم. هر وقت نخواستید، در <a href="{TG}">تلگرام</a> بنویسید تا پاکش کنم.</p>
</div></section>
</div>"""

person = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": {
    "@type": "Person", "name": "نیما افشارنادری", "alternateName": "Nima Afshar Naderi", "jobTitle": ROLE,
    "url": ORIGIN + "/", "image": ORIGIN + "/assets/portrait.webp",
    "sameAs": [YT, "https://www.instagram.com/nima.afsharnaderi", "https://x.com/nimania", "https://t.me/thenimaafsharnaderi", "https://shows.acast.com/audio-novel", N + "/"]}}

T = f"نیما افشارنادری | {ROLE}"
(ROOT / "index.html").write_text(shell("", T, "سایت شخصی نیما افشارنادری: ویدئوها، نوشته‌ها، کتاب‌ها، پروژه‌ها، جدول و مشاورهٔ نیما داینر.", HOME, schema=person), "utf-8")
(ROOT / "about").mkdir(exist_ok=True)
(ROOT / "about/index.html").write_text(shell("about/", "دربارهٔ نیما افشارنادری", "نیما افشارنادری کیست، امروز چه می‌کند و پیش از این چه کرده است.", ABOUT, up="../"), "utf-8")
(ROOT / "projects").mkdir(exist_ok=True)
(ROOT / "projects/index.html").write_text(shell("projects/", "پروژه‌ها | نیما افشارنادری", "پروژه‌های نیما افشارنادری: هات‌داگ رترو، مشکی مدیا، پندار، پیشخوان کتاب، بادبادک، مستندسازی، نقاشی و عکس گرافیتی.", PROJECTS, up="../"), "utf-8")
(ROOT / "social-responsibility").mkdir(exist_ok=True)
(ROOT / "social-responsibility/index.html").write_text(shell("social-responsibility/", "مسئولیت اجتماعی | نیما افشارنادری", "پروژه‌های اجتماعی نیما افشارنادری: همکاری با یونسکو در آموزش روزنامه‌نگاری، کمپین ایثار و ترویج کتاب‌خوانی.", SOCIAL, up="../"), "utf-8")
(ROOT / "social-responsibility/report-2010").mkdir(exist_ok=True)
(ROOT / "social-responsibility/report-2010/index.html").write_text(shell("social-responsibility/report-2010/", "گزارش کارگاه روزنامه‌دیواری، ۱۳۸۸ | نیما افشارنادری", "متن کامل گزارش پروژهٔ آموزش روزنامه‌نگاری در ۱۲ مدرسهٔ تهران، با همکاری یونسکو، مارس ۲۰۱۰.", REPORT, up="../../"), "utf-8")
(ROOT / "jadval").mkdir(exist_ok=True)
(ROOT / "jadval/index.html").write_text(shell("jadval/", "جدول و سرگرمی؛ نمونه و سفارش | نیما افشارنادری", "طراحی جدول کلمات متقاطع، سودوکو و سرگرمی فارسی برای روزنامه، رستوران، کافه و سازمان؛ نمونه‌کار، حل آنلاین و سفارش.", JADVAL, up="../"), "utf-8")
(ROOT / "nameh").mkdir(exist_ok=True)
(ROOT / "nameh/index.html").write_text(shell("nameh/", "نامه | نیما افشارنادری", "عضویت در نامه‌های نیما افشارنادری دربارهٔ رستوران‌داری، صنعت غذا، آشپزی، عکاسی، اقتصاد رفتاری و کتاب.", NAMEH, up="../"), "utf-8")
for path, title, desc, body in [
    ("videos/", "ویدئوها | نیما افشارنادری", "ویدئوهای تازهٔ نیما افشارنادری بر اساس برنامه: برآیند، جان کلام، جان ماجرا، کارنامه، دماسنج و نکته‌های نیما.", VPAGE),
    ("ketab/", "کتاب‌ها | نیما افشارنادری", "کتاب‌های نیما افشارنادری: آدم‌های معمولی ایران، ترجمهٔ عکس ناب، پژوهش ترویج کتابخوانی و کتاب‌های رستوران‌داری.", KETAB),
    ("writing/", "نوشته‌ها | نیما افشارنادری", "یادداشت‌های مطبوعاتی، نکته‌ها، نقد رستوران و کافه و متن‌های جان کلام و جان ماجرا، نوشتهٔ نیما افشارنادری.", WPAGE),
    ("projects/retro/", "هات‌داگ رترو؛ از ایده تا اجرا | نیما افشارنادری", "داستان ساخت هات‌داگ رترو، رستورانی ۱۶ صندلی در نوشهر: کانسپت، فضا، منو، بسته‌بندی و اجرا.", RETRO),
    ("projects/pendar/", "پندار؛ سایت، پادکست و مؤسسه | نیما افشارنادری", "پندار از ۱۳۷۹: سایت فرهنگی‌هنری پندارنت، پادکست پندار، مؤسسهٔ فرهنگی هنری پندار و شب ادبیات افغانستان.", PENDAR),
    ("projects/graffiti/", "گرافیتی‌ها | نیما افشارنادری", "عکس‌های نیما افشارنادری از گرافیتی‌ها و دیوارنوشته‌های تهران، ۱۳۸۵ و ۱۳۸۶، و نمایشگاه گروهی گرافیتی ایرانی.", GRAFFITI),
    ("social-responsibility/unesco/", "همکاری با یونسکو؛ آموزش روزنامه‌نگاری در مدرسه | نیما افشارنادری", "کارگاه روزنامه‌دیواری در ۱۲ مدرسهٔ تهران، ۱۳۸۸؛ پروژهٔ مؤسسهٔ پندار با همکاری یونسکو و آموزش و پرورش، همراه با گزارش و کتابچهٔ راهنما.", UNESCO),
    ("projects/websites/", "طراحی، راه‌اندازی و مدیریت وب‌سایت | نیما افشارنادری", "خدمات طراحی، راه‌اندازی و مدیریت سایت‌های رسانه‌ای، شخصی، فروشگاه آنلاین و رویداد؛ نمونه‌کارها از ۱۳۸۰ تا ۱۴۰۵.", WEBSITES),
    ("projects/badbadak/", "بادبادک | نیما افشارنادری", "برنامهٔ ویدئویی سبک زندگی و وب‌سایت بادبادک؛ پرونده و آرشیو تاریخی.", BADBADAK),
    ("projects/reading-research/", "ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی | نیما افشارنادری", "پروندهٔ پژوهش و کتاب منتشرشده توسط خانه کتاب در ۱۳۹۶.", READING),
    ("social-responsibility/isar/", "کمپین ایثار | نیما افشارنادری", "پروندهٔ طراحی و اجرای رسانه‌ای کمپین ایثار با همکاری شهرداری تهران در ۱۳۹۳ و ۱۳۹۴.", ISAR),
    ("projects/pishkhan/", "پیشخوان کتاب | نیما افشارنادری", "پیشخوان کتاب: برنامهٔ ویدئویی، صفحهٔ فیس‌بوک، نشست‌های همخوان، سه فروشگاه در رشت، تهران و کرمان و پنداربازار.", PISHKHAN),
]:
    (ROOT / path).mkdir(parents=True, exist_ok=True)
    (ROOT / path / "index.html").write_text(shell(path, title, desc, body, up="../" * path.count("/")), "utf-8")


# جست‌وجو: همهٔ مطالب در خود صفحه است و در مرورگر صاف می‌شود؛ چیزی به جایی فرستاده نمی‌شود.
def plain(h):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", h)).split())


def sitem(kind, title, url, note, text="", attrs=""):
    return (f'<li data-t="{html.escape(plain(text), quote=True)}"><p class="meta">{kind}</p><h2><a {attrs}href="{html.escape(url, quote=True)}">{title}</a></h2>'
            + (f"<p>{note}</p>" if note else "") + "</li>")


def part(body, anchor):
    return re.search(rf'<section id="{anchor}">.*?</section>', body, re.S).group()


U = "../"
SITEMS = [
    sitem("پروژه", "هات‌داگ رترو", U + "projects/retro/", "رستورانی ۱۶ صندلی در نوشهر، از ایده تا اجرا", RETRO),
    sitem("پروژه", "پندار", U + "projects/pendar/", "سایت فرهنگی‌هنری، پادکست و مؤسسه", PENDAR),
    sitem("خدمات", "طراحی، راه‌اندازی و مدیریت وب‌سایت", U + "projects/websites/", "خدمات و نمونه‌کارهای حرفه‌ای وب", WEBSITES),
    sitem("پروژه", "روزنامهٔ آسیا", U + "projects/#asia", "راه‌اندازی و مدیریت وب‌سایت فارسی و انگلیسی، ۱۳۸۵ تا ۱۳۸۶", part(PROJECTS, "asia")),
    sitem("پروژه", "پیشخوان کتاب", U + "projects/pishkhan/", "برنامهٔ ویدئویی، صفحهٔ کتاب و سه فروشگاه", PISHKHAN),
    sitem("پروژه", "گرافیتی‌ها", U + "projects/graffiti/", "عکس‌هایی از دیوارنوشته‌های تهران", GRAFFITI),
    sitem("پروژه", "مشکی مدیا", U + "projects/#meshki", "ری‌کپ سریال‌های ترکی و تحلیل ریتینگ", part(PROJECTS, "meshki")),
    sitem("پروژه", "بادبادک", U + "projects/badbadak/", "برنامهٔ ویدئویی سبک زندگی", BADBADAK),
    sitem("پروژه", "مستندسازی", U + "projects/#documentary", "", part(PROJECTS, "documentary")),
    sitem("پروژه", "مشاوره", U + "projects/#consulting", "", part(PROJECTS, "consulting")),
    sitem("پروژه", "نقاشی و طراحی", U + "projects/#painting", "", part(PROJECTS, "painting")),
    sitem("مسئولیت اجتماعی", "همکاری با یونسکو", U + "social-responsibility/unesco/", "آموزش روزنامه‌نگاری در ۱۲ مدرسهٔ تهران", UNESCO),
    sitem("مسئولیت اجتماعی", "کمپین ایثار", U + "social-responsibility/isar/", "", ISAR),
    sitem("مسئولیت اجتماعی", "ترویج کتاب‌خوانی", U + "social-responsibility/#reading", "", part(SOCIAL, "reading")),
    sitem("پژوهش", "ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی", U + "projects/reading-research/", "خانه کتاب، ۱۳۹۶", READING),
    sitem("مقاله", "سایت‌نامه و آرشیو رسانه و فناوری", U + "writing/", "روزنامه اعتماد، ماهنامه دنیای کامپیوتر و ارتباطات، و نوشته‌های انگلیسی", WPAGE),
    sitem("کتاب", "کتاب‌ها", U + "ketab/", "عکاسی، ترجمه، پژوهش و کتاب‌های رستوران‌داری", KETAB + " " + " ".join(t for _, t in BOOKS)),
    sitem("صفحه", "جدول و سرگرمی", U + "jadval/", "حل آنلاین و سفارش جدول", "پیام جدول سودوکو کلمات متقاطع"),
    sitem("صفحه", "نامه", U + "nameh/", "عضویت با ایمیل و انتخاب موضوع", "خبرنامه"),
    sitem("صفحه", "دربارهٔ من", U + "about/", "", ABOUT),
] + [sitem(w["label"] + "، " + jalali(w["date"]), html.escape(w["title"]), w["url"], html.escape(w["summary"])) for w in WRITING] \
  + [sitem("ویدئو، " + vmeta(v), vtitle(v), f'https://www.youtube.com/watch?v={v["id"]}', "", v["title"], f'data-video="{v["id"]}" ') for v in VIDEOS]
SEARCH = f"""<div class="wrap page list" data-search>
<h1>جست‌وجو</h1>
<form class="form find" role="search" action="./"><label for="q">در ویدئوها، نوشته‌ها، پروژه‌ها و کتاب‌ها</label><input type="text" id="q" name="q" autocomplete="off" enterkeyhint="search" placeholder="مثلاً کافه شوکا"></form>
<p class="meta" role="status" aria-live="polite"></p>
<ul class="wlist">{"".join(SITEMS)}</ul>
<p class="diner-find"><a href="{N}/search/">جست‌وجو در نیما داینر</a>، برای کتاب‌ها، ابزارها و مطالب رستوران‌داری</p>
</div>"""
(ROOT / "jostoju").mkdir(exist_ok=True)
(ROOT / "jostoju/index.html").write_text(shell("jostoju/", "جست‌وجو | نیما افشارنادری", "جست‌وجو در ویدئوها، نوشته‌ها، پروژه‌ها و کتاب‌های نیما افشارنادری.", SEARCH, up="../", index=False), "utf-8")
nf = '<div class="wrap page"><h1>این صفحه پیدا نشد</h1><p class="intro">شاید نشانی عوض شده باشد.</p><div class="actions"><a class="btn dark" href="./">رفتن به صفحهٔ اول</a></div></div>'
# صفحهٔ ۴۰۴ در هر عمقی نشان داده می‌شود؛ پس نشانی‌هایش کامل است
base = ORIGIN + "/"
(ROOT / "404.html").write_text(shell("404.html", "صفحه پیدا نشد | نیما افشارنادری", "صفحه پیدا نشد.", nf.replace('href="./"', f'href="{base}"'), up=base, index=False), "utf-8")
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{ORIGIN}/</loc></url><url><loc>{ORIGIN}/about/</loc></url><url><loc>{ORIGIN}/videos/</loc></url><url><loc>{ORIGIN}/writing/</loc></url><url><loc>{ORIGIN}/ketab/</loc></url><url><loc>{ORIGIN}/projects/</loc></url><url><loc>{ORIGIN}/projects/retro/</loc></url><url><loc>{ORIGIN}/projects/pendar/</loc></url><url><loc>{ORIGIN}/projects/pishkhan/</loc></url><url><loc>{ORIGIN}/projects/graffiti/</loc></url><url><loc>{ORIGIN}/social-responsibility/unesco/</loc></url><url><loc>{ORIGIN}/jadval/</loc></url><url><loc>{ORIGIN}/nameh/</loc></url><url><loc>{ORIGIN}/social-responsibility/</loc></url><url><loc>{ORIGIN}/social-responsibility/report-2010/</loc></url><url><loc>{ORIGIN}/projects/websites/</loc></url><url><loc>{ORIGIN}/projects/badbadak/</loc></url><url><loc>{ORIGIN}/projects/reading-research/</loc></url><url><loc>{ORIGIN}/social-responsibility/isar/</loc></url></urlset>\n', "utf-8")

# Reference catalogue; generated from maintained book records.
from reference_books import build_references
build_references(ROOT, shell, ORIGIN)
