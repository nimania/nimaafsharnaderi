#!/usr/bin/env python3
"""سازندهٔ سایت. متن‌ها همین‌جا هستند؛ پس از تغییر: python3 build.py
برای اتصال دامنهٔ تازه فقط ORIGIN را عوض کنید (همهٔ لینک‌های داخلی نسبی‌اند)."""
import json, pathlib

ORIGIN = "https://nimania.github.io/nimaafsharnaderi"
YT = "https://www.youtube.com/@nimaafsharnaderi"
N = "https://nimania.net"
TG = "https://t.me/nimaafsharnaderi"
ROLE = "روزنامه‌نگار و تحلیلگر رفتار و استراتژی"
ROOT = pathlib.Path(__file__).parent


# While the site is being edited on github.io, keep search engines out. nimania.net sets its own robots tag.
DRAFT = True

LOGOS = {
    "retro": "هات‌داگ رترو", "pendar": "پندار", "payam-ma": "روزنامهٔ پیام ما",
    "payam-jadval": "پیام جدول", "pishkhan": "پیشخوان کتاب", "badbadak": "بادبادک",
    "meshki-media": "مشکی مدیا", "graffiti": "نمایشگاه گرافیتی",
    "isar": "کمپین ایثار", "unesco": "یونسکو", "cheshmeh": "نشر چشمه",
    "rasht-municipality": "شهرداری رشت", "tehran-municipality": "شهرداری تهران",
    "maktab-tehran": "مکتب تهران", "cinere": "سینره",
    "bukhara": "مجلهٔ بخارا", "pendarbazaar": "پنداربازار",
    "tabiat-zendeh": "طبیعت زنده", "zardband": "زردبند",
}


def logos(up, *names):
    """Official logo files only, from assets/logos/. A name without a file is left out."""
    items = []
    for n in names:
        for ext in ("svg", "png", "webp"):
            if (ROOT / f"assets/logos/{n}.{ext}").exists():
                items.append(f'<li><img src="{up}assets/logos/{n}.{ext}" alt="لوگوی {LOGOS[n]}"></li>')
                break
    return f'<ul class="logos">{"".join(items)}</ul>' if items else ""


def shell(path, title, desc, body, up="", schema=None, index=True):
    home = up or "./"
    cur = {p: ' aria-current="page"' if path == p else "" for p in ("about/", "projects/", "social-responsibility/")}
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
<link rel="stylesheet" href="{up}assets/site.css">
{ld}
</head>
<body>
<a class="skip" href="#main">رفتن به محتوا</a>
<header class="top"><div class="wrap">
<a class="name" href="{home}">نیما افشارنادری</a>
<nav aria-label="ناوبری اصلی"><ul>
<li><a href="{home}#videos">ویدئوها</a></li>
<li><a href="{home}#writing">نوشته‌ها</a></li>
<li><a href="{home}#books">کتاب‌ها</a></li>
<li><a href="{up}projects/"{cur["projects/"]}>پروژه‌ها</a></li>
<li><a href="{up}social-responsibility/"{cur["social-responsibility/"]}>مسئولیت اجتماعی</a></li>
<li><a href="{N}/">نیما داینر</a></li>
<li><a href="{up}about/"{cur["about/"]}>دربارهٔ من</a></li>
<li><a href="#contact">تماس</a></li>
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
<li><a href="https://t.me/thenimaafsharnaderi">کانال تلگرام</a></li>
<li><a href="https://www.instagram.com/nima.afsharnaderi">اینستاگرام</a></li>
<li><a href="https://x.com/nimania">ایکس</a></li>
<li><a href="{N}/photography/">عکاسی</a></li>
</ul>
</div></footer>
</body>
</html>
"""


FIDIBO = "https://fidibo.com/book/67054-%DA%A9%D8%AA%D8%A7%D8%A8-%D8%B9%DA%A9%D8%B3-%D9%86%D8%A7%D8%A8"
BOOKS = [("01", "مرجع جامع مدیریت رستوران"), ("02", "کوچک شروع کن"), ("03", "دوام بیاور"),
         ("06", "شف"), ("05", "منوی سودده")]
books = "".join(f'<li><a href="{N}/library/{n}/"><img src="assets/book-{n}.webp" alt="کتاب {t}" width="200" height="284" loading="lazy"></a></li>' for n, t in BOOKS)

HOME = f"""<section class="hero"><div class="wrap">
<div class="hero-copy">
<h1>کشف منطق پنهان پشت اتفاقات آشکار</h1>
<p class="role">{ROLE}</p>
<p class="lead">جان کلامِ آن‌چه هر روز می‌فهمم را با شما در میان می‌گذارم.</p>
<div class="actions"><a class="btn" href="{YT}">تماشا در یوتیوب</a><a class="btn line" href="about/">دربارهٔ من</a></div>
</div>
<img src="assets/portrait.webp" alt="پرترهٔ نیما افشارنادری" width="720" height="720" fetchpriority="high">
</div></section>

<section class="sec" id="videos"><div class="wrap">
<div class="head"><h2>ویدئوها</h2><a class="more" href="{YT}/videos">همهٔ ویدئوها در یوتیوب</a></div>
<ul class="programs">
<li><h3><a href="{YT}">برآیند</a></h3><p>دیدگاه‌ها، شواهد و پرسش‌های رقیب کنار هم، تا معلوم شود از جمع آن‌ها چه برمی‌آید.</p></li>
<li><h3><a href="{N}/jan-kalam/">جان کلام</a></h3><p>روایت فشرده و وفادار از یک گفت‌وگو یا سخنرانی، با منبع روشن.</p></li>
<li><h3><a href="{N}/jan-e-majara/">جانِ ماجرا</a></h3><p>پشت یک خبر: چه تغییر کرده، سندش چیست و چه چیز هنوز روشن نیست.</p></li>
</ul>
</div></section>

<section class="sec" id="writing"><div class="wrap">
<div class="head"><h2>نوشته‌ها</h2><a class="more" href="{N}/media/">آرشیو آثار</a></div>
<div class="writing">
<article class="main-piece">
{logos("", "payam-ma")}
<p class="meta">روزنامهٔ پیام ما، ۲۴ آذر ۱۴۰۵</p>
<h3><a href="https://payamema.ir/payam/179011/tourism-second-homes-housing-northern-iran/">چرا شمال ایران دیگر برای شمالی‌ها ساخته نمی‌شود؟</a></h3>
<p>گردشگری و خانهٔ دوم چگونه امکان سکونت را برای ساکنان دائمی شمال دشوارتر کرده‌اند.</p>
</article>
<ul class="pieces">
<li><p class="meta"><a href="{N}/noktehaye-nima/">نکته‌های نیما</a></p><h3><a href="{N}/noktehaye-nima/baraye-emrooz-ham-are/">برای امروز هم می‌گفتی آره؟</a></h3><p>چرا وقت آزادِ دو هفتهٔ بعد را بیشتر از آنچه هست تصور می‌کنیم.</p></li>
<li><p class="meta"><a href="{N}/jan-e-majara/">جانِ ماجرا</a></p><h3><a href="{N}/jan-e-majara/bimarestanha-dar-jang/">بیمارستان‌ها در جنگ؛ قطعنامهٔ تازه چه می‌گوید؟</a></h3><p>اختلال دیجیتال در درمان هم وارد متن شورای امنیت شد.</p></li>
</ul>
</div>
</div></section>

<section class="sec" id="books"><div class="wrap">
<div class="head"><h2>کتاب‌ها</h2><a class="more" href="#diner">کتاب‌های رستوران‌داری</a></div>
<div class="bookrow">
<figure><img src="assets/ordinary-people.webp" alt="پرترهٔ مردی خندان با سربند، از کتاب آدم‌های معمولی ایران" width="803" height="1138" loading="lazy"><figcaption>سنندج، از کتاب آدم‌های معمولی ایران</figcaption></figure>
<ul class="pieces">
<li><p class="meta">کتاب عکس، شورآفرین، ۱۳۹۵</p><h3 class="big">آدم‌های معمولی ایران</h3><p>عکس‌هایم از زندگی روزمرهٔ آدم‌هایی که نه بازیگرند، نه سیاستمدار، نه ورزشکار؛ از تهران و سنندج تا جواهرده و بندر ترکمن.</p></li>
<li class="withcover"><img src="assets/book-aks-e-nab.webp" alt="جلد کتاب عکس ناب" width="211" height="289" loading="lazy"><div><p class="meta">ترجمه، شورآفرین، ۱۳۹۴</p><h3><a href="{FIDIBO}">عکس ناب</a></h3><p>۷۱ نکته برای عکاسی، نوشتهٔ الین رانتاکرانس و توبیاس هاگبرگ. <a href="https://x.com/nimania/status/1763240745710788920">متن کامل، رایگان</a></p></div></li>
<li><p class="meta">پژوهش، خانه کتاب، ۱۳۹۶</p><h3>ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی</h3><p>ناشر، کتاب‌فروش و مروج کتاب از شبکه‌های اجتماعی چه استفاده‌ای می‌توانند بکنند.</p></li>
</ul>
</div>
</div></section>

<section class="sec" id="projects"><div class="wrap">
<div class="head"><h2>پروژه‌ها</h2><a class="more" href="projects/">شرح پروژه‌ها</a></div>
<div class="duo">
<a href="projects/#retro"><img src="assets/retro-room.webp" alt="میز و صندلی قرمز هات‌داگ رترو با جعبهٔ برند روی میز" width="1200" height="851" loading="lazy"><h3>هات‌داگ رترو</h3><p>از ایده تا اجرای یک رستوران ۱۶ صندلی در نوشهر؛ ۱۴۰۵.</p></a>
<ul class="pieces">
<li><h3><a href="projects/#meshki">مشکی مدیا</a></h3><p>ری‌کپ سریال‌های ترکی و تحلیل ریتینگ روزانهٔ آن‌ها.</p></li>
<li><h3><a href="projects/#pendar">پندار</a></h3><p>سایت فرهنگی‌هنری که از ۱۳۷۹ منتشرش کردم، و مؤسسه‌ای با همین نام.</p></li>
<li><h3><a href="projects/#pishkhan">پیشخوان کتاب</a></h3><p>برنامهٔ ویدئویی، صفحهٔ بزرگ کتاب در فیس‌بوک و سه فروشگاه در رشت، تهران و کرمان.</p></li>
<li><h3><a href="projects/#badbadak">بادبادک</a></h3><p>برنامهٔ ویدئویی سبک زندگی برای جوان‌ها؛ ۱۳۹۰.</p></li>
<li><h3><a href="projects/#painting">نقاشی و طراحی</a></h3><p>چهره‌هایی از شاعرها، نویسنده‌ها و آدم‌های تاریخ معاصر.</p></li>
<li><h3><a href="projects/#graffiti">گرافیتی‌ها</a></h3><p>عکس‌هایم از دیوارنوشته‌های تهران؛ ۱۳۸۵ و ۱۳۸۶.</p></li>
</ul>
</div>
</div></section>

<section class="sec" id="social"><div class="wrap">
<div class="head"><h2>مسئولیت اجتماعی</h2><a class="more" href="social-responsibility/">شرح پروژه‌ها</a></div>
<ul class="programs">
<li><h3><a href="social-responsibility/#school">همکاری با یونسکو</a></h3><p>دورهٔ آموزش روزنامه‌نگاری در ۱۲ مدرسهٔ تهران؛ ۱۳۸۸.</p></li>
<li><h3><a href="social-responsibility/#isar">کمپین ایثار</a></h3><p>کمپینی دربارهٔ کمک به دیگران در زندگی روزمره، با همکاری شهرداری تهران؛ ۱۳۹۳ و ۱۳۹۴.</p></li>
<li><h3><a href="social-responsibility/#reading">ترویج کتاب‌خوانی</a></h3><p>پیشخوان کتاب، نشست‌های گروهی همخوان و پژوهشی دربارهٔ شبکه‌های اجتماعی.</p></li>
</ul>
</div></section>

<section class="diner" id="diner"><div class="wrap">
<div>
<h2>نیما داینر</h2>
<p>کتاب، ابزار و مشاوره برای کسی که رستوران یا کافه دارد، یا می‌خواهد داشته باشد.</p>
<div class="actions"><a class="btn dark" href="{N}/consultation/">مشاورهٔ ۹۰ دقیقه‌ای</a><a class="btn line" href="{N}/library/">کتابخانه</a><a class="btn line" href="{N}/">سایت نیما داینر</a></div>
</div>
<ul class="books">{books}</ul>
</div></section>"""

ABOUT = f"""<div class="wrap page">
<h1>دربارهٔ من</h1>
<p class="intro">نیما افشارنادری هستم، {ROLE}. موضوع کارم از سیاست و رسانه تا فرهنگ و رستوران عوض می‌شود، اما پرسشم معمولاً یکی است: چه انگیزه‌ها و محدودیت‌هایی این اتفاق را ساخته‌اند؟</p>

<section><h2>امروز</h2><div class="prose"><ul>
<li><h3>یوتیوب</h3><p>هر روز در <a href="{YT}">کانالم</a> خبر، تحلیل و جان کلام منتشر می‌کنم.</p></li>
<li><h3>نیما داینر</h3><p>دربارهٔ رستوران‌داری <a href="{N}/library/">کتاب</a> می‌نویسم و به صاحبان رستوران و کافه <a href="{N}/consultation/">مشاوره</a> می‌دهم.</p></li>
<li><h3>مشکی مدیا</h3><p>ری‌کپ سریال‌های ترکی و تحلیل ریتینگ روزانهٔ آن‌ها. <a href="../projects/#meshki">شرح</a></p></li>
<li><h3>یادداشت و جدول</h3><p>برای روزنامهٔ پیام ما یادداشت می‌نویسم و جدول کلمات متقاطع طراحی می‌کنم. روی دورهٔ تازهٔ مجلهٔ پیام جدول هم کار می‌کنم.</p>{logos("../", "payam-ma", "payam-jadval")}</li>
</ul></div></section>

<section><h2>کتاب‌ها</h2><div class="prose"><ul>
<li><h3>آدم‌های معمولی ایران</h3><p>کتاب عکس، شورآفرین، ۱۳۹۵.</p></li>
<li><h3>عکس ناب</h3><p>ترجمه، شورآفرین، ۱۳۹۴. <a href="https://x.com/nimania/status/1763240745710788920">متن کامل، رایگان</a>، یا نسخهٔ الکترونیکی در <a href="{FIDIBO}">فیدیبو</a>.</p></li>
<li><h3>ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی</h3><p>پژوهش، خانه کتاب، ۱۳۹۶.</p></li>
<li><h3>کتابخانهٔ نیما داینر</h3><p>مجموعهٔ کتاب‌هایم دربارهٔ رستوران‌داری، در <a href="{N}/library/">سایت نیما داینر</a>.</p></li>
</ul></div></section>

<section><h2>پیش از این</h2><div class="prose"><ul>
<li><h3>پندار</h3><p>سایت و مؤسسهٔ فرهنگی‌هنری، از ۱۳۷۹. <a href="../projects/#pendar">شرح</a></p></li>
<li><h3>همکاری با یونسکو</h3><p>مدیر دورهٔ آموزش روزنامه‌نگاری در ۱۲ مدرسهٔ تهران، ۱۳۸۸. <a href="../social-responsibility/#school">شرح و مدارک</a></p></li>
<li><h3>پاتوق، مجلهٔ زیگزاگ</h3><p>ستون نقد رستوران، ۱۳۷۹ تا ۱۳۸۱.</p></li>
<li><h3>نشانی: مالزی</h3><p>مرجع خبری ایرانیان مالزی، ۱۳۹۰ تا ۱۳۹۲.</p></li>
<li><h3>پیشخوان کتاب</h3><p>برنامهٔ ویدئویی، صفحهٔ فیس‌بوک و سه فروشگاه کتاب. <a href="../projects/#pishkhan">شرح</a></p></li>
<li><h3>بادبادک</h3><p>برنامهٔ ویدئویی سبک زندگی، ۱۳۹۰. <a href="../projects/#badbadak">شرح</a></p></li>
<li><h3>مشاورهٔ شبکه‌های اجتماعی</h3><p>شرکت طبیعت زنده، برای برندهایی مثل سینره و زردبند.</p></li>
<li><h3>نقاشی و طراحی</h3><p>بیشتر چهره می‌کشم. <a href="../projects/#painting">شرح</a></p></li>
<li><h3>گرافیتی‌ها</h3><p>عکس‌هایی از دیوارنوشته‌های تهران، ۱۳۸۵ و ۱۳۸۶. <a href="../projects/#graffiti">شرح</a></p></li>
<li><h3>مستندسازی</h3><p>کارگردانی مشترک مستند عبدالرحیم جعفری، و دستیاری کارگردان در «کی می‌رسد باران؟» دربارهٔ نیما یوشیج. <a href="../projects/#documentary">شرح</a></p></li>
<li><h3>پنداربازار</h3><p>فروشگاه آنلاین کتاب‌های پیشخوان کتاب، ۱۳۹۳. <a href="../projects/#pishkhan">شرح</a></p></li>
<li><h3>آی‌چشمه</h3><p>طراحی و راه‌اندازی کتاب‌فروشی آنلاین، با نشر چشمه.</p>{logos("../", "cheshmeh")}</li>
</ul></div></section>

<section><h2>چطور کار می‌کنم</h2><div class="prose">
<p>از مسئله شروع می‌کنم، نه از نظریه. واقعیت، نقل‌قول، فرضیه و نظر خودم را از هم جدا می‌کنم و جایی که شواهد کافی نیست، همان را می‌گویم.</p>
<p>در جان کلام، حرفِ گوینده را روایت می‌کنم. نقل یک دیدگاه به معنی تأیید آن نیست.</p>
</div></section>
</div>"""

MAP = (ROOT / "map-iran.svg.html").read_text("utf-8")
PROJECTS = f"""<div class="wrap page">
<h1>پروژه‌ها</h1>

<section id="retro"><h2>هات‌داگ رترو</h2><div class="prose">
{logos("../", "retro")}
<p class="meta">نوشهر، ۱۴۰۵. از ایده تا اجرا</p>
<p>رستورانی ۱۶ صندلی با حال‌وهوای داینرهای دههٔ ۱۹۵۰ و ۱۹۶۰. از داستان و تم شروع کردم و همان را تا منو، فضا، بسته‌بندی و روال کار آشپزخانه و سالن پیش بردم.</p>
<p>طراحی با همکاری صوفیا عبداللهی بود. سس‌های دورهٔ اول هم کار اوست.</p>
<ul class="shots">
<li><img src="../assets/retro-neon.webp" alt="تابلوی نئون هات‌داگ رترو در شب" width="1000" height="750" loading="lazy"></li>
<li><img src="../assets/retro-box.webp" alt="جعبهٔ قرمز و سفید هات‌داگ رترو با تصویرسازی فضایی" width="1000" height="750" loading="lazy"></li>
<li class="wide"><img src="../assets/retro-room.webp" alt="سالن رترو؛ دیوار قرمز و آبی و میز دونفره" width="1200" height="851" loading="lazy"></li>
</ul>
<h3>کانسپت و داستان</h3><p>یک غذای ساده، در جایی که دلیلی برای نشستن بدهد: فیروزه‌ای، قرمز، شطرنجی و موسیقی همان سال‌ها.</p>
<h3>منو</h3><p>منوی کوتاه با هات‌داگ در مرکز، تا آشپزخانهٔ کوچک از پسش بربیاید.</p>
<h3>اجرا و راه‌اندازی</h3><p>پیگیری ساخت و تجهیز، نوشتن روال‌های کاری و باز کردن رستوران.</p>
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

<section id="pendar"><h2>پندار</h2><div class="prose">
{logos("../", "pendar")}
<p class="meta">تهران، از ۱۳۷۹. بنیان‌گذار و سردبیر سایت</p>
<h3>سایت پندار (پندارنت)</h3>
<p>سایتی فرهنگی‌هنری دربارهٔ ادبیات، موسیقی، سینما و نمایش و هنرهای تجسمی، از سال‌های اول وب فارسی. در طرح «پندار ۸۳» بخش‌های زندگی و فناوری اطلاعات هم به آن اضافه شد و قرار شد هر مطلب بتواند عکس، صدا، فیلم و نظر خواننده داشته باشد.</p>
<p>گفت‌وگوی دویچه‌وله با من دربارهٔ پندار، ۱۳۸۶: <a href="https://x.com/nimania/status/1763472676708921766">«توقف فعالیت سایت فرهنگی پندار»</a>.</p>
<h3>مؤسسهٔ فرهنگی هنری پندار</h3>
<p>مؤسسه از ۱۳۸۱ کار کرد و من مدیرش بودم. <a href="#pishkhan">پیشخوان کتاب</a>، <a href="../social-responsibility/#school">آموزش روزنامه‌نگاری در مدرسه</a> و <a href="../social-responsibility/#isar">کمپین ایثار</a> از پروژه‌های آن بود.</p>
<h3>شب ادبیات افغانستان</h3>
{logos("../", "bukhara")}
<p>پندار با مجلهٔ بخارا در برگزاری شب ادبیات افغانستان همکاری کرد؛ فروردین ۱۳۸۶، خانهٔ هنرمندان ایران.</p>
</div></section>

<section id="pishkhan"><h2>پیشخوان کتاب</h2><div class="prose">
{logos("../", "pishkhan", "pendar", "cheshmeh", "rasht-municipality", "maktab-tehran")}
<p class="meta">پروژه‌ای از پندار</p>
<h3>برنامهٔ ویدئویی</h3>
<p>از نخستین برنامه‌های مستقل فرهنگی یوتیوب که داخل ایران ساخته شد. هر قسمت سه کتاب تازه را با حضور نویسنده یا شاعرش معرفی می‌کرد. در ۱۳۹۰ با همکاری نشر چشمه منتشر می‌شد. برنامه را با مهران افشارنادری می‌ساختم.</p>
<h3>صفحهٔ فیس‌بوک</h3>
<p>یکی از بزرگ‌ترین پلتفرم‌های کتاب فارسی در فیس‌بوک: خبر و معرفی کتاب، گفت‌وگو و نظرسنجی از خواننده‌ها.</p>
<h3>سه فروشگاه</h3>
<p>پیشخوان کتاب در سه شهر هم فروشگاه داشت. امروز هیچ‌کدام فعال نیستند.</p>
{MAP}
<ul class="shops">
<li><strong>رشت</strong> با همکاری شهرداری رشت</li>
<li><strong>تهران</strong> با همکاری مکتب تهران</li>
<li><strong>کرمان</strong> مستقل</li>
</ul>
<h3>پنداربازار</h3>
{logos("../", "pendarbazaar")}
<p>فروشگاه آنلاینی که در ۱۳۹۳ راه انداختم تا کتاب‌های فروشگاه‌های پیشخوان کتاب روی اینترنت هم فروخته شود.</p>
</div></section>

<section id="badbadak"><h2>بادبادک</h2><div class="prose">
{logos("../", "badbadak", "cinere")}
<p class="meta">۱۳۹۰</p>
<p>برنامه‌ای ویدئویی دربارهٔ سبک زندگی، با محوریت جوان‌ها: از معرفی پاتوق‌ها و کافه‌ها تا فیلم و رویدادهای روز.</p>
<p>برنامه را با مهران افشارنادری می‌ساختم. مجری‌هایش مهرنوش گرگانی و مهران افشارنادری بودند.</p>
<p>بعدها وب‌سایت بادبادک با همکاری سینره، برند شرکت طبیعت زنده، کار کرد. سایت امروز فعال نیست.</p>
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
{logos("../", "tabiat-zendeh", "cinere", "zardband")}
<p>مشاور شبکه‌های اجتماعی شرکت طبیعت زنده بودم، برای برندهایی مثل سینره و زردبند.</p>
</div></section>

<section id="painting"><h2>نقاشی و طراحی</h2><div class="prose">
<p>بیشتر چهره می‌کشم: شاعرها، نویسنده‌ها و آدم‌های تاریخ معاصر.</p>
<p>بهرام بهرامی در نشریهٔ شهروند کانادا دربارهٔ من و نقاشی‌هایم نوشته است: <a href="https://x.com/nimania/status/1763484132472955273">«شروع کن به دویدن، می‌خواهم طرحت زنده باشد»</a>. شمارهٔ ۱۶۹۵، ۳۰ فروردین ۱۳۹۷.</p>
<ul class="shots">
<li><a href="https://x.com/nimania/status/1763484132472955273"><img src="../assets/shahrvand-1695.webp" alt="جلد شمارهٔ ۱۶۹۵ شهروند با عکس نیما افشارنادری و عنوان «شروع کن به دویدن، می‌خواهم طرحت زنده باشد»" width="900" height="1175" loading="lazy"></a></li>
<li><img src="../assets/painting-iraj-mirza.webp" alt="نقاشی سیاه و سفید چهرهٔ ایرج‌میرزا با کلاه بلند و سبیل" width="900" height="1336" loading="lazy"></li>
</ul>
</div></section>

<section id="graffiti"><h2>گرافیتی‌ها</h2><div class="prose">
{logos("../", "graffiti")}
<p class="meta">تهران، ۱۳۸۵ و ۱۳۸۶. عکاسی</p>
<p>عکس‌هایم از نوشته‌ها و نقاشی‌های روی دیوارهای تهران: اسم‌ها، امضاها و صورت‌هایی که آدم‌ها با اسپری و ماژیک در شهر جا گذاشته بودند.</p>
<p>یکی از شرکت‌کنندگان نمایشگاه گروهی «گرافیتی ایرانی» در گالری مهروای تهران بودم؛ ۲۰۰۸، به مدیریت محسن رسول‌اف.</p>
<ul class="shots">
<li class="wide"><img src="../assets/graffiti-eye.webp" alt="پیکری زرد و آبی که چشمی بزرگ در دست دارد، کنار نوشته‌ای سبز" width="1000" height="665" loading="lazy"></li>
<li><img src="../assets/graffiti-elina.webp" alt="نام Elina با اسپری نارنجی روی دیوار بتنی" width="1000" height="750" loading="lazy"></li>
<li><img src="../assets/graffiti-telesm.webp" alt="نوشته‌هایی با ماژیک و اسپری روی جعبهٔ فلزی کنار پیاده‌رو" width="1000" height="750" loading="lazy"></li>
<li class="wide"><img src="../assets/graffiti-face.webp" alt="طرح سادهٔ صورتی عینکی با اسپری سیاه روی دیوار" width="1200" height="920" loading="lazy"></li>
<li><img src="../assets/graffiti-nima.webp" alt="نام Nima با حروف سفید روی دیوار قرمز و آبی" width="750" height="1125" loading="lazy"></li>
<li><img src="../assets/graffiti-amir.webp" alt="نام Amir با حروف قرمز و سیاه روی دیوار" width="750" height="1125" loading="lazy"></li>
<li class="wide"><img src="../assets/graffiti-bulb.webp" alt="برچسب لامپی با دو چشم روی زمینهٔ نارنجی" width="750" height="500" loading="lazy"></li>
</ul>
</div></section>
</div>"""

SOCIAL = f"""<div class="wrap page">
<h1>مسئولیت اجتماعی</h1>
<p class="intro">پروژه‌هایی که در آن‌ها رسانه وسیلهٔ آموزش و مشارکت بوده است.</p>

<section id="school"><h2>همکاری با یونسکو</h2><div class="prose">
{logos("../", "unesco", "pendar")}
<p class="meta">تهران، بهمن ۱۳۸۸. مدیر پروژه</p>
<h3>آموزش روزنامه‌نگاری در ۱۲ مدرسه</h3>
<p>دانش‌آموزان ۱۲ مدرسهٔ دخترانه و پسرانه، از دبستان تا دبیرستان، در سه هفته یاد گرفتند خبر و گزارش بنویسند، مصاحبه کنند و روزنامه‌دیواری خودشان را دربیاورند. از هر مدرسه گروهی پنج‌نفره در کارگاه بود.</p>
<p>اخلاق روزنامه‌نگاری، انصاف و کار گروهی هم بخشی از آموزش بود. گروه‌ها سوژه، نام روزنامه و مطلب اول را با هم انتخاب می‌کردند.</p>
<p>طراحی و اجرا با مؤسسهٔ پندار بود، با پشتیبانی دفتر منطقه‌ای یونسکو در ایران و همکاری آموزش و پرورش. یونسکو دوربین و ضبط صوت خبرنگاری در اختیار مدرسه‌ها گذاشت. برای رابطان مدرسه‌ها هم راهنمای کارگاه تهیه کردیم و جلسهٔ آموزشی گذاشتیم.</p>
<p>کارگاه‌ها با ۱۲ روزنامه‌دیواری تمام شد، از هر مدرسه یکی.</p>
<h3>مدارک</h3>
<ul class="shops">
<li><a href="report-2010/">متن کامل گزارش پروژه، مارس ۲۰۱۰</a></li>
<li><a href="../assets/docs/wall-newspaper-report-2010.pdf">نسخهٔ PDF گزارش</a></li>
<li><a href="../assets/docs/wall-newspaper-guide-1388.pdf">کتابچهٔ راهنمای کارگاه، PDF، ۲۴ صفحه</a></li>
</ul>
<p class="meta">کتابچه: نوشتهٔ ولی‌الله خلیلی. اجرای پروژه: بهناز جلالی‌پور و مهران افشارنادری. ترجمه: فاطمه ضرابی و سحر اکبریان. گرافیک: زهرا رشید.</p>
</div></section>

<section id="isar"><h2>کمپین ایثار</h2><div class="prose">
{logos("../", "isar", "pendar", "tehran-municipality")}
<p class="meta">۱۳۹۳ و ۱۳۹۴. طراحی و اجرا</p>
<p>کمپینی آنلاین که ایثار را در کارهای کوچک و روزمره نشان می‌داد: ترمز کردن برای عابر، یا یک دقیقه وقت گذاشتن برای کمک به کسی.</p>
<p>وب‌سایت و صفحه‌های کمپین را راه انداختیم و با متن، عکس و ویدئو سراغ مخاطب رفتیم. از مردم می‌پرسیدیم ایثار برایشان چه معنایی دارد و واکنششان به هر قالب را می‌سنجیدیم.</p>
<p>اجرا با مؤسسهٔ پندار بود، با همکاری شهرداری تهران.</p>
</div></section>

<section id="reading"><h2>ترویج کتاب‌خوانی</h2><div class="prose">
<h3><a href="../projects/#pishkhan">پیشخوان کتاب</a></h3>
<p>رسانه و جمعی آنلاین برای کتاب‌خوان‌های ایرانی: خبر و ویدئوی کتاب، گفت‌وگو و نظرسنجی از خواننده‌ها.</p>
<h3>همخوان</h3>
<p>شش هفته نشست کتاب‌خوانی گروهی در کافه‌کتاب‌های تهران، دربارهٔ کتاب‌های کارآفرینی.</p>
<h3>پژوهش</h3>
<p>«ظرفیت‌های شبکه‌های اجتماعی برای ترویج کتابخوانی»، که خانه کتاب در ۱۳۹۶ منتشر کرد.</p>
</div></section>
</div>"""

REPORT = f"""<div class="wrap page">
<p class="meta"><a href="../#school">همکاری با یونسکو</a></p>
<h1>گزارش کارگاه روزنامه‌دیواری</h1>
<p class="intro">گزارش مؤسسهٔ پندار از پروژهٔ آزمایشی سال ۱۳۸۸، با همان متن اصلی. <a href="../../assets/docs/wall-newspaper-report-2010.pdf">دریافت PDF</a></p>
{(ROOT / "report-2010.html").read_text("utf-8")}
</div>"""

person = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": {
    "@type": "Person", "name": "نیما افشارنادری", "alternateName": "Nima Afshar Naderi", "jobTitle": ROLE,
    "url": ORIGIN + "/", "image": ORIGIN + "/assets/portrait.webp",
    "sameAs": [YT, "https://www.instagram.com/nima.afsharnaderi", "https://x.com/nimania", "https://t.me/thenimaafsharnaderi", N + "/"]}}

T = f"نیما افشارنادری | {ROLE}"
(ROOT / "index.html").write_text(shell("", T, "سایت شخصی نیما افشارنادری: ویدئوها، نوشته‌ها، کتاب‌ها و مشاورهٔ نیما داینر.", HOME, schema=person), "utf-8")
(ROOT / "about").mkdir(exist_ok=True)
(ROOT / "about/index.html").write_text(shell("about/", "دربارهٔ نیما افشارنادری", "نیما افشارنادری کیست، امروز چه می‌کند و پیش از این چه کرده است.", ABOUT, up="../"), "utf-8")
(ROOT / "projects").mkdir(exist_ok=True)
(ROOT / "projects/index.html").write_text(shell("projects/", "پروژه‌ها | نیما افشارنادری", "پروژه‌های نیما افشارنادری: هات‌داگ رترو از ایده تا اجرا، مشکی مدیا، گرافیتی‌ها، پندار، پیشخوان کتاب و بادبادک.", PROJECTS, up="../"), "utf-8")
(ROOT / "social-responsibility").mkdir(exist_ok=True)
(ROOT / "social-responsibility/index.html").write_text(shell("social-responsibility/", "مسئولیت اجتماعی | نیما افشارنادری", "پروژه‌های اجتماعی نیما افشارنادری: همکاری با یونسکو در آموزش روزنامه‌نگاری، کمپین ایثار و ترویج کتاب‌خوانی.", SOCIAL, up="../"), "utf-8")
(ROOT / "social-responsibility/report-2010").mkdir(exist_ok=True)
(ROOT / "social-responsibility/report-2010/index.html").write_text(shell("social-responsibility/report-2010/", "گزارش کارگاه روزنامه‌دیواری، ۱۳۸۸ | نیما افشارنادری", "متن کامل گزارش پروژهٔ آموزش روزنامه‌نگاری در ۱۲ مدرسهٔ تهران، با همکاری یونسکو، مارس ۲۰۱۰.", REPORT, up="../../"), "utf-8")
nf = '<div class="wrap page"><h1>این صفحه پیدا نشد</h1><p class="intro">شاید نشانی عوض شده باشد.</p><div class="actions"><a class="btn dark" href="./">رفتن به صفحهٔ اول</a></div></div>'
# صفحهٔ ۴۰۴ در هر عمقی نشان داده می‌شود؛ پس نشانی‌هایش کامل است
base = ORIGIN + "/"
(ROOT / "404.html").write_text(shell("404.html", "صفحه پیدا نشد | نیما افشارنادری", "صفحه پیدا نشد.", nf.replace('href="./"', f'href="{base}"'), up=base, index=False), "utf-8")
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{ORIGIN}/</loc></url><url><loc>{ORIGIN}/about/</loc></url><url><loc>{ORIGIN}/projects/</loc></url><url><loc>{ORIGIN}/social-responsibility/</loc></url><url><loc>{ORIGIN}/social-responsibility/report-2010/</loc></url></urlset>\n', "utf-8")
