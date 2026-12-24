# المرجع الكامل لما تم تنفيذه على `winchawladhegazy.com` + الخطوات المتبقية (Master Playbook & Pending Backlog)

هذا الملف يوثق بدقة **كل ما تم بناؤه وتحقيقه** على موقع `winchawladhegazy.com` (ليكون بلوبرينت جاهز للتطبيق على أي موقع جديد **بتصميم مختلف ومقالات جديدة حصرية تماماً**)، ويُحدّد في نهايته **قائمة الخطوات غير المنفذة بعد على هذا الموقع (Steps 2–10)** حتى لا ننسى أي خطوة عند العودة إليه.

---

## الجزء الأول: كل ما تم إنجازه فعلياً (Completed Architecture & Benchmarks)

### 1. البنية الأساسية والزحف والـ SEO التقني (`225` صفحة موثقة / `226` ملف HTML)
* **المستودع والاستضافة:** موقع Static HTML فائق السرعة على GitHub Pages (`mohameddevil77-ux/winch-hegazy`, فرع `main` آخر Commit منشور: `2bae9e9`) مربوط بنطاق [CNAME](file:///D:/winch-hegazy/CNAME) (`winchawladhegazy.com`).
* **توزيع المحتوى (بدون حشو أو Cannibalization):**
  * **1 صفحة رئيسية شاملة (`index.html`):** الهيرو + حاسبة التسعير + نموذج الطلب السريع بـ GPS + بطاقات الخدمات الـ 3D التفاعلية (`4`) + خطوات الإنقاذ (`4`) + معاينة 6 خدمات + نطاق الوصول حول العبور والدائري + شريط المحاور المصوّر بالسحب بالماوس + قسم الفيديوهات ومعرض الصور + آراء العملاء + ميثاق الشفافية + خريطة GPS.
  * **صفحات الثقة والخدمات:** [services.html](file:///D:/winch-hegazy/services.html)، [pricing.html](file:///D:/winch-hegazy/pricing.html)، [coverage.html](file:///D:/winch-hegazy/coverage.html)، [contact.html](file:///D:/winch-hegazy/contact.html)، [about.html](file:///D:/winch-hegazy/about.html)، [privacy-policy.html](file:///D:/winch-hegazy/privacy-policy.html)، [terms.html](file:///D:/winch-hegazy/terms.html)، دليل [blog/index.html](file:///D:/winch-hegazy/blog/index.html)، و`3` صفحات فيديو متخصصة (`/videos/*.html`).
  * **213 مقالاً ودليلاً جغرافياً وفنياً فريداً:**
    * **167 صفحة مناطق ومحاور وطرق سريعة:** كل صفحة مخصصة لنطاق واحد وتضم المعالم والكمبوندات والمخارج الحقيقية والتسعيرة وFAQs فريدة وصناديق خطوات إنقاذ وترابطاً داخلياً (`8–15` رابطاً في `<main>`).
    * **46 دليلاً فنياً وإرشادياً:** منها الـ 7 أدلة المضافة مؤخراً (مثل [car-transport-between-governorates.html](file:///D:/winch-hegazy/blog/car-transport-between-governorates.html) و[heavy-crane-winch-industrial-egypt.html](file:///D:/winch-hegazy/blog/heavy-crane-winch-industrial-egypt.html)).
* **الـ Schema وملفات الذكاء الاصطناعي والزحف:**
  * `AutoTowingService`, `EmergencyService`, `AutoRepair`, `LocalBusiness` مع `GeoCircle` (`25000m` حول كارفور العبور) + `FAQPage` + `BreadcrumbList` واحد + `Article` + `VideoObject`.
  * توليد [sitemap.xml](file:///D:/winch-hegazy/sitemap.xml) (`225` رابطاً)، [robots.txt](file:///D:/winch-hegazy/robots.txt) (يشمل بوتات AI)، [llms.txt](file:///D:/winch-hegazy/llms.txt)، [llms-full.txt](file:///D:/winch-hegazy/llms-full.txt)، وحزمة [indexnow_payload.json](file:///D:/winch-hegazy/seo/indexnow_payload.json).
  * **اجتياز فحص الجودة الآلي (`audit_winch_site.py`):** `225 pages -> ERRORS: 0, WARNINGS: 0`، و`0` صور مكسورة و`0` روابط `#anchor` مكسورة.

### 2. التصميم والتجربة المتجاوبة والخطوط العربية
* **مشكلة الخطوط العربية:** إلغاء `tracking-tight` وتثبيت `letter-spacing: 0 !important`, وزيادة `line-height` للعناوين (`1.5`) والمتن (`1.85`) وهواش الحروف الملونة المتدرجة لمنع تلاصق الكلمات العربية.
* **التصميم التفاعلي المخصص:**
  * قائمة موبايل الجانبية [Burger Menu Drawer](file:///D:/winch-hegazy/scripts/build_winch_helpers.py#L219-L253) (`<div id="mobile-drawer" role="dialog">` بطبقة `z-[70]`) وشريط طوارئ سفلي ملاصق (`bottom-0 inset-x-0`) + كبسولة طوارئ عائمة على الديسكتوب (`bottom-5 left-5`).
  * بطاقات خدمات بقلب ثلاثي الأبعاد (`3D Flip Cards` بوجه أمامي كريمي وخلفية سوداء عميقة `#090d16 -> #111827`), وصناديق خطوات مائلة (`3D Tilt Step Cards`) بأرقام مائية، وشريط صور متحرك بالسحب بالماوس بدون Scrollbar.
  * معرض وفيديوهات `#videos` بخلفية رمادية ساطعة متناسقة (`slate-100 -> slate-200`), وميثاق الشفافية بلون `#1e293b-#243249`.
* **المراجعة البصرية على المقاسات:** Desktop (`1440×900`)، Tablet (`768×1024`)، Mobile (`390×844`) بـ `0` تمرير أفقي (`overflow = 0`) و`0` تداخل في شريط العروض والهيدر.

### 3. تحسينات الأداء وGoogle PageSpeed Insights (`100 / 100 / 100 / 100` + `Agentic Browsing 3/3`)
* **النتيجة الفعلية المسجلة اليوم (`Dec 24, 2026, 7:25:46 AM` على `pagespeed.web.dev`):**
  * **Mobile:** Performance **`100`** | Accessibility **`100`** | Best Practices **`100`** | SEO **`100`** | Agentic Browsing **`3/3`** (`FCP: 1.0 s`, `LCP: 1.2 s`, `TBT: 0 ms`, `CLS: 0`, `Speed Index: 1.3 s`)
  * **Desktop:** Performance **`100`** | Accessibility **`100`** | Best Practices **`100`** | SEO **`100`** | Agentic Browsing **`3/3`** (`FCP: 0.3 s`, `LCP: 0.3 s`, `TBT: 0 ms`, `CLS: 0`, `Speed Index: 0.5 s`)
* **أهم التعديلات الهندسية التي حققت ذلك:**
  1. **الخطوط:** استضافة خطوط `Cairo` المتغيرة محلياً (`assets/fonts/cairo-arabic.woff2` و`cairo-latin.woff2`) مع `<link rel="preload" as="font">` و`font-display: optional` وإلغاء `fonts.googleapis.com` المسبب للـ Render-Blocking وتأرجح الـ CLS.
  2. **الـ CSS:** تقليص نطاق المسح في [tailwind.config.js](file:///D:/winch-hegazy/tailwind.config.js) وإخراج [styles.min.css](file:///D:/winch-hegazy/assets/css/styles.min.css) خفيفاً محملاً خارجياً لتجنب Long Task على الموبايل، مع إزالة `backdrop-blur-*` من الأشرطة الداكنة وتأجيل `IntersectionObserver` لبدء الـ scroll.
  3. **الصور (`0` بايت مهدرة):** تحويل اللوجو لـ `logo_sm.webp` (`3.9 KB` بدل `22.2 KB PNG`), وضغط `hero_rescue_mobile.webp` (`11.2 KB`) مع `preload` منفصل بالميديا (`max-width: 767px` vs `min-width: 768px`), وتوليد نسخ `assets/images/cards/` (`420×262`) و`assets/images/thumbs/` (`560×420`) وإضافة `fetchpriority="high"` و`preload_lcp` لصور كل المقالات، واستبعاد أي صور بها أرقام/شعارات منافسة.
  4. **Best Practices (`100`):** إرجاء تحميل `GTM-K723JPQV` لأول تفاعل (`pointerdown`/`touchstart`/`scroll`/`keydown`/`mousemove`) أو بعد `8` ثوانٍ مع بقاء `dataLayer` جاهزاً من الثانية `0`.
  5. **Accessibility (`100`) & Agentic (`3/3`):** ترقية تباين الأزرار (`bg-emerald-700`, `bg-orange-700`, `text-rescue-700`, `text-slate-600`)، ومطابقة `aria-label` للنص الظاهر، واستخدام `<div id="mobile-drawer" role="dialog">` بدلاً من `<aside role="dialog">`.

### 4. تجهيز حزمة التحويل `301` للموقع القديم (الملفات جاهزة ولم تُرفع للاستضافة بعد)
* تم فحص `awladhegazy.com` (تأكدنا أنه على **Hostinger `hPanel`**) وتم فحص 6 صور نظيفة منه واستخدامها بتصميمنا.
* تم تجهيز ملفات التحويل (مع إصلاح ترتيب `mod_rewrite` بالكامل):
  * [awladhegazy_301_redirect.htaccess](file:///D:/winch-hegazy/seo/awladhegazy_301_redirect.htaccess)
  * [awladhegazy_cloudflare_redirects.csv](file:///D:/winch-hegazy/seo/awladhegazy_cloudflare_redirects.csv)

---

## الجزء الثاني: الخطوات المتبقية (NOT DONE YET) على موقع `winchawladhegazy.com`

هذه القائمة مخصصة لاستكمالها لاحقاً حتى يتم التصدّر الكامل (تم إنجاز الخطوة 1 فقط حتى الآن):

- [x] **الخطوة 1:** رفع التعديلات النهائية على GitHub Pages والتحقق من أدائها حيّاً (`2bae9e9` — تم ✅).
- [ ] **الخطوة 2 (`301 Redirect` للموقع القديم `awladhegazy.com`):**
  * الدخول إلى **Hostinger `hPanel`** الخاصة بـ `awladhegazy.com` -> `public_html/.htaccess`.
  * نسخ محتوى [awladhegazy_301_redirect.htaccess](file:///D:/winch-hegazy/seo/awladhegazy_301_redirect.htaccess) في أعلى الملف + عمل **Purge All Cache** من `hcdn / Cache Manager` + اختبار رجوع `301 Moved Permanently` لـ `/` و`/car-transport/` + تجديد دومين `awladhegazy.com` سنة على الأقل.
- [ ] **الخطوة 3 (`Cloudflare` لـ `winchawladhegazy.com`):**
  * ربط DNS الدومين بـ **Cloudflare** وتفعيل قواعد **Redirect Rule (`301`)** لتحويل `/index.html` -> `/` و`/blog/index.html` -> `/blog/` و`www.` -> بدون `www`، وتفعيل `SSL Full Strict` و`Cache`.
- [ ] **الخطوة 4 (`Google Search Console` + `Change of Address`):**
  * تأكيد **Domain Property** في Search Console عبر DNS (ملف [googlecbf6409e07fc8111.html](file:///D:/winch-hegazy/googlecbf6409e07fc8111.html) مرفوع بالفعل).
  * إرسال `sitemap.xml` (`225` رابطاً).
  * تنفيذ **`Settings -> Change of Address`** داخل Search Console الخاص بـ `awladhegazy.com` نحو `winchawladhegazy.com`.
  * عمل `Request Indexing` لأهم 10–15 صفحة مستهدفة.
- [ ] **الخطوة 5 (`IndexNow` + `Bing Webmaster Tools`):**
  * استيراد الموقع في Bing Webmaster Tools وإرسال حزمة [indexnow_payload.json](file:///D:/winch-hegazy/seo/indexnow_payload.json) (تحمل المفتاح [3f8a92b104dc4a8e99b2e7fa811c7694.txt](file:///D:/winch-hegazy/3f8a92b104dc4a8e99b2e7fa811c7694.txt)) لـ `api.indexnow.org`. *(ملحوظة عند التشغيل: أرسل ملف `seo/indexnow_payload.json` مباشرة لأن `scripts/instant_indexing_ping.py` به اسم الدومين الأقدم ويحتاج تحديث لو سيُعاد تشغيله).*
- [ ] **الخطوة 6 (ربط قياس `GTM-K723JPQV` و`GA4`):**
  * تفعيل Triggers & Tags داخل GTM لأحداث `phone_call_click` و`whatsapp_click` واختبارها في GA4 Realtime.
- [ ] **الخطوة 7 (`Google Business Profile` — خرائط جوجل):**
  * تثبيت الفئة `Towing service`، ساعات `24/7`، عنوان كارفور العبور، رقم `01032194206`، رابط `https://winchawladhegazy.com/`، نطاق التغطية، ونشر بوستات أسبوعية + تجميع تقييمات حقيقية متدرجة (`3–5` أسبوعياً تذكر المدينة والخدمة).
- [ ] **الخطوة 8 (الأدلة المصرية `NAP Citations` + السوشيال و`sameAs`):**
  * التسجيل بنفس البيانات حرفياً في `YellowPages مصر`، `ContactCars`، `Hatla2ee`، `YallaMotor`، `Dubizzle`، `2GIS`، `Bing Places`، `Apple Business Connect` + قناة YouTube وبوستات سوشيال + إضافة روابطها في مصفوفة `sameAs` داخل السكيما.
- [ ] **الخطوة 9 (الباك لينكس الآمنة ومقالات الضيف):**
  * نشر مقالات توعوية في مواقع/مدونات سيارات متخصصة بروابط طبيعية متنوعة النص (~50% براند، ~25% عام، ~25% منطقة) + روابط سياقية أحادية الاتجاه بدون بصمة أو تبادل متكرر.
- [ ] **الخطوة 10 (حلقة التحسين نصف الشهرية في Search Console):**
  * كل أسبوعين مراجعة الكلمات الموجودة في المراكز **`8–20`** وتعديل العناوين/الروابط الداخلية والمحتوى لدفعها لأعلى الصفحة الأولى.

---

## قواعد التنفيذ الإلزامية عند العمل على الموقع القادم (Next Site Rules)

1. **تصميم مختلف كلياً:** لا تكرر ألوان أو توزيعات أو تخطيط هذا الموقع؛ صمّم هوية بصرية وتفاعلية جديدة مناسبة للموقع القادم.
2. **مقالات جديدة 100% ومكتوبة من الصفر:** لا تنسخ أي نصوص أو مقالات من `winchawladhegazy.com` إلى الموقع الجديد؛ كل صفحة منطقه/دليل تُكتب بصياغة حصرية وبمعالم وشوارع وعبارات مختلفة.
3. **الالتزام الكامل بمعايير النجاح الموثقة هنا:** سرعة موبايل `>= 97–100`، Accessibility `100`، Best Practices `100`، SEO `100`، Agentic Browsing `3/3`، وصور WebP موثقة بدون أي أرقام منافسين.
