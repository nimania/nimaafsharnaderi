# nimaafsharnaderi

سایت شخصی نیما افشارنادری: https://nimania.github.io/nimaafsharnaderi/

- متن‌ها در `build.py` و ظاهر در `assets/site.css` است. پس از تغییر: `python3 build.py`
- انتشار: GitHub Pages، شاخهٔ `main`، پوشهٔ ریشه.
- این نشانی نسخهٔ بررسی است. سایت اصلی https://nimania.net از مخزن `nimania/nimasdiner` منتشر می‌شود: `tools/import-personal-home.py` این مخزن را وارد می‌کند و کامیت تأییدشده در `content/personal-home/SOURCE` می‌آید.
- فونت استعداد با مجوز SIL OFL 1.1 (`assets/Estedad-OFL.txt`).
- مرز نقشهٔ ایران (`map-iran.svg.html`) از Natural Earth (مالکیت عمومی) از راه بستهٔ `world-atlas`.

## لوگوها

فقط فایل رسمی، بدون بازطراحی، در `assets/logos/` با نام ثابت (svg یا png یا webp). سایت با `python3 build.py` لوگوی موجود را در جای خودش می‌گذارد و لوگوی بی‌فایل را نشان نمی‌دهد.

- موجود: `retro`، `pendar`، `payam-ma`، `payam-jadval`، `meshki-media`، `graffiti`، `pishkhan`، `cheshmeh`، `rasht-municipality`، `tehran-municipality`، `maktab-tehran`، `cinere`، `tabiat-zendeh`، `zardband`، `bukhara`
- منتظر فایل: `badbadak`، `isar`، `pendarbazaar`
- `unesco`: فقط با مجوز کتبی یونسکو

## ویدئوها و نوشته‌ها

- GitHub Actions هر چهار ساعت `tools/fetch_videos.py` و `tools/fetch_writing.py` را اجرا می‌کند، سایت را می‌سازد و منتشر می‌کند.
- برنامهٔ هر ویدئو از نام آن در عنوان یوتیوب تشخیص داده می‌شود؛ فهرست برنامه‌ها، پلی‌لیست‌ها و ویدئوی بزرگ صفحهٔ اول (`featured`) در `content/video-programs.json` است.
- یادداشت‌های مطبوعاتی و نوشتهٔ برگزیده دستی در `content/writing-sources.json` وارد می‌شوند؛ بقیه از سایت nimania.net می‌آید.
