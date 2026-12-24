import os
import json
from build_winch_helpers import (
    DOMAIN,
    BRAND_NAME,
    PHONE,
    PHONE_DISPLAY,
    PHONE_TEL,
    PHONE_ALT,
    WHATSAPP_LINK,
    MAPS_URL,
    ETA_RANGE,
    FOUNDING_YEAR,
    get_head,
    get_header,
    get_footer,
    get_map_section,
    generate_local_business_schema,
    generate_faq_schema,
    generate_breadcrumb_schema,
)

BASE_DIR = r"D:\winch-hegazy"
VIDEOS_DIR = os.path.join(BASE_DIR, "videos")
os.makedirs(VIDEOS_DIR, exist_ok=True)


def check_meta(slug: str, title: str, desc: str):
    if not (42 <= len(title) <= 62):
        raise ValueError(f"[{slug}] Title len={len(title)} out of [42..62]: {title}")
    if not (130 <= len(desc) <= 158):
        raise ValueError(f"[{slug}] Desc len={len(desc)} out of [130..158]: {desc}")
    if PHONE not in desc[:125]:
        raise ValueError(f"[{slug}] Phone {PHONE} missing in first 125 chars of desc: {desc}")


def render_faq_cards(faq_list, light=True):
    cards = []
    for i, (q, a) in enumerate(faq_list):
        open_attr = " open" if i == 0 else ""
        if light:
            cards.append(
                f"""<details class="card-light rounded-2xl p-5 group transition"{open_attr}>
          <summary class="font-black text-slate-900 text-sm sm:text-base cursor-pointer flex items-center justify-between gap-3 list-none">
            <span>{q}</span>
            <span class="text-amber-600 text-lg shrink-0 group-open:rotate-45 transition-transform">+</span>
          </summary>
          <p class="mt-3 pt-3 border-t border-slate-100 text-xs sm:text-sm text-slate-600 leading-relaxed">{a}</p>
        </details>"""
            )
        else:
            cards.append(
                f"""<details class="glass rounded-2xl p-5 border border-slate-800 group"{open_attr}>
          <summary class="font-black text-white text-sm sm:text-base cursor-pointer flex items-center justify-between gap-3 list-none">
            <span>{q}</span>
            <span class="text-amber-400 text-lg shrink-0 group-open:rotate-45 transition-transform">+</span>
          </summary>
          <p class="mt-3 pt-3 border-t border-slate-800 text-xs sm:text-sm text-slate-300 leading-relaxed">{a}</p>
        </details>"""
            )
    return "\n        ".join(cards)


def calculator_and_form_js():
    return f"""
  <script>
    (function(){{
      var currentCar = 'sedan';
      var priceMap = {{
        sedan: {{
          same: '750 - 950 ج.م',
          center: '950 - 1,250 ج.م',
          home: '1,250 - 1,650 ج.م',
          cross: 'تبدأ من 1,800 ج.م'
        }},
        suv: {{
          same: '850 - 1,050 ج.م',
          center: '1,100 - 1,450 ج.م',
          home: '1,450 - 1,950 ج.م',
          cross: 'تبدأ من 2,200 ج.م'
        }},
        heavy: {{
          same: '1,200 - 1,650 ج.م',
          center: '1,650 - 2,200 ج.م',
          home: '2,200 - 3,000 ج.م',
          cross: 'تبدأ من 3,200 ج.م'
        }}
      }};

      window.selectCarType = function(type, btn) {{
        if (!priceMap[type]) return;
        currentCar = type;
        document.querySelectorAll('.car-btn').forEach(function(b) {{
          b.className = 'car-btn py-2.5 px-3 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold text-xs border border-slate-300 transition';
        }});
        if (btn) {{
          btn.className = 'car-btn py-2.5 px-3 rounded-xl bg-amber-500 text-slate-950 font-black text-xs border border-amber-600 shadow-sm transition';
        }}
        window.calculateTowPrice();
      }};

      window.calculateTowPrice = function() {{
        var zoneEl = document.getElementById('zone-select');
        var priceEl = document.getElementById('estimated-price');
        if (!zoneEl || !priceEl) return;
        var val = zoneEl.value || 'same';
        priceEl.textContent = (priceMap[currentCar] && priceMap[currentCar][val]) || '750 - 950 ج.م';
        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push({{ event: 'calculator_update', car_type: currentCar, route_zone: val }});
      }};

      var form = document.getElementById('quick-dispatch-form');
      if (form) {{
        form.addEventListener('submit', function(e) {{
          e.preventDefault();
          var name = (document.getElementById('req-name') || {{}}).value || 'عميل طوارئ';
          var phone = (document.getElementById('req-phone') || {{}}).value || '';
          var loc = (document.getElementById('req-location') || {{}}).value || 'مدينة العبور / الدائري';
          var car = (document.getElementById('req-car') || {{}}).value || 'سيارة ملاكي';
          var cleanPhone = phone.replace(/[^0-9+]/g, '');
          var statusEl = document.getElementById('req-status');
          if (cleanPhone.length < 10) {{
            if (statusEl) {{
              statusEl.textContent = 'برجاء كتابة رقم موبايل مصري صحيح للتواصل الفوري معك.';
              statusEl.className = 'text-xs font-bold text-rescue-700 mt-2 block';
            }}
            return;
          }}
          var msg = 'طلب ونش إنقاذ فوري - الاسم: ' + name + ' | الموبايل: ' + cleanPhone + ' | الموقع: ' + loc + ' | المركبة: ' + car;
          var url = 'https://wa.me/201032194206?text=' + encodeURIComponent(msg);
          if (statusEl) {{
            statusEl.innerHTML = 'تم تجهيز طلبك الفوري! يتم فتح واتساب غرفة العمليات، أو اتصل مباشرة على <a href="tel:{PHONE}" class="underline font-black text-rescue-700" dir="ltr">{PHONE_DISPLAY}</a>.';
            statusEl.className = 'text-xs font-bold text-emerald-700 mt-2 block bg-emerald-50 border border-emerald-200 p-2.5 rounded-xl';
          }}
          window.dataLayer = window.dataLayer || [];
          window.dataLayer.push({{ event: 'quick_dispatch_submit', area: loc, vehicle: car }});
          window.open(url, '_blank', 'noopener,noreferrer');
        }});
      }}

      var gpsBtn = document.getElementById('btn-detect-gps');
      if (gpsBtn) {{
        gpsBtn.addEventListener('click', function() {{
          var locInput = document.getElementById('req-location');
          var gpsNote = document.getElementById('gps-note');
          if (!navigator.geolocation) {{
            if (gpsNote) {{
              gpsNote.textContent = 'المتصفح لا يدعم التحديد التلقائي؛ اكتب اسم منطقتك أو الشارع يدوياً.';
              gpsNote.className = 'text-[11px] font-bold text-amber-700 mt-1 block';
            }}
            return;
          }}
          gpsBtn.disabled = true;
          var oldTxt = gpsBtn.textContent;
          gpsBtn.textContent = 'جاري التقاط موقعك...';
          navigator.geolocation.getCurrentPosition(
            function(pos) {{
              var lat = pos.coords.latitude.toFixed(6);
              var lng = pos.coords.longitude.toFixed(6);
              if (locInput) locInput.value = 'https://maps.google.com/?q=' + lat + ',' + lng;
              if (gpsNote) {{
                gpsNote.textContent = '✓ تم التقاط إحداثيات الـ GPS بدقة وإدراج رابط الخريطة!';
                gpsNote.className = 'text-[11px] font-bold text-emerald-700 mt-1 block';
              }}
              gpsBtn.textContent = '✓ تم التحديد';
              gpsBtn.disabled = false;
            }},
            function() {{
              if (gpsNote) {{
                gpsNote.textContent = 'تعذر الوصول للـ GPS (أو لم يُمنح الإذن) — اكتب اسم المنطقة وسنصلك فوراً.';
                gpsNote.className = 'text-[11px] font-bold text-amber-700 mt-1 block';
              }}
              gpsBtn.textContent = oldTxt;
              gpsBtn.disabled = false;
            }},
            {{ enableHighAccuracy: true, timeout: 7000 }}
          );
        }});
      }}
    }})();
  </script>"""


def calculator_section_html(show_form: bool = True):
    form_col = (
        f"""
        <!-- Quick Dispatch Callback / WhatsApp Form -->
        <div class="card-light rounded-3xl p-6 sm:p-7 space-y-4">
          <div class="flex items-center justify-between gap-2 border-b border-slate-100 pb-3">
            <div>
              <span class="text-[11px] font-black text-rescue-700 uppercase tracking-wide">استدعاء سريع خلال 30 ثانية</span>
              <h3 class="text-xl font-black text-slate-900">أرسل موقعك ليتحرك أقرب ونش فوراً</h3>
            </div>
            <span class="w-10 h-10 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center text-xl">🚑</span>
          </div>
          <form id="quick-dispatch-form" class="space-y-3" novalidate>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label for="req-name" class="block text-xs font-bold text-slate-700 mb-1">الاسم</label>
                <input id="req-name" type="text" placeholder="مثال: م. محمد أحمد" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none">
              </div>
              <div>
                <label for="req-phone" class="block text-xs font-bold text-slate-700 mb-1">رقم الموبايل *</label>
                <input id="req-phone" type="tel" required placeholder="010xxxxxxxx" dir="ltr" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none text-right">
              </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <div class="flex items-center justify-between gap-1 mb-1">
                  <label for="req-location" class="block text-xs font-bold text-slate-700">مكان العطل أو المنطقة</label>
                  <button type="button" id="btn-detect-gps" class="text-[11px] font-black text-emerald-700 hover:text-emerald-800 underline">📍 حدد موقعي GPS</button>
                </div>
                <input id="req-location" type="text" placeholder="مثال: كارفور العبور / الدائري" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none">
                <span id="gps-note" class="hidden" aria-live="polite"></span>
              </div>
              <div>
                <label for="req-car" class="block text-xs font-bold text-slate-700 mb-1">نوع السيارة / الحمولة</label>
                <select id="req-car" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-900 focus:border-amber-500 focus:outline-none">
                  <option value="سيارة ملاكي / سيدان">سيارة ملاكي / سيدان</option>
                  <option value="دفع رباعي SUV / جيب">دفع رباعي SUV / جيب</option>
                  <option value="سيارة منخفضة / سبور / كهربائية">سيارة منخفضة / سبور / كهربائية</option>
                  <option value="نقل تجاري / جامبو / ربع نقل">نقل تجاري / جامبو / ربع نقل</option>
                  <option value="كلارك / لودر / معدة ثقيلة">كلارك / لودر / معدة ثقيلة</option>
                </select>
              </div>
            </div>
            <button type="submit" class="w-full py-3.5 px-5 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-sm shadow-md transition flex items-center justify-center gap-2">
              <span>💬 تأكيد وإرسال الطلب لغرفة العمليات</span>
            </button>
            <div id="req-status" class="hidden" aria-live="polite"></div>
          </form>
          <p class="text-[11px] text-slate-600 text-center">
            للحالات الحرجة على الطرق السريعة يفضل الاتصال المباشر بالخط الساخن <a href="tel:{PHONE}" class="font-black text-rescue-700 underline" dir="ltr">{PHONE_DISPLAY}</a>.
          </p>
        </div>"""
        if show_form
        else ""
    )

    grid_cls = "lg:grid-cols-2" if show_form else "max-w-2xl mx-auto"
    return f"""
  <!-- Light High-Contrast Quote Calculator & Instant Dispatch -->
  <section id="calculator" class="py-14 bg-slate-100 border-y border-slate-200">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-10">
        <span class="px-3 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-800 border border-amber-300 inline-block mb-2">حاسبة التكلفة والطلب الفوري</span>
        <h2 class="text-2xl sm:text-3xl font-black text-slate-900">احسب تكلفة ونش الإنقاذ بدقة قبل التحرك</h2>
        <p class="text-slate-600 text-xs sm:text-sm mt-2">تسعيرة شفافة ثابتة تمنع الاستغلال • بدون إكرامية إجبارية • خصم <strong class="text-rescue-700">50% بكود HEGAZY50</strong></p>
      </div>

      <div class="grid grid-cols-1 {grid_cls} gap-8 items-stretch">
        <!-- Calculator Card -->
        <div class="card-light rounded-3xl p-6 sm:p-7 flex flex-col justify-between space-y-5">
          <div class="space-y-4">
            <div>
              <div class="text-xs font-black text-slate-700 mb-2">1. اختر فئة المركبة المطلوب سحبها:</div>
              <div class="grid grid-cols-3 gap-2">
                <button type="button" onclick="selectCarType('sedan', this)" class="car-btn py-2.5 px-3 rounded-xl bg-amber-500 text-slate-950 font-black text-xs border border-amber-600 shadow-sm transition">
                  🚗 ملاكي / هاتشباك
                </button>
                <button type="button" onclick="selectCarType('suv', this)" class="car-btn py-2.5 px-3 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold text-xs border border-slate-300 transition">
                  🚙 دفع رباعي SUV
                </button>
                <button type="button" onclick="selectCarType('heavy', this)" class="car-btn py-2.5 px-3 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold text-xs border border-slate-300 transition">
                  🚜 نقل / معدات
                </button>
              </div>
            </div>

            <div>
              <label for="zone-select" class="block text-xs font-black text-slate-700 mb-2">2. حدد مسار ونطاق السحب:</label>
              <select id="zone-select" onchange="calculateTowPrice()" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-3 text-sm font-bold text-slate-900 focus:border-amber-500 focus:outline-none">
                <option value="same">سحب داخلي بنفس الحي أو مدينة العبور (حتى 10 كم)</option>
                <option value="center">من العبور إلى السلام / الحرفيين / الشروق / مصر الجديدة</option>
                <option value="home">مسار متوسط (التجمع / المعادي / أكتوبر / الهرم عبر الدائري)</option>
                <option value="cross">طرق صحراوية وسفر بين المحافظات (سويس / سخنة / إسكندرية)</option>
              </select>
            </div>
          </div>

          <div class="rounded-2xl bg-slate-900 text-white p-5 flex flex-col sm:flex-row items-center justify-between gap-4">
            <div>
              <span class="text-[11px] text-amber-300 font-bold block">التكلفة التقديرية المعتمدة:</span>
              <div id="estimated-price" class="text-2xl sm:text-3xl font-black text-white mt-0.5">750 - 950 ج.م</div>
              <span class="text-[11px] text-emerald-400 font-bold">✓ السعر الصافي يؤكد بالاتصال ولا يتغير عند الوصول</span>
            </div>
            <a href="tel:{PHONE}" data-track="calc-call" class="w-full sm:w-auto px-5 py-3 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm shadow-lg text-center shrink-0 hover:brightness-110 transition">
              📞 تثبيت السعر والطلب
            </a>
          </div>
        </div>
        {form_col}
      </div>
    </div>
  </section>"""


def build_homepage():
    title = "ونش إنقاذ العبور وشرق القاهرة | وصول 10 دقائق - أولاد حجازي"
    desc = f"أسرع ونش إنقاذ في العبور وشرق القاهرة والدائري خلال 10 دقائق بدون إكرامية. اتصل الآن {PHONE_DISPLAY} على مدار 24 ساعة أو أرسل موقعك واتساب فوراً."
    check_meta("index.html", title, desc)
    url = f"{DOMAIN}/"

    faqs = [
        ("كم يستغرق وصول ونش إنقاذ أولاد حجازي في العبور وشرق القاهرة؟",
         "بفضل تمركزنا الرئيسي أمام كارفور العبور وجولف سيتي عند تقاطع الدائري وطريق الإسماعيلية، يتراوح متوسط زمن الوصول الفعلي بين 8 إلى 12 دقيقة في العبور، السلام، الحرفيين، الشروق، مصر الجديدة، ومدينة نصر."),
        ("هل تتعرض السيارات الفاخرة أو الرياضية المهبطة لأي احتكاك أثناء الرفع؟",
         "نهائياً؛ نستخدم طبالي هيدروليكية كاملة النزول بزاوية تحميل منخفضة (Full Hydraulic Flatbed) تلامس الأرض بالكامل، مع تثبيت الإطارات بأحزمة مطاطية فقط دون لمس الإكصدامات أو الشاسيه."),
        ("كم سعر ونش إنقاذ السيارات وكيف تضمنون عدم الاستغلال وقت الطوارئ؟",
         "تبدأ تكلفة السحب الداخلي في نفس النطاق من 750 ج.م، ويتم الاتفاق على السعر الإجمالي النهائي مع غرفة العمليات عبر الهاتف قبل تحرك الونش مع منع أي إكرامية إجبارية للسائق."),
        ("هل تغطون الطرق السريعة والمحافظات خارج نطاق العبور والقاهرة الكبرى؟",
         "نعم، بجانب تمركزنا الأساسي في نطاق 25 كم حول العبور وشرق القاهرة، تغطي وحداتنا الطريق الدائري والأوسطي وطريق السويس والإسماعيلية والإسكندرية الصحراوي وكافة محافظات مصر 24 ساعة."),
        ("هل يمكن طلب ونش لسيارة عالقة داخل جراج سفلي (بدروم) أو سيارة كهربائية؟",
         "نعم، نوفر وحدات إنقاذ منخفضة الارتفاع مخصصة لسحب السيارات المعطلة من البدرومات والجراجات الضيقة، بالإضافة إلى خبرة تامة في نقل السيارات الكهربائية والهايبرد بوضع التحميل الكامل على الطبلية."),
        ("ما وسائل الدفع المتاحة وهل الخدمة متوفرة في الأعياد والفجر؟",
         "الخدمة متاحة 24 ساعة طوال 365 يوماً بما في ذلك الفجر والعطلات الرسمية. ونقبل الدفع كاش، فودافون كاش، أورنج/اتصالات كاش، إنستاباي (InstaPay)، والتحويلات البنكية."),
    ]

    video_objects = [
        {
            "@type": "VideoObject",
            "name": "سحب سيارة سوبر كار لامبورجيني ليلاً بأوناش أولاد حجازي",
            "description": "توثيق ميداني لتحميل سيارة لامبورجيني منخفضة ليلاً على ونش هيدروليكي مسطح بدون خدش.",
            "thumbnailUrl": f"{DOMAIN}/assets/images/poster_lamborghini_night.webp",
            "uploadDate": "2026-11-06T20:00:00+02:00",
            "contentUrl": f"{DOMAIN}/assets/videos/hegazy_lamborghini_vip_night.mp4",
            "embedUrl": f"{DOMAIN}/videos/lamborghini-night-rescue.html",
        },
        {
            "@type": "VideoObject",
            "name": "تحميل ونقل لودر كاتربيلر CAT 930 نهاراً - أوناش أولاد حجازي",
            "description": "استعراض قدرات الأوناش الهيدروليكية في نقل المعدات الثقيلة واللوادر للمشروعات.",
            "thumbnailUrl": f"{DOMAIN}/assets/images/poster_caterpillar_loader.webp",
            "uploadDate": "2026-11-06T20:30:00+02:00",
            "contentUrl": f"{DOMAIN}/assets/videos/hegazy_caterpillar_loader_day.mp4",
            "embedUrl": f"{DOMAIN}/videos/caterpillar-loader-transport.html",
        },
        {
            "@type": "VideoObject",
            "name": "إنقاذ ونقل سيارة نقل تجاري بحمولتها ليلاً",
            "description": "تأمين شاحنة بضائع على الطريق السريع ليلاً بأضواء تحذيرية وسحبها بحمولتها دون تفريغ.",
            "thumbnailUrl": f"{DOMAIN}/assets/images/poster_commercial_pickup.webp",
            "uploadDate": "2026-11-06T21:00:00+02:00",
            "contentUrl": f"{DOMAIN}/assets/videos/hegazy_commercial_pickup_night.mp4",
            "embedUrl": f"{DOMAIN}/videos/commercial-truck-rescue.html",
        },
    ]

    reviews = [
        ("★★★★★", "إنقاذ ليلي موثق", "تعطلت سيارتي بعد منتصف الليل قرب كارفور العبور على طريق الإسماعيلية، وصل ونش أولاد حجازي خلال 10 دقائق تماماً. تعامل السائق كان محترماً جداً والسعر مطابق لما اتفقنا عليه في المكالمة بدون طلب إكرامية.", "م. أحمد ممدوح", "سحب ملاكي — العبور وطريق الإسماعيلية", "منذ أسبوع"),
        ("★★★★★", "سيارة رياضية VIP", "كانت عندي سيارة كوبرا وبورش منخفضة ومحتاج أنقلها للتوكيل في شرق القاهرة. الطبلية الهيدروليكية نزلت لمستوى الأرض وتم التثبيت بأربطة الإطارات المطاطية بأمان كامل دون أي احتكاك.", "كابتن حسام إبراهيم", "نقل سيارة رياضية — التجمع ومصر الجديدة", "منذ أسبوعين"),
        ("★★★★★", "معدات ومصانع", "تعاملنا مع أوناش أولاد حجازي في نقل كلارك ومعدات من المنطقة الصناعية بالعبور إلى موقع بالعاصمة الإدارية. التزام في المواعيد وتثبيت محكم بجنازير أمان وسعر ممتاز للمشروعات.", "الحاج رجب النجار", "نقل كلارك ومعدات — صناعية العبور والعاصمة", "منذ شهر"),
    ]

    review_cards = "\n".join(
        f"""
        <div class="card-light rounded-3xl p-6 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <div class="text-amber-500 text-sm tracking-wider">{stars}</div>
              <span class="text-[11px] font-black text-emerald-700 bg-emerald-50 px-2.5 py-0.5 rounded-full border border-emerald-200">{tag}</span>
            </div>
            <p class="text-slate-700 text-xs sm:text-sm leading-relaxed">"{quote}"</p>
          </div>
          <div class="pt-3 border-t border-slate-100 flex items-center justify-between text-xs">
            <div>
              <strong class="text-slate-900 block">{author}</strong>
              <span class="text-slate-600 text-[11px]">{loc}</span>
            </div>
            <span class="text-slate-600 text-[11px]">{age}</span>
          </div>
        </div>"""
        for stars, tag, quote, author, loc, age in reviews
    )

    services_preview = [
        ("سيارات الملاكي والفاخرة والكهربائية", "سطحات هيدروليكية كاملة النزول بأربطة كاوتش تحمي الشاسيه والإكصدامات الرياضية وبطاريات الـ EV.", "hegazy_lamborghini_night.webp", "/services.html#private-cars"),
        ("طوارئ الطريق الدائري والطرق السريعة", "تمركز لحظي في مطالع الدائري وطريق الإسماعيلية والسويس مع تأمين ضوئي ليلي لموقع العطل.", "hegazy_highway_isuzu_patrol.webp", "/services.html#highways"),
        ("إنقاذ سيارات الحوادث والانقلاب", "أوناش رافعة وونش سحب مزدوج لاستخراج المركبات العالقة في الحفر أو المحاور ونقلها لأقرب ورشة.", "hegazy_orange_truck_porsche.webp", "/services.html#accidents"),
        ("السحب من الجراجات والبدرومات", "وحدات منخفضة السقف تدخل جراجات المولات والكمبوندات الضيقة دون المساس بارتفاع الأبواب.", "hegazy_cupra_rear.webp", "/services.html#underground"),
        ("نقل الكلاركات واللوادر والمعدات", "طبالي مقواة حتى 15 طن لنقل الكلاركات والبوب كات ومعدات المصانع بالمنطقة الصناعية في العبور.", "hegazy_red_truck_branding.webp", "/services.html#heavy-machinery"),
        ("الجامبو والنقل التجاري والكرفانات", "سحب سيارات البضائع بحمولتها دون تفريغ، ونقل الفود تراك والكرفانات والجولف كارت على طبالي ممتدة.", "hegazy_night_commercial_pickup.webp", "/services.html#commercial-pickups"),
    ]

    service_cards_html = "\n".join(
        f"""
        <article class="card-light rounded-3xl overflow-hidden flex flex-col justify-between group hover:-translate-y-1 transition-all duration-300">
          <div>
            <div class="aspect-[16/10] bg-slate-900 overflow-hidden relative">
              <img src="assets/images/cards/{img}" alt="{s_title} — أوناش إنقاذ أولاد حجازي" width="520" height="325" loading="lazy" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500">
            </div>
            <div class="p-5 space-y-2">
              <h3 class="text-base sm:text-lg font-black text-slate-900">{s_title}</h3>
              <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">{s_desc}</p>
            </div>
          </div>
          <div class="px-5 pb-5 pt-2 flex items-center justify-between gap-2 border-t border-slate-100">
            <a href="{link}" class="text-xs font-black text-amber-700 hover:text-rescue-700 transition">تفاصيل الخدمة ←</a>
            <a href="tel:{PHONE}" class="text-xs font-black text-rescue-700 hover:underline" dir="ltr">📞 {PHONE_DISPLAY}</a>
          </div>
        </article>"""
        for s_title, s_desc, img, link in services_preview
    )

    zone_links_obour = [
        ("ونش مدينة العبور (المقر)", "/blog/winch-obour-city.html", "5-8 دقائق"),
        ("صناعية العبور والكلاركات", "/blog/winch-obour-industrial-zone.html", "6-10 دقائق"),
        ("كارفور العبور وجولف سيتي", "/blog/winch-obour-golf-carfour.html", "5 دقائق"),
        ("العبور الجديدة وخط 10", "/blog/winch-obour-new-el-obour.html", "10 دقائق"),
        ("طريق الإسماعيلية الصحراوي", "/blog/winch-ismailia-desert-road.html", "8 دقائق"),
        ("الطريق الدائري (كل القطاعات)", "/blog/winch-daeri-cairo.html", "8-12 دقيقة"),
        ("مدينة الشروق وبدر والروبيكي", "/blog/winch-shorouk-badr.html", "10-12 دقيقة"),
        ("السلام والحرفيين والنهضة", "/blog/winch-salam-herfeyein-nahda.html", "7-10 دقائق"),
        ("الرحاب ومدينتي", "/blog/winch-rehab-madinaty.html", "10-14 دقيقة"),
        ("التجمع الخامس والقاهرة الجديدة", "/blog/winch-tagamoa-new-cairo.html", "10-15 دقيقة"),
        ("مدينة نصر ومصر الجديدة", "/blog/winch-nasr-city.html", "10-15 دقيقة"),
        ("مسطرد والخانكة وأبو زعبل", "/blog/winch-tenth-mostorod-khanka.html", "10-14 دقيقة"),
    ]
    zone_pills_1 = "\n".join(
        f"""<a href="{href}" class="card-light-soft hover:border-amber-500 rounded-2xl p-3.5 text-right flex items-center justify-between gap-2 group transition">
          <span class="text-xs sm:text-sm font-black text-slate-900 group-hover:text-rescue-700">{label}</span>
          <span class="text-[10px] font-bold bg-emerald-100 text-emerald-800 px-2 py-0.5 rounded-full shrink-0">{eta}</span>
        </a>"""
        for label, href, eta in zone_links_obour
    )

    zone_links_more = [
        ("القاهرة الشامل", "/blog/winch-enqaz-cairo.html"),
        ("العاصمة الإدارية الجديدة", "/blog/winch-new-capital.html"),
        ("المعادي والأوتوستراد", "/blog/winch-maadi.html"),
        ("المقطم والهضبة", "/blog/winch-mokattam.html"),
        ("وسط البلد والزمالك", "/blog/winch-downtown-cairo.html"),
        ("الشيخ زايد و6 أكتوبر", "/blog/winch-zayed-october.html"),
        ("الجيزة والهرم وفيصل", "/blog/winch-giza-haram.html"),
        ("طريق السويس الصحراوي", "/blog/winch-suez-desert-road.html"),
        ("العاشر من رمضان", "/blog/winch-10th-of-ramadan.html"),
        ("الدائري الأوسطي", "/blog/winch-middle-ring-road.html"),
        ("محور 26 يوليو", "/blog/winch-26-july-axis.html"),
        ("القطامية والعين السخنة", "/blog/winch-katameya-sokhna-road.html"),
        ("الإسكندرية والساحل الشمالي", "/blog/winch-alexandria-north.html"),
        ("دليل أرخص أسعار ونش بمصر", "/blog/ar5as-winch-enqaz-misr.html"),
        ("دليل أقرب ونش عبر GPS", "/blog/agrab-winch-qarib-meni.html"),
        ("كل المناطق والمقالات (206+)", "/coverage.html"),
    ]
    zone_pills_2 = "\n".join(
        f'<a href="{href}" class="px-3 py-2 rounded-xl bg-white border border-slate-300 hover:border-amber-500 hover:text-rescue-700 text-slate-800 font-bold text-xs transition text-center">{label}</a>'
        for label, href in zone_links_more
    )

    videos_cards = [
        ("سحب سيارة لامبورجيني هوراكان ليلاً بسطحة هيدروليكية", "تغطية عملية تأمين السوبر كار والسيارات المنخفضة بأربطة الإطارات المطاطية.", "hegazy_lamborghini_vip_night.mp4", "poster_lamborghini_night.webp", "/videos/lamborghini-night-rescue.html"),
        ("تحميل ونقل لودر كاتربيلر CAT 930 من المواقع والمصانع", "قدرة الأسطول الهيدروليكي في شحن اللوادر والمعدات الإنشائية بجنازير التثبيت.", "hegazy_caterpillar_loader_day.mp4", "poster_caterpillar_loader.webp", "/videos/caterpillar-loader-transport.html"),
        ("إنقاذ سيارة نقل بضائع محملة ليلاً دون تفريغ الحمولة", "تأمين طريق السفر بإضاءات تحذيرية وسحب الشاحنة التجارية بحمولتها كاملة.", "hegazy_commercial_pickup_night.mp4", "poster_commercial_pickup.webp", "/videos/commercial-truck-rescue.html"),
    ]
    videos_html = "\n".join(
        f"""
        <div class="bg-white rounded-3xl overflow-hidden border border-slate-200/90 shadow-md hover:shadow-xl transition-all flex flex-col justify-between">
          <div class="aspect-[9/16] max-h-[340px] bg-slate-900 overflow-hidden">
            <video controls playsinline preload="none" poster="assets/images/{poster}" class="w-full h-full object-cover">
              <source src="assets/videos/{mp4}" type="video/mp4">
            </video>
          </div>
          <div class="p-5 sm:p-6 space-y-3">
            <h3 class="text-sm sm:text-base font-black text-slate-900 leading-relaxed">{v_title}</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-loose">{v_desc}</p>
            <a href="{v_href}" class="inline-flex items-center gap-1.5 text-xs sm:text-sm font-black text-rescue-700 hover:text-amber-700 hover:underline pt-1">
              <span>مشاهدة تفاصيل العملية كاملة ←</span>
            </a>
          </div>
        </div>"""
        for v_title, v_desc, mp4, poster, v_href in videos_cards
    )

    gallery_photos = [
        ("hegazy_red_truck_branding.webp", "ونش هيدروليك أولاد حجازي يحمل كلارك بالعبور — 01032194206"),
        ("hegazy_dark_suv_night_flatbed.webp", "تحميل سيارة دفع رباعي فاخرة ليلاً على سطحة أولاد حجازي"),
        ("hegazy_crane_heavy_01032194206.webp", "ونش كرين ثقيل أولاد حجازي لرفع الشاحنات والمعدات — 01032194206"),
        ("hegazy_micro_ev_orange_flatbed.webp", "نقل سيارة كهربائية على سطحة أولاد حجازي البرتقالية"),
        ("hegazy_van_night_accident_rescue.webp", "إنقاذ سيارات الفان والتجاري ليلاً على المحاور السريعة"),
        ("hegazy_atv_quad_flatbed.webp", "نقل الدراجات الرباعية وسيارات الباجي على سطحة مسطحة"),
    ]
    gallery_html = "\n".join(
        f"""<figure class="rounded-2xl overflow-hidden border border-slate-300/80 bg-white shadow-sm aspect-[4/3]">
          <img src="assets/images/thumbs/{img}" alt="{alt}" width="560" height="420" loading="lazy" class="w-full h-full object-cover hover:scale-105 transition-transform duration-500">
        </figure>"""
        for img, alt in gallery_photos
    )

    html = f"""{get_head(title, desc, url, depth=0, preload_lcp="assets/images/hero_rescue_bg.webp", preload_lcp_mobile="assets/images/hero_rescue_mobile.webp")}
  {generate_local_business_schema(BRAND_NAME, desc, url, extra_nodes=video_objects)}
  {generate_faq_schema(faqs)}
</head>
{get_header("home", depth=0)}

  <main id="main-content">
    <!-- Authoritative Dark Hero Featuring Real Branded Tow Truck Photography -->
    <section class="relative bg-[#182234] text-white overflow-hidden border-b border-slate-700/80">
      <div class="absolute inset-0 pointer-events-none">
        <picture>
          <source media="(max-width: 767px)" srcset="assets/images/hero_rescue_mobile.webp">
          <img src="assets/images/hero_rescue_bg.webp" alt="ونش إنقاذ أولاد حجازي الهيدروليكي في العبور والدائري" width="1376" height="768" loading="eager" fetchpriority="high" class="w-full h-full object-cover object-left opacity-90">
        </picture>
        <div class="hidden md:block absolute inset-0 bg-gradient-to-l from-[#182234] via-[#182234]/88 to-transparent"></div>
        <div class="md:hidden absolute inset-0 bg-[#182234]/82"></div>
      </div>

      <div class="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 sm:py-16 lg:py-20 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <!-- Hero Primary Copy & Instant Actions -->
        <div class="lg:col-span-7 space-y-5 sm:space-y-6 text-center lg:text-right">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-amber-500/15 border border-amber-400/40 text-amber-300 text-xs font-black">
            <span class="radar-dot"></span>
            <span>نقطة ارتكاز العبور والدائري • وصول فعلي خلال {ETA_RANGE}</span>
          </div>

          <h1 class="text-2xl sm:text-4xl lg:text-[2.75rem] font-black text-white leading-[1.52] sm:leading-[1.48]">
            أسرع ونش إنقاذ <span class="hero-mixed-word">أولاد حجازي</span> في
            <span class="text-amber-300">مدينة العبور وشرق القاهرة والطريق الدائري</span>
            24 ساعة
          </h1>

          <p class="text-slate-200 text-sm sm:text-base lg:text-lg leading-loose max-w-2xl mx-auto lg:mx-0">
            أسطول <strong class="text-amber-300">أوناش إنقاذ أولاد حجازي</strong> (تأسس {FOUNDING_YEAR}) يوفر أوناشاً هيدروليكية مسطحة كاملة النزول لسحب السيارات الملاكي والفاخرة والكهربائية والمعدات الثقيلة بدون خدش، وبسعر متفق عليه مسبقاً <strong class="text-emerald-300">بدون إكرامية إجبارية</strong>.
          </p>

          <!-- Above-the-Fold Dual Conversion Buttons -->
          <div class="flex flex-col sm:flex-row items-center justify-center lg:justify-start gap-3 pt-1">
            <a href="tel:{PHONE}" data-track="hero-call" class="btn-shimmer w-full sm:w-auto px-7 py-3.5 rounded-2xl bg-gradient-to-r from-rescue-600 to-amber-500 hover:brightness-110 text-white font-black text-base shadow-xl glow-red transition flex items-center justify-center gap-2.5">
              <span>📞</span>
              <span>اطلب الونش فوراً: <span dir="ltr">{PHONE_DISPLAY}</span></span>
            </a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" data-track="hero-whatsapp" class="w-full sm:w-auto px-6 py-3.5 rounded-2xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-sm sm:text-base shadow-lg transition flex items-center justify-center gap-2">
              <span>💬</span>
              <span>إرسال اللوكيشن GPS واتساب</span>
            </a>
          </div>

          <!-- High-Trust Proof Counters -->
          <div class="grid grid-cols-3 gap-2.5 pt-2 max-w-xl mx-auto lg:mx-0 text-center">
            <div class="bg-slate-900/80 border border-slate-700/80 rounded-2xl p-2.5 sm:p-3">
              <div class="text-lg sm:text-2xl font-black text-amber-400">8 - 12 د</div>
              <div class="text-[11px] text-slate-300 font-bold">متوسط الوصول</div>
            </div>
            <div class="bg-slate-900/80 border border-slate-700/80 rounded-2xl p-2.5 sm:p-3">
              <div class="text-lg sm:text-2xl font-black text-emerald-400">0%</div>
              <div class="text-[11px] text-slate-300 font-bold">إكرامية إجبارية</div>
            </div>
            <div class="bg-slate-900/80 border border-slate-700/80 rounded-2xl p-2.5 sm:p-3">
              <div class="text-lg sm:text-2xl font-black text-white">24 / 7</div>
              <div class="text-[11px] text-slate-300 font-bold">تشغيل مستمر بالعام</div>
            </div>
          </div>
        </div>

        <!-- Hero Right/Left Fleet Visual Card -->
        <div class="lg:col-span-5 hidden sm:block">
          <div class="hero-float rounded-3xl bg-[#1e293b]/95 border border-amber-400/40 p-4 shadow-2xl space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-700 pb-2.5">
              <span class="text-emerald-400 flex items-center gap-1.5">
                <span class="radar-dot"></span>
                وحدات العبور وشرق القاهرة متاحة الآن
              </span>
              <button type="button" data-copy="HEGAZY50" class="px-2 py-0.5 rounded bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 font-black transition cursor-pointer">HEGAZY50 📋</button>
            </div>
            <div class="rounded-2xl overflow-hidden aspect-[16/9] bg-black">
              <img src="assets/images/cards/hero_cupra_16x9.webp" alt="نقل سيارة كوبرا على ونش أولاد حجازي المسطح في العبور" width="600" height="338" loading="eager" class="w-full h-full object-cover">
            </div>
            <div class="grid grid-cols-2 gap-2 text-xs">
              <div class="bg-[#0f172a]/85 border border-slate-700/80 rounded-xl p-2.5">
                <span class="text-slate-300 block text-[11px]">نقطة الارتكاز الأساسية:</span>
                <strong class="text-white">كارفور العبور والدائري</strong>
              </div>
              <div class="bg-[#0f172a]/85 border border-slate-700/80 rounded-xl p-2.5">
                <span class="text-slate-300 block text-[11px]">خطوط الطوارئ المعتمدة:</span>
                <strong class="text-amber-400" dir="ltr">{PHONE_DISPLAY} / {PHONE_ALT}</strong>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    {calculator_section_html(show_form=True)}

    <!-- Original Sunlit Hybrid 3D Dual-Tone Services Flip Cards -->
    <section class="py-16 bg-white border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="mixed-heading-group text-center max-w-3xl mx-auto mb-10">
          <span class="px-3 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-900 border border-amber-300 inline-block mb-3">تجربة تفاعلية • مرّر الماوس أو المس أي بطاقة</span>
          <h2 class="text-2xl sm:text-4xl font-black text-slate-900">
            خدمات <span class="mixed-title-word">أولاد حجازي</span> للإنقاذ السريع
          </h2>
          <div class="mixed-accent-bar"></div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div class="flip-card" tabindex="0">
            <div class="flip-card-inner">
              <div class="flip-face flip-face-front space-y-3.5 overflow-hidden">
                <div class="absolute top-0 inset-x-0 h-1.5 bg-gradient-to-r from-rescue-600 via-amber-500 to-orange-500"></div>
                <span class="text-[11px] font-black text-emerald-800 bg-emerald-50 border border-emerald-200 px-3 py-0.5 rounded-full">وصول 8 - 12 دقيقة</span>
                <div class="w-14 h-14 rounded-2xl bg-gradient-to-br from-amber-100 to-orange-100 border border-amber-300 text-orange-700 flex items-center justify-center shadow-sm">
                  <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l1.5-4.5A2 2 0 018.4 7h7.2a2 2 0 011.9 1.5L19 13m-14 0v5a1 1 0 001 1h1a1 1 0 001-1v-1h8v1a1 1 0 001 1h1a1 1 0 001-1v-5m-14 0h14M7.5 16h.01M16.5 16h.01"/></svg>
                </div>
                <h3 class="text-base sm:text-lg font-black text-slate-900">إنقاذ السيارات المعطلة</h3>
                <span class="text-xs font-black text-orange-700 bg-orange-50 border border-orange-200 px-3.5 py-1.5 rounded-xl">عرض المواصفات والطلب ↻</span>
              </div>
              <div class="flip-face flip-face-back space-y-3">
                <h4 class="text-base sm:text-lg font-black text-amber-300">سطحة هيدروليك كاملة النزول</h4>
                <p class="text-xs text-slate-200 leading-relaxed">رفع الملاكي والسبور والسيارات الكهربائية بأربطة كاوتش مبطنة دون خدش الشاسيه أو الإكصدامات.</p>
                <div class="flex flex-wrap items-center justify-center gap-2 pt-1">
                  <a href="tel:{PHONE}" class="px-4 py-2 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-xs shadow">📞 {PHONE_DISPLAY}</a>
                  <a href="/services.html#private-cars" class="px-3 py-2 rounded-xl bg-slate-800 border border-slate-600 text-amber-300 font-bold text-xs">التفاصيل ←</a>
                </div>
              </div>
            </div>
          </div>

          <div class="flip-card" tabindex="0">
            <div class="flip-card-inner">
              <div class="flip-face flip-face-front space-y-3.5 overflow-hidden">
                <div class="absolute top-0 inset-x-0 h-1.5 bg-gradient-to-r from-amber-500 via-orange-500 to-rescue-600"></div>
                <span class="text-[11px] font-black text-amber-900 bg-amber-50 border border-amber-200 px-3 py-0.5 rounded-full">خصم 50% بكود HEGAZY50</span>
                <div class="w-14 h-14 rounded-2xl bg-gradient-to-br from-amber-100 to-orange-100 border border-amber-300 text-orange-700 flex items-center justify-center shadow-sm">
                  <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 20l-5.447-2.724A1 1 0 013 16.382V5.618a1 1 0 011.447-.894L9 7m0 13l6-3m-6 3V7m6 10l4.553 2.276A1 1 0 0021 18.382V7.618a1 1 0 00-.553-.894L15 4m0 13V4m0 0L9 7"/></svg>
                </div>
                <h3 class="text-base sm:text-lg font-black text-slate-900">نقل سيارات بين المحافظات</h3>
                <span class="text-xs font-black text-orange-700 bg-orange-50 border border-orange-200 px-3.5 py-1.5 rounded-xl">عرض المواصفات والطلب ↻</span>
              </div>
              <div class="flip-face flip-face-back space-y-3">
                <h4 class="text-base sm:text-lg font-black text-amber-300">شحن فردي من الباب للباب</h4>
                <p class="text-xs text-slate-200 leading-relaxed">نقل السيارات الزيرو والمعطلة للإسكندرية، الساحل، السخنة، مدن القناة والصعيد بتأمين رباعي كامل.</p>
                <div class="flex flex-wrap items-center justify-center gap-2 pt-1">
                  <a href="tel:{PHONE}" class="px-4 py-2 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-xs shadow">📞 {PHONE_DISPLAY}</a>
                  <a href="/blog/intercity-car-shipping-egypt.html" class="px-3 py-2 rounded-xl bg-slate-800 border border-slate-600 text-amber-300 font-bold text-xs">التفاصيل ←</a>
                </div>
              </div>
            </div>
          </div>

          <div class="flip-card" tabindex="0">
            <div class="flip-card-inner">
              <div class="flip-face flip-face-front space-y-3.5 overflow-hidden">
                <div class="absolute top-0 inset-x-0 h-1.5 bg-gradient-to-r from-rescue-600 via-amber-500 to-emerald-500"></div>
                <span class="text-[11px] font-black text-rescue-700 bg-rescue-50 border border-rescue-200 px-3 py-0.5 rounded-full">دوريات 24 / 7</span>
                <div class="w-14 h-14 rounded-2xl bg-gradient-to-br from-amber-100 to-orange-100 border border-amber-300 text-orange-700 flex items-center justify-center shadow-sm">
                  <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
                </div>
                <h3 class="text-base sm:text-lg font-black text-slate-900">إنقاذ الطرق السريعة</h3>
                <span class="text-xs font-black text-orange-700 bg-orange-50 border border-orange-200 px-3.5 py-1.5 rounded-xl">عرض المواصفات والطلب ↻</span>
              </div>
              <div class="flip-face flip-face-back space-y-3">
                <h4 class="text-base sm:text-lg font-black text-amber-300">تأمين ليلي ونهاري للطوارئ</h4>
                <p class="text-xs text-slate-200 leading-relaxed">تمركز فوري على الدائري والإسماعيلية والسويس والأوسطي والصحراوي لتأمين العطل وسحبه خلال دقائق.</p>
                <div class="flex flex-wrap items-center justify-center gap-2 pt-1">
                  <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-4 py-2 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-xs shadow">💬 واتساب GPS</a>
                  <a href="/blog/winch-daeri-cairo.html" class="px-3 py-2 rounded-xl bg-slate-800 border border-slate-600 text-amber-300 font-bold text-xs">التفاصيل ←</a>
                </div>
              </div>
            </div>
          </div>

          <div class="flip-card" tabindex="0">
            <div class="flip-card-inner">
              <div class="flip-face flip-face-front space-y-3.5 overflow-hidden">
                <div class="absolute top-0 inset-x-0 h-1.5 bg-gradient-to-r from-orange-600 via-amber-500 to-rescue-600"></div>
                <span class="text-[11px] font-black text-slate-700 bg-slate-100 border border-slate-300 px-3 py-0.5 rounded-full">حمولة حتى 15 طن</span>
                <div class="w-14 h-14 rounded-2xl bg-gradient-to-br from-amber-100 to-orange-100 border border-amber-300 text-orange-700 flex items-center justify-center shadow-sm">
                  <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"/></svg>
                </div>
                <h3 class="text-base sm:text-lg font-black text-slate-900">الكلاركات والجراجات والجامبو</h3>
                <span class="text-xs font-black text-orange-700 bg-orange-50 border border-orange-200 px-3.5 py-1.5 rounded-xl">عرض المواصفات والطلب ↻</span>
              </div>
              <div class="flip-face flip-face-back space-y-3">
                <h4 class="text-base sm:text-lg font-black text-amber-300">معدات وبدرومات وتريلات</h4>
                <p class="text-xs text-slate-200 leading-relaxed">سحب من الجراجات الضيقة بالمولات، ونقل الكلاركات والكرفانات والربع نقل بحمولتها في صناعية العبور.</p>
                <div class="flex flex-wrap items-center justify-center gap-2 pt-1">
                  <a href="tel:{PHONE}" class="px-4 py-2 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-xs shadow">📞 {PHONE_DISPLAY}</a>
                  <a href="/services.html#heavy-machinery" class="px-3 py-2 rounded-xl bg-slate-800 border border-slate-600 text-amber-300 font-bold text-xs">التفاصيل ←</a>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Original Warm Sunlit 4-Step Interactive Rescue Process (Harmonious Palette, Watermark Numbers) -->
    <section class="py-16 bg-gradient-to-b from-slate-50 via-white to-amber-50/40 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="mixed-heading-group text-center max-w-3xl mx-auto mb-10">
          <span class="px-3 py-1 rounded-full text-xs font-black bg-orange-100 text-orange-800 border border-orange-300 inline-block mb-2">منهجية العمل المعتمدة</span>
          <h2 class="text-2xl sm:text-4xl font-black text-slate-900">
            خطوات وصول <span class="mixed-title-word">ونش الإنقاذ</span> إليك
          </h2>
          <div class="mixed-accent-bar"></div>
          <p class="text-xs sm:text-sm text-slate-600 mt-3">تنظيم دقيق يختصر وقت الانتظار ويحفظ سيارتك والفتيس بدون إكرامية</p>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <div class="step-tilt-card p-6 border-r-4 border-r-orange-500">
            <span class="watermark-num" aria-hidden="true">01</span>
            <div class="relative z-10 space-y-3">
              <div class="flex items-center gap-3">
                <div class="w-11 h-11 rounded-2xl bg-gradient-to-br from-orange-500 to-rescue-600 text-white flex items-center justify-center shadow">
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"/></svg>
                </div>
                <span class="text-[11px] font-black text-orange-700 bg-white border border-orange-200 px-2.5 py-0.5 rounded-full">الخطوة الأولى</span>
              </div>
              <h3 class="text-base sm:text-lg font-black text-slate-900">الاتصال وتحديد اللوكيشن</h3>
              <p class="text-xs text-slate-600 leading-relaxed">بمجرد اتصالك على خط الطوارئ ومشاركة موقعك بالـ GPS، نؤكد التكلفة الصافية ونوجه أقرب وحدة فوراً.</p>
            </div>
          </div>

          <div class="step-tilt-card p-6 border-r-4 border-r-amber-500">
            <span class="watermark-num" aria-hidden="true">02</span>
            <div class="relative z-10 space-y-3">
              <div class="flex items-center gap-3">
                <div class="w-11 h-11 rounded-2xl bg-gradient-to-br from-amber-500 to-orange-600 text-white flex items-center justify-center shadow">
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                </div>
                <span class="text-[11px] font-black text-orange-700 bg-white border border-orange-200 px-2.5 py-0.5 rounded-full">الخطوة الثانية</span>
              </div>
              <h3 class="text-base sm:text-lg font-black text-slate-900">الوصول السريع (8–12 د)</h3>
              <p class="text-xs text-slate-600 leading-relaxed">تصل دوريتنا من ارتكاز العبور والدائري خلال دقائق وتؤمن محيط السيارة بالإضاءات والمثلث التحذيري.</p>
            </div>
          </div>

          <div class="step-tilt-card p-6 border-r-4 border-r-rescue-600">
            <span class="watermark-num" aria-hidden="true">03</span>
            <div class="relative z-10 space-y-3">
              <div class="flex items-center gap-3">
                <div class="w-11 h-11 rounded-2xl bg-gradient-to-br from-rescue-600 to-orange-500 text-white flex items-center justify-center shadow">
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/></svg>
                </div>
                <span class="text-[11px] font-black text-orange-700 bg-white border border-orange-200 px-2.5 py-0.5 rounded-full">الخطوة الثالثة</span>
              </div>
              <h3 class="text-base sm:text-lg font-black text-slate-900">الرفع الآمن (فلات بيد)</h3>
              <p class="text-xs text-slate-600 leading-relaxed">تلامس الطبلية الهيدروليك الأرض بالكامل لرفع سيارتك دون سحب أرضي لحماية الفتيس والعفشة.</p>
            </div>
          </div>

          <div class="step-tilt-card p-6 border-r-4 border-r-emerald-600">
            <span class="watermark-num" aria-hidden="true">04</span>
            <div class="relative z-10 space-y-3">
              <div class="flex items-center gap-3">
                <div class="w-11 h-11 rounded-2xl bg-gradient-to-br from-emerald-600 to-amber-500 text-white flex items-center justify-center shadow">
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/></svg>
                </div>
                <span class="text-[11px] font-black text-orange-700 bg-white border border-orange-200 px-2.5 py-0.5 rounded-full">الخطوة الرابعة</span>
              </div>
              <h3 class="text-base sm:text-lg font-black text-slate-900">التسليم لمركز الصيانة</h3>
              <p class="text-xs text-slate-600 leading-relaxed">تُسلم السيارة أمام التوكيل أو الورشة أو منزلك بنفس التسعيرة المتفق عليها بدون أي إكرامية.</p>
            </div>
          </div>
        </div>

        <div class="text-center mt-9">
          <a href="tel:{PHONE}" data-track="process-call" class="btn-shimmer inline-flex items-center gap-2.5 px-8 py-3.5 rounded-2xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm sm:text-base shadow-xl glow-red hover:brightness-110 transition">
            <span>📞 اطلب أقرب ونش الآن:</span>
            <span dir="ltr">{PHONE_DISPLAY}</span>
          </a>
        </div>
      </div>
    </section>

    <!-- Light Section: 6 Specialized Recovery Services -->
    <section class="py-16 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-10">
          <div>
            <span class="px-3 py-1 rounded-full text-xs font-black bg-rescue-50 text-rescue-700 border border-rescue-200 inline-block mb-2">حلول سحب وإنقاذ متخصصة</span>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-900">خدمات أوناش إنقاذ أولاد حجازي المعتمدة</h2>
            <p class="text-slate-600 text-xs sm:text-sm mt-1">مجهزون لكافة فئات المركبات والمعدات دون أي خدش أو مجازفة بالعفشة والفتيس.</p>
          </div>
          <a href="/services.html" class="px-5 py-2.5 rounded-xl bg-slate-900 hover:bg-slate-800 text-white font-black text-xs transition self-start md:self-auto">
            عرض جميع الخدمات (11 خدمة) ←
          </a>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {service_cards_html}
        </div>
      </div>
    </section>

    <!-- Light Soft Section: Obour 25km Radius Cluster & National Corridors -->
    <section class="py-16 bg-slate-50 border-t border-slate-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-10">
        <div class="text-center max-w-3xl mx-auto space-y-2 mixed-heading-group">
          <span class="px-3 py-1 rounded-full text-xs font-black bg-emerald-100 text-emerald-800 border border-emerald-200 inline-block">تركيز ميداني حول العبور وشرق القاهرة</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-900">نطاق الوصول السريع <span class="mixed-title-word">(دائرة 25 كم من كارفور العبور)</span></h2>
          <p class="text-slate-600 text-xs sm:text-sm">انقر على منطقتك للوصول إلى نقطة التمركز المباشرة، أهم الشوارع المغطاة، والتسعيرة المحلية.</p>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
          {zone_pills_1}
        </div>

        <div class="card-light rounded-3xl p-6 sm:p-8 space-y-4">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <h3 class="text-lg sm:text-xl font-black text-slate-900">تغطية القاهرة الكبرى والطرق السريعة والمحافظات</h3>
            <a href="/coverage.html" class="text-xs font-black text-amber-700 hover:underline">تصفح دليل 213+ منطقة ومقالة ←</a>
          </div>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
            {zone_pills_2}
          </div>
        </div>
      </div>
    </section>

    <!-- Original Sunlit Drag-to-Scroll Areas & Corridors Shelf (No Scrollbar, Mouse Drag + Arrows) -->
    <section class="py-14 bg-white border-t border-slate-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-6">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
          <div class="mixed-heading-group space-y-1">
            <span class="px-3 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-900 border border-amber-300 inline-block">تصفح تفاعلي بالصور • اسحب بالماوس يميناً ويساراً</span>
            <h2 class="text-xl sm:text-3xl font-black text-slate-900">أدلة ومحاور <span class="mixed-title-word">أولاد حجازي</span> بالصور</h2>
            <p class="text-xs text-slate-600">اضغط واسحب بالماوس فوق البطاقات أو استخدم الأسهم لاستعراض أبرز مناطق العبور والدائري</p>
          </div>
          <div class="flex items-center gap-2 shrink-0 self-start sm:self-auto">
            <button type="button" id="carousel-next" aria-label="تحريك لليمين" class="w-10 h-10 rounded-full bg-slate-100 hover:bg-amber-500 hover:text-slate-950 text-slate-800 border border-slate-300 font-black flex items-center justify-center transition shadow-sm">→</button>
            <button type="button" id="carousel-prev" aria-label="تحريك لليسار" class="w-10 h-10 rounded-full bg-slate-100 hover:bg-amber-500 hover:text-slate-950 text-slate-800 border border-slate-300 font-black flex items-center justify-center transition shadow-sm">←</button>
            <a href="/blog/" class="px-4 py-2.5 rounded-xl bg-[#1e293b] hover:bg-slate-700 text-amber-300 font-black text-xs transition border border-slate-700">كل المقالات (213+) ←</a>
          </div>
        </div>

        <div id="areas-drag-carousel" class="drag-carousel no-scrollbar flex gap-5 overflow-x-auto pb-2 snap-x snap-mandatory">
          {"".join(
              f'''<a href="/blog/{mslug}" draggable="false" class="snap-start shrink-0 w-[270px] sm:w-[290px] rounded-3xl bg-slate-50 border border-slate-200 hover:border-amber-500 hover:-translate-y-1 overflow-hidden shadow-md hover:shadow-xl transition-all duration-300 flex flex-col group">
                <div class="relative aspect-[16/10] bg-slate-900 overflow-hidden">
                  <img src="assets/images/cards/{mimg}" alt="{mtitle} — أوناش أولاد حجازي" width="520" height="325" loading="lazy" draggable="false" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500 pointer-events-none">
                  <div class="absolute inset-x-0 bottom-0 h-14 bg-gradient-to-t from-slate-950/80 to-transparent pointer-events-none"></div>
                  <span class="absolute bottom-2.5 right-3 px-2.5 py-0.5 rounded-full bg-emerald-700 text-white text-[10px] font-black shadow">⏱ {meta}</span>
                </div>
                <div class="p-4 space-y-1.5 flex-1 flex flex-col justify-between bg-white">
                  <div>
                    <strong class="text-sm sm:text-base font-black text-slate-900 group-hover:text-rescue-700 transition block">{mtitle}</strong>
                    <span class="text-[11px] text-slate-500 block mt-0.5">نقاط الارتكاز • الشوارع • الأسعار</span>
                  </div>
                  <span class="text-xs font-black text-amber-700 group-hover:text-rescue-700 pt-2 inline-flex items-center gap-1">قراءة دليل المنطقة ←</span>
                </div>
              </a>'''
              for mslug, mtitle, meta, mimg in [
                  ("winch-obour-city.html", "ونش إنقاذ مدينة العبور", "5-8 د", "hegazy_luxury_car_flatbed.webp"),
                  ("winch-ismailia-desert-road.html", "طريق الإسماعيلية الصحراوي", "8 د", "hegazy_highway_isuzu_patrol.webp"),
                  ("winch-daeri-cairo.html", "ونش الطريق الدائري", "8-12 د", "hegazy_orange_truck_porsche.webp"),
                  ("winch-shorouk-badr.html", "الشروق وبدر والمستقبل", "10 د", "hegazy_lamborghini_night.webp"),
                  ("winch-rehab-madinaty.html", "الرحاب ومدينتي", "10-14 د", "hegazy_cupra_rear.webp"),
                  ("winch-tagamoa-new-cairo.html", "التجمع الخامس والقاهرة الجديدة", "10-15 د", "hegazy_porsche_highway_rear.webp"),
                  ("winch-salam-herfeyein-nahda.html", "السلام والحرفيين وسوق العبور", "7-10 د", "hegazy_night_commercial_pickup.webp"),
                  ("winch-obour-industrial-zone.html", "صناعية العبور والكلاركات", "6 د", "hegazy_red_truck_branding.webp"),
                  ("car-transport-between-governorates.html", "نقل السيارات بين المحافظات", "تغطية مصر", "hegazy_dark_suv_night_flatbed.webp"),
                  ("heavy-crane-winch-industrial-egypt.html", "أوناش كرين والمعدات الثقيلة", "ونش ثقيل", "hegazy_crane_heavy_01032194206.webp"),
              ]
          )}
        </div>
      </div>
    </section>

    <!-- Soft Sunlit-Slate Field Video Documentation & Fleet Gallery -->
    <section id="videos" class="py-16 bg-gradient-to-b from-slate-100 via-slate-200/70 to-slate-100 text-slate-900 border-y border-slate-300/70">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-12">
        <div class="text-center max-w-3xl mx-auto space-y-3">
          <span class="px-3.5 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-900 border border-amber-300 inline-block">توثيق حي بالصوت والصورة</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-900 leading-[1.48]">شاهد أسطول <span class="mixed-title-word">أولاد حجازي</span> على أرض الواقع</h2>
          <p class="text-slate-600 text-sm sm:text-base leading-loose">لقطات حقيقية لعمليات تحميل السوبر كار والمعدات الثقيلة وإنقاذ الطرق السريعة ليلاً ونهاراً.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
          {videos_html}
        </div>

        <div class="space-y-4 pt-4">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <h3 class="text-lg sm:text-xl font-black text-slate-900 leading-relaxed">صور حقيقية من عمليات التحميل والإنقاذ</h3>
            <a href="tel:{PHONE}" class="text-xs sm:text-sm font-black text-rescue-700 hover:underline" dir="ltr">📞 {PHONE_DISPLAY}</a>
          </div>
          <div class="grid grid-cols-2 md:grid-cols-3 gap-4">
            {gallery_html}
          </div>
        </div>
      </div>
    </section>

    <!-- Light Section: Single Testimonials + Transparent Pricing Guarantees -->
    <section class="py-16 bg-slate-50 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-12">
        <div class="text-center max-w-3xl mx-auto space-y-2">
          <span class="px-3 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-800 border border-amber-300 inline-block">آراء عملاء تم إنقاذ سياراتهم فعلياً</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-900">ثقة أصحاب السيارات والمصانع في العبور والقاهرة</h2>
          <p class="text-slate-600 text-xs sm:text-sm">تقييمات حقيقية تركز على سرعة الوصول، نظافة التحميل، والشفافية في السعر بدون أي إكراميات.</p>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
          {review_cards}
        </div>

        <div class="bg-gradient-to-br from-[#243249] to-[#1e293b] border border-slate-700/80 text-white rounded-3xl p-6 sm:p-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-center shadow-xl">
          <div class="lg:col-span-8 space-y-3">
            <h3 class="text-xl sm:text-2xl font-black text-amber-400 leading-[1.48]">ميثاق أولاد حجازي للشفافية التسعيرية والأمان الهندسي</h3>
            <p class="text-xs sm:text-sm text-slate-200 leading-loose">
              تختلف تكلفة النقل حسب المسافة الفعلية ونوع الونش المطلوب، ولذلك نعلن التكلفة الصافية كاملة في المكالمة الهاتفية قبل تحرك أي سيارة من نقطة الارتكاز أمام كارفور العبور وجولف سيتي، مع قبول الدفع كاش وإنستاباي وفودافون كاش ومشاركة جزء من رسوم الكارتة. تعرف على التفاصيل في <a href="/pricing.html" class="text-amber-300 underline font-bold">صفحة الأسعار الكاملة</a> أو <a href="/about.html" class="text-emerald-300 underline font-bold">صفحة مواصفات الأسطول</a>.
            </p>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-2 text-xs text-slate-200 leading-relaxed">
              <div class="p-3.5 rounded-xl bg-slate-900/85 border border-slate-700/80"><strong class="text-amber-300 block mb-1">1. التثبيت بأحزمة كاوتش</strong>حماية مطلقة للجنوط، المقصات، وبطاريات السيارات الكهربائية أثناء الرفع المسطح.</div>
              <div class="p-3.5 rounded-xl bg-slate-900/85 border border-slate-700/80"><strong class="text-emerald-300 block mb-1">2. التزام تام بسعر المكالمة</strong>لا تتغير القيمة المتفق عليها عند الوصول مهما طالت الإشارات أو الكباري.</div>
              <div class="p-3.5 rounded-xl bg-slate-900/85 border border-slate-700/80"><strong class="text-white block mb-1">3. فواتير للشركات والعملاء</strong>تغطية منظمة للمصانع ومعارض السيارات الزيرو وتوصيلات التوكيلات المعتمدة.</div>
            </div>
          </div>
          <div class="lg:col-span-4 flex flex-col sm:flex-row lg:flex-col gap-2.5">
            <a href="tel:{PHONE}" data-track="charter-call" class="py-3 px-5 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm text-center shadow">📞 اتصل الآن: <span dir="ltr">{PHONE_DISPLAY}</span></a>
            <a href="/pricing.html" class="py-3 px-5 rounded-xl bg-slate-800/90 hover:bg-slate-700 border border-slate-600 text-white font-bold text-xs text-center">مراجعة جدول الأسعار بالكيلومتر</a>
          </div>
        </div>

        <!-- Deep Domain Expertise Block for Obour, Ring Road & Egypt Emergency Mechanics -->
        <div class="card-light rounded-3xl p-6 sm:p-8 grid grid-cols-1 md:grid-cols-3 gap-6">
          <div class="space-y-2.5">
            <h3 class="text-base sm:text-lg font-black text-slate-900 leading-relaxed">تغطية مدينة العبور وشرق القاهرة في 8 دقائق</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-loose">يتمركز أسطولنا عند نقطة التقاء الطريق الدائري بطريق مصر الإسماعيلية الصحراوي أمام كارفور العبور وجولف سيتي، ما يتيح تغطية كافة الأحياء التسعة، المنطقة الصناعية الأولى والثانية، العبور الجديدة، الشروق، السلام، الحرفيين، والرحاب ومدينتي قبل أي تكدس مروري.</p>
          </div>
          <div class="space-y-2.5">
            <h3 class="text-base sm:text-lg font-black text-slate-900 leading-relaxed">السطحات الهيدروليك لسيارات الأوتوماتيك والكهرباء</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-loose">سحب السيارات الحديثة بنظام الجر الجزئي يتلف فتيس الـ CVT وعلبة التروس الأوتوماتيك وبطارية السيارات الكهربائية؛ لذلك نعتمد بالكامل على الطبلية الهيدروليكية المسطحة الكاملة النزول (Full Flatbed) بزاوية تحميل منخفضة مناسبة للسوبر كار والسيارات المهبطة.</p>
          </div>
          <div class="space-y-2">
            <h3 class="text-base sm:text-lg font-black text-slate-900">إنقاذ الشاحنات التجارية والكلاركات والمعدات</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">تخدم وحداتنا الثقيلة بقدرة حتى 15 طن مصانع العبور والعاشر وبدر والروبيكي لسحب سيارات الدبابة والربع نقل بحمولتها دون تفريغ، وشحن الكلاركات ولوادر البوب كات والكرفانات وعربات الجولف كارت والفود تراك عبر المحافظات بتثبيت رباعي آمن.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Light Section: Single FAQ Block Matching FAQPage JSON-LD -->
    <section class="py-16 bg-white">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-6">
        <div class="text-center space-y-2">
          <span class="px-3 py-1 rounded-full text-xs font-black bg-amber-100 text-amber-800 border border-amber-300 inline-block">إجابات سريعة وواضحة</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-900">الأسئلة الشائعة حول ونش إنقاذ أولاد حجازي</h2>
        </div>
        <div class="space-y-3">
          {render_faq_cards(faqs, light=True)}
        </div>
      </div>
    </section>

    {get_map_section()}
  </main>

  {calculator_and_form_js()}
{get_footer(depth=0)}"""

    with open(os.path.join(BASE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ Built index.html")


def build_services():
    title = "خدمات ونش إنقاذ السيارات والمعدات 24 ساعة - أولاد حجازي"
    desc = f"خدمات أوناش إنقاذ أولاد حجازي 24 ساعة بدون إكرامية: سحب ملاكي وسوبر كار وحوادث وجراجات وكلاركات وكرفانات. اتصل {PHONE_DISPLAY} لنصلك في 10 دقائق."
    check_meta("services.html", title, desc)
    url = f"{DOMAIN}/services.html"

    # All 11 service IDs preserved/added cleanly (#heavy alias + #accidents + original 10)
    services = [
        ("private-cars", None, "إنقاذ سيارات الملاكي والفاخرة والكهربائية", "hegazy_lamborghini_night.webp",
         "خدمة متخصصة للملاكي، الهاتشباك، الكابريوليه، والسيارات الكهربائية والسبور ذات الخلوص المنخفض باستخدام سطحة هيدروليكية تنزل كاملة حتى الأرض.",
         ["طبلية هيدروليكية مسطحة كاملة النزول", "أربطة إطارات مطاطية دون مس الشاسيه", "حماية إكصدامات بورش وكوبرا ومرسيدس وBMW", "توصيل مباشر لمراكز الخدمة والتوكيلات"],
         "/blog/vip-zero-car-transport.html", "نقل السيارات الزيرو والفاخرة"),
        ("highways", None, "إنقاذ الطرق السريعة والدفع الرباعي SUV", "hegazy_highway_isuzu_patrol.webp",
         "تمركز 24 ساعة عند مداخل الدائري وطريق الإسماعيلية والسويس والقطامية لتأمين السيارات المعطلة ليلاً وإخلائها خلال 8 إلى 12 دقيقة قبل الازدحام أو الغرامات.",
         ["سحب سيارات الدفع الرباعي والـ SUV الثقيلة", "فلاشرات وإشارات تحذير ليلية معتمدة", "خبرة بمداخل ومخارج الدائري والأوسطي", "نقل آمن لأقرب محطة أو توكيل"],
         "/blog/winch-daeri-cairo.html", "ونش إنقاذ الطريق الدائري"),
        ("accidents", None, "إنقاذ سيارات الحوادث والانقلاب والطوارئ", "hegazy_orange_truck_porsche.webp",
         "تجهيز ميداني متكامل لسحب السيارات المتضررة من التصادمات أو السقوط الجانبي أو كسر المقصات باستخدام واير سحب هيدروليكي وبكرات توجيه.",
         ["واير هيدروليكي لسحب السيارات المتعطلة عن الحركة", "زلاجات عجلات مخصصة للأعطال الكاملة للفتيس", "التعامل الهادئ في مواقع الحوادث والتأمين", "تقارير ومرافقة لسيارات شركات التأمين"],
         "/blog/car-accident-insurance-towing.html", "دليل التعامل مع الحوادث والتأمين"),
        ("heavy-machinery", "heavy", "نقل اللوادر والكلاركات والمعدات الإنشائية", "hegazy_red_truck_branding.webp",
         "تغطية خاصة للمنطقة الصناعية بالعبور والعاشر من رمضان وبدر والعاصمة الإدارية لنقل الكلاركات والبوب كات ولوادر كاتربيلر بحمولات حتى 15 طن.",
         ["طبالي صلب مقواة للأوزان الثقيلة حتى 15 طن", "تثبيت رباعي بجنازير ومشدات Ratchet معتمدة", "خدمة لمصانع العبور وبدر والعاشر والشروق", "وصول سريع لمواقع المشروعات والإنشاءات"],
         "/blog/winch-obour-industrial-zone.html", "ونش المنطقة الصناعية بالعبور"),
        ("underground", None, "سحب السيارات من الجراجات والبدرومات الضيقة", "hegazy_cupra_rear.webp",
         "أوناش ومعدات سحب مدمجة الارتفاع مخصصة لاستخراج السيارات العالقة في جراجات المولات أو العقارات السكنية ذات المنحدرات الحادة وسقف البدروم المنخفض.",
         ["ارتفاع مدمج مناسب لبوابات الجراجات السفلية", "سحب دون خدش سقف أو مرايا السيارة", "التعامل مع قفل الجير الأوتوماتيك في المنحدرات", "تواجد فوري حول العبور والتجمع ومدينة نصر"],
         "/blog/basement-garage-car-recovery.html", "دليل استخراج سيارات الجراجات"),
        ("commercial-pickups", None, "إنقاذ سيارات النقل التجاري والجامبو بحمولتها", "hegazy_night_commercial_pickup.webp",
         "نسحب سيارات الربع نقل والدبابة والجامبو المحملة بالبضائع أو المواد الغذائية دون تفريغ الشحنة على الطريق السريع حفاظاً على البضاعة والوقت.",
         ["سحب السيارة بكامل حمولتها دون تفريغ", "شبكات وأحزمة تأمين إضافية للصناديق", "إنارة محيطية واضحة لحماية الحمولة ليلاً", "نقل لمخازن العبور وسوق العبور والسلام"],
         "/blog/winch-salam-herfeyein-nahda.html", "ونش السلام والحرفيين وسوق العبور"),
        ("semi-trucks", None, "سحب رؤوس التريلات والسيارات الثقيلة", "hegazy_scania_truck_head.webp",
         "وحدات دعم قوية لنقل رؤوس الجرارات والمقطورات الخفيفة والأتوبيسات السياحية والسيارات ذات القاعدة الطويلة على محاور النقل الرئيسية.",
         ["قدرة شد وجر فائقة لرؤوس الجرارات", "قضبان تثبيت وتأمين إطارات مزدوجة", "تغطية طريق الإسماعيلية والسويس والصحراوي", "نقل إلى الورش المتخصصة في الحرفيين والعاشر"],
         "/blog/winch-ismailia-desert-road.html", "ونش طريق الإسماعيلية الصحراوي"),
        ("caravans", None, "نقل الكرفانات والمكاتب المتنقلة والحاويات", "hegazy_caravan_transport.webp",
         "نقل الكرفانات السكنية والسياحية وغرف المكاتب الميدانية للمشروعات العمرانية الجديدة مع ضبط توزيع الأوزان والارتفاعات تحت الكباري.",
         ["طبالي طويلة ومسارات شحن مدروسة الارتفاع", "تثبيت مزدوج يمنع الاهتزاز أثناء السير", "شحن بين العبور والعاصمة والساحل والسخنة", "مواعيد دقيقة لمواقع المقاولات والقرى"],
         "/blog/forklift-bobcat-caravan-transport.html", "نقل الكرفانات ومعدات المواقع"),
        ("golf-carts", None, "نقل عربات الجولف كارت (Golf Carts) والملاعب", "hegazy_golf_carts_transport.webp",
         "نقل عربة واحدة أو شحنة متعددة من عربات الجولف كارت إلى جولف سيتي ومدينتي والرحاب والعين السخنة والساحل الشمالي بأربطة ناعمة تحمي الفيبر والبطاريات.",
         ["تحميل عربة أو عدة عربات في رحلة واحدة", "حماية فائقة للهياكل المصنوعة من الفيبر جلاس", "ربط ناعم غير معدني للعجلات والمحاور", "خدمة خاصة للكمبوندات والنوادي والمنتجعات"],
         "/blog/golf-cart-food-truck-towing.html", "نقل الجولف كارت والفود تراك"),
        ("food-trucks", None, "نقل الفود تراك وعربات المشروبات والمطاعم", "hegazy_food_truck_transport.webp",
         "تحميل ونقل عربات الطعام والمقاهي المتنقلة بكامل معداتها ومحتوياتها بزاوية تحميل متوازنة تحفظ الزجاج ومعدات المطبخ الداخلي.",
         ["تحميل متزن يحفظ التجهيزات والأرفف الداخلية", "توصيل للمعارض والمولات والفعاليات بالعبور", "مرافقة فنية للتثبيت عند نقطة البيع الجديدة", "سعر اقتصادي للشحنات الدورية والافتتاحات"],
         "/blog/golf-cart-food-truck-towing.html", "تفاصيل نقل الفود تراك"),
        ("roadside", None, "إنقاذ الأعطال السريعة (بطارية، كاوتش، بنزين)", "hegazy_heavy_equipment_loader.webp",
         "عندما لا تستدعي الحالة نقلاً بالونش، تصلك وحدة طوارئ سريعة لشحن البطارية أو تبديل الإطار الاحتياطي أو تزويدك بالوقود خلال دقائق.",
         ["شحن بطاريات 12/24 فولت ببطاريات آمنة للكمبيوتر", "فك وتركيب الإطار المثقوب بمفاتيح عزم حديثة", "توصيل وقود طوارئ لإنقاذ التوقف المفاجئ", "تحويل فوري لسطحة هيدروليك عند الحاجة"],
         "/blog/tire-blowout-highway-guide.html", "دليل أعطال الإطارات والبطارية"),
    ]

    cards = []
    for sid, alias_id, stitle, simg, sdesc, bullets, link_href, link_lbl in services:
        alias_span = f'<span id="{alias_id}" class="sr-only"></span>' if alias_id else ""
        b_html = "".join(f'<li class="flex items-center gap-2 text-xs sm:text-sm text-slate-700"><span class="text-emerald-700 font-black">✓</span><span>{b}</span></li>' for b in bullets)
        cards.append(f"""
        <article id="{sid}" class="card-light rounded-3xl p-6 sm:p-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-center scroll-mt-24">
          {alias_span}
          <div class="lg:col-span-4 rounded-2xl overflow-hidden bg-slate-900 aspect-[16/10] lg:aspect-[4/3]">
            <img src="assets/images/thumbs/{simg}" alt="{stitle} - أوناش أولاد حجازي" width="560" height="420" loading="lazy" class="w-full h-full object-cover">
          </div>
          <div class="lg:col-span-5 space-y-3">
            <h2 class="text-xl sm:text-2xl font-black text-slate-900">{stitle}</h2>
            <p class="text-slate-600 text-sm leading-relaxed">{sdesc}</p>
            <ul class="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-1">{b_html}</ul>
            <div class="pt-1">
              <a href="{link_href}" class="inline-flex items-center gap-1.5 text-xs font-black text-amber-700 hover:text-rescue-700 underline">{link_lbl} ←</a>
            </div>
          </div>
          <div class="lg:col-span-3 flex flex-col gap-2.5">
            <a href="tel:{PHONE}" data-track="srv-{sid}" class="py-3.5 px-4 rounded-2xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm text-center shadow-md hover:brightness-110 transition">
              📞 اطلب الخدمة (<span dir="ltr">{PHONE_DISPLAY}</span>)
            </a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="py-3 px-4 rounded-2xl bg-emerald-50 border border-emerald-300 text-emerald-800 font-bold text-xs text-center hover:bg-emerald-100 transition">
              💬 إرسال موقعك عبر واتساب
            </a>
          </div>
        </article>""")

    html = f"""{get_head(title, desc, url, depth=0)}
  {generate_local_business_schema("خدمات أوناش إنقاذ أولاد حجازي", desc, url)}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("خدماتنا", url)])}
</head>
{get_header("services", depth=0)}

  <main id="main-content">
    <section class="bg-[#182234] text-white py-12 sm:py-16 border-b border-slate-700/80 text-center">
      <div class="max-w-4xl mx-auto px-4 space-y-4">
        <span class="px-3 py-1 rounded-full text-xs font-black bg-amber-500/15 text-amber-300 border border-amber-500/30 inline-block">11 خدمة متخصصة بأسطول هيدروليكي حديث</span>
        <h1 class="text-2xl sm:text-4xl lg:text-5xl font-black text-white leading-[1.52] sm:leading-[1.48]">خدمات سحب وإنقاذ السيارات والمعدات 24 ساعة</h1>
        <p class="text-slate-200 text-sm sm:text-base leading-loose max-w-2xl mx-auto">من السيارات الرياضية الفاخرة والجراجات المنخفضة حتى الكلاركات ورؤوس التريلات — تغطية سريعة من <a href="/blog/winch-obour-city.html" class="text-amber-300 underline font-bold">العبور</a> و<a href="/blog/winch-daeri-cairo.html" class="text-amber-300 underline font-bold">الطريق الدائري</a> لكافة أنحاء مصر.</p>
      </div>
    </section>

    <section class="py-12 bg-slate-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-6">
        <nav class="text-xs text-slate-500 flex items-center gap-2 font-bold" aria-label="مسار التنقل">
          <a href="/" class="hover:text-rescue-700">الرئيسية</a>
          <span>/</span>
          <span class="text-slate-900">خدماتنا</span>
        </nav>
        {"".join(cards)}
      </div>
    </section>
    {get_map_section()}
  </main>

{get_footer(depth=0)}"""
    with open(os.path.join(BASE_DIR, "services.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ Built services.html")


def build_pricing():
    title = "أسعار ونش إنقاذ السيارات بالكيلومتر 2026 - أولاد حجازي"
    desc = f"جدول أسعار ونش إنقاذ السيارات العادلة بدون إكرامية مع حاسبة السعر الفورية. تواصل الآن {PHONE_DISPLAY} واحصل على عرض سعر نهائي قبل تحرك الونش."
    check_meta("pricing.html", title, desc)
    url = f"{DOMAIN}/pricing.html"

    faqs = [
        ("هل تتغير أسعار ونش أولاد حجازي ليلاً أو أيام العطلات الرسمية؟",
         "لا، تسعيرتنا ثابتة على مدار 24 ساعة في الصباح والفجر والجمع والأعياد، ويتم تحديد القيمة الإجمالية معك قبل إرسال الونش مباشرة."),
        ("هل يدفع العميل إكرامية إجبارية لسائق الونش أو كامل رسوم الكارتة؟",
         "يمنع نظام أولاد حجازي فرض أي إكراميات إجبارية منعاً باتاً، كما تتحمل الشركة جزءاً من رسوم الكارتة على الطرق الصحراوية والدائرية."),
        ("كيف أستفيد من خصم 50% عند طلب ونش إنقاذ من الموقع؟",
         "فقط اذكر كود العرض HEGAZY50 لمتلقي المكالمة على 01032194206 أو في رسالة واتساب الموقع ليتم تفعيل الخصم على المسافات الطويلة والرحلات المعتمدة."),
        ("ما وسائل الدفع المتاحة عند تسليم السيارة في الوجهة النهائية؟",
         "نقبل الكاش، فودافون كاش، أورنج ووي واتصالات كاش، وتطبيق إنستاباي (InstaPay) والتحويلات البنكية الفورية."),
    ]

    rows = [
        ("سحب داخلي في العبور أو نفس الحي (حتى 10 كم)", "ملاكي / هاتشباك / سيدان", "750 - 950 ج.م", "وصول خلال 8 - 12 دقيقة + بدون إكرامية"),
        ("سحب سيارات الدفع الرباعي والـ SUV داخلياً", "جيب / دفع رباعي / فارهة", "850 - 1,050 ج.م", "أربطة كاوتش مخصصة للعجلات"),
        ("نقل من العبور إلى شرق أو وسط القاهرة والدائري", "ملاكي / كروس أوفر", "950 - 1,250 ج.م", "سطحة هيدروليكية مسطحة كاملة"),
        ("استخراج من جراج سفلي / بدروم منخفض السقف", "ملاكي / كهربائية EV", "1,000 - 1,400 ج.م", "وحدات منخفضة الارتفاع آمنة للمستشعرات"),
        ("طوارئ الطرق السريعة (إسماعيلية / سويس / أوسطي)", "جميع أنواع الملاكي", "1,250 - 1,650 ج.م", "حساب عادل للكيلومتر + مشاركة الكارتة"),
        ("نقل سيارات ربع نقل / جامبو / معدات وكلاركات", "تجاري / كلارك حتى 15 طن", "1,200 - 2,200 ج.م", "تثبيت بجنازير ومشدات صلب معتمدة"),
        ("نقل الكرفانات وعربات الجولف كارت والفود تراك", "منتجعات / فعاليات", "يبدأ من 650 - 1,100 ج.م", "تثبيت مانع للاهتزاز حسب المقاس"),
        ("شحن سيارات زيرو وملاكي بين المحافظات", "إسكندرية / الساحل / الصعيد", "تبدأ من 1,800 ج.م", "سعر مخفض للمسافات الطويلة وكود HEGAZY50"),
    ]
    rows_html = "\n".join(
        f"""<tr class="hover:bg-slate-50 transition">
          <td class="p-4 font-bold text-slate-900">{s}</td>
          <td class="p-4 text-slate-600">{c}</td>
          <td class="p-4 font-black text-rescue-700 whitespace-nowrap">{p}</td>
          <td class="p-4 text-xs text-emerald-700 font-bold">{g}</td>
        </tr>"""
        for s, c, p, g in rows
    )

    html = f"""{get_head(title, desc, url, depth=0)}
  {generate_local_business_schema("أسعار ونش إنقاذ السيارات 2026 - أوناش أولاد حجازي", desc, url)}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("أسعار ونش الإنقاذ", url)])}
  {generate_faq_schema(faqs)}
</head>
{get_header("pricing", depth=0)}

  <main id="main-content">
    <section class="bg-[#182234] text-white py-12 sm:py-16 border-b border-slate-700/80 text-center">
      <div class="max-w-4xl mx-auto px-4 space-y-4">
        <span class="px-3 py-1 rounded-full text-xs font-black bg-amber-500/15 text-amber-300 border border-amber-500/30 inline-block">ميثاق الشفافية التسعيرية 2026</span>
        <h1 class="text-2xl sm:text-4xl lg:text-5xl font-black text-white leading-[1.52] sm:leading-[1.48]">أسعار ونش إنقاذ السيارات في مصر بدون استغلال</h1>
        <p class="text-slate-200 text-sm sm:text-base leading-loose max-w-2xl mx-auto">نعلن لك السعر الصافي النهائي هاتفياً قبل التحرك — لا إكراميات إجبارية ولا زيادات مفاجئة عند تسليم السيارة. تواصل مع مركز العمليات على <a href="tel:{PHONE}" class="text-amber-300 underline font-black" dir="ltr">{PHONE_DISPLAY}</a>.</p>
      </div>
    </section>

    {calculator_section_html(show_form=False)}

    <section class="py-14 bg-white">
      <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 space-y-10">
        <div class="text-center max-w-2xl mx-auto">
          <h2 class="text-2xl sm:text-3xl font-black text-slate-900">جدول الأسعار التقديرية حسب الخدمة والمركبة</h2>
          <p class="text-slate-600 text-xs sm:text-sm mt-2">روابط مساعدة: <a href="/blog/winch-price-per-km-egypt.html" class="text-amber-700 underline font-bold">دليل حساب سعر الكيلومتر</a> • <a href="/blog/ar5as-winch-enqaz-misr.html" class="text-amber-700 underline font-bold">نصائح تجنب سماسرة الأوناش</a> • <a href="/services.html" class="text-amber-700 underline font-bold">تفاصيل الأسطول</a></p>
        </div>
        <div class="card-light rounded-3xl overflow-x-auto">
          <table class="w-full text-right text-xs sm:text-sm min-w-[640px]">
            <thead class="bg-slate-900 text-amber-300 font-black">
              <tr>
                <th class="p-4">نوع الخدمة / المسار</th>
                <th class="p-4">فئة المركبة</th>
                <th class="p-4">التكلفة التقديرية</th>
                <th class="p-4">الضمانات المتضمنة</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-200">{rows_html}</tbody>
          </table>
        </div>

        <div class="bg-emerald-50 border border-emerald-200 rounded-3xl p-6 sm:p-8 flex flex-col md:flex-row items-center justify-between gap-4">
          <div class="space-y-1">
            <h3 class="text-lg font-black text-slate-900">تعرف على تسعيرة رحلتك الآن مع خصم 50% (HEGAZY50)</h3>
            <p class="text-xs sm:text-sm text-slate-600">راجع أيضاً <a href="/blog/winch-obour-city.html" class="underline font-bold text-slate-900">تسعيرة العبور المحلية</a>، <a href="/blog/winch-ismailia-desert-road.html" class="underline font-bold text-slate-900">طريق الإسماعيلية</a>، <a href="/blog/winch-tagamoa-new-cairo.html" class="underline font-bold text-slate-900">التجمع الخامس</a>، و<a href="/blog/intercity-car-shipping-egypt.html" class="underline font-bold text-slate-900">شحن المحافظات</a>.</p>
          </div>
          <a href="tel:{PHONE}" class="px-6 py-3.5 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm shadow-md shrink-0">📞 اتصل الآن (<span dir="ltr">{PHONE_DISPLAY}</span>)</a>
        </div>

        <!-- 3-Factor Transparent Cost Explainer -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-5 pt-2">
          <div class="card-light rounded-2xl p-6 space-y-2">
            <h3 class="text-base font-black text-slate-900">أولاً: المسافة الفعلية بالكم</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">يبدأ السحب الداخلي في حدود الحي أو مدينة العبور حتى 10 كم من 750 ج.م، وبعد ذلك يُحتسب سعر عادل ومخفض لكل كيلومتر إضافي حسب خريطة Google المباشرة.</p>
          </div>
          <div class="card-light rounded-2xl p-6 space-y-2">
            <h3 class="text-base font-black text-slate-900">ثانياً: نوع المركبة وحمولتها</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">السيارات الملاكي والهاتشباك لها تعريفة اقتصادية موحدة، تليها سيارات الدفع الرباعي والسبور المنخفضة، ثم النقل التجاري الجامبو والكلاركات والمعدات حتى 15 طن.</p>
          </div>
          <div class="card-light rounded-2xl p-6 space-y-2">
            <h3 class="text-base font-black text-slate-900">ثالثاً: طبيعة العطل والموقع</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">الاستخراج من بدرومات منخفضة السقف أو سحب سيارات الحوادث المتضررة بزلاجات العجل يتطلب تجهيزاً إضافياً، ومع ذلك يتحدد المبلغ كاملاً معك قبل تحرك السائق.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="py-14 bg-slate-50 border-t border-slate-200">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-6">
        <h2 class="text-2xl font-black text-slate-900 text-center">الأسئلة الشائعة حول التسعير والدفع</h2>
        <div class="space-y-3">{render_faq_cards(faqs, light=True)}</div>
      </div>
    </section>
  </main>

  {calculator_and_form_js()}
{get_footer(depth=0)}"""
    with open(os.path.join(BASE_DIR, "pricing.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ Built pricing.html")


def build_contact():
    title = "اتصل بأوناش إنقاذ أولاد حجازي 24 ساعة - أرقام الطوارئ"
    desc = f"أرقام طوارئ ونش إنقاذ أولاد حجازي 24 ساعة: {PHONE_DISPLAY} و {PHONE_ALT}. أرسل موقعك واتساب من العبور والقاهرة والمحافظات لوصول الونش في 10 دقائق."
    check_meta("contact.html", title, desc)
    url = f"{DOMAIN}/contact.html"

    faqs = [
        ("ما أسرع طريقة لطلب ونش إنقاذ أولاد حجازي على الطريق السريع؟",
         f"أسرع طريقة هي الاتصال على الخط الساخن {PHONE_DISPLAY} وإرسال اللوكيشن المباشر عبر واتساب، ليتحرك أقرب ونش من العبور أو المحاور المحيطة فوراً."),
        ("هل يتوفر رقم بديل في حالة الشبكة الضعيفة على الطرق الصحراوية؟",
         f"نعم، خصصنا خط الطوارئ الثاني {PHONE_ALT} لاستقبال المكالمات واللوكيشن على مدار الساعة كاحتياط فوري للخط الساخن الرئيسي."),
        ("كيف أبلغ عن عطل داخل جراج مول أو كمبوند مغلق؟",
         "وضّح اسم الكمبوند أو البوابة عند ملء نموذج الطلب أو عبر المكالمة وسنوجه إليك وحدة مدمجة مزودة بتصاريح الدخول السريع."),
    ]

    html = f"""{get_head(title, desc, url, depth=0)}
  {generate_local_business_schema("اتصل بأوناش إنقاذ أولاد حجازي", desc, url)}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("اتصل بنا", url)])}
  {generate_faq_schema(faqs)}
</head>
{get_header("contact", depth=0)}

  <main id="main-content">
    <section class="bg-[#182234] text-white py-12 sm:py-16 border-b border-slate-700/80 text-center">
      <div class="max-w-4xl mx-auto px-4 space-y-4">
        <span class="px-3 py-1 rounded-full text-xs font-black bg-rescue-500/20 text-rescue-300 border border-rescue-500/40 inline-block">غرفة عمليات وطوارئ 24 ساعة بالعام</span>
        <h1 class="text-2xl sm:text-4xl lg:text-5xl font-black text-white leading-[1.52] sm:leading-[1.48]">خطوط الطوارئ والتواصل المباشر مع أولاد حجازي</h1>
        <p class="text-slate-200 text-sm sm:text-base leading-loose max-w-2xl mx-auto">فريق التوجيه الميداني متاح يومياً على مدار 24 ساعة بما في ذلك الجمعة والإجازات الرسمية للرد الفوري وتوجيه أقرب ونش.</p>
      </div>
    </section>

    <section class="py-12 bg-slate-50">
      <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 space-y-10">
        <!-- 3 Direct Hotline Cards -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div class="card-light rounded-3xl p-7 text-center space-y-3">
            <div class="w-14 h-14 mx-auto rounded-2xl bg-rescue-50 text-rescue-700 flex items-center justify-center text-2xl">📞</div>
            <h2 class="text-xl font-black text-slate-900">الخط الساخن الرئيسي</h2>
            <p class="text-xs text-slate-600">اتصال مباشر بغرفة توجيه أوناش العبور والدائري.</p>
            <a href="tel:{PHONE}" data-track="contact-call-1" class="block py-3.5 px-4 rounded-2xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-xl shadow-md" dir="ltr">{PHONE_DISPLAY}</a>
            <span class="text-[11px] font-bold text-emerald-700 block">✓ استجابة فورية 24/7</span>
          </div>

          <div class="card-light rounded-3xl p-7 text-center space-y-3">
            <div class="w-14 h-14 mx-auto rounded-2xl bg-amber-50 text-amber-700 flex items-center justify-center text-2xl">📱</div>
            <h2 class="text-xl font-black text-slate-900">خط الطوارئ الثاني</h2>
            <p class="text-xs text-slate-600">خط احتياطي مباشر لسرعة الرد في أوقات الذروة.</p>
            <a href="tel:{PHONE_ALT}" data-track="contact-call-2" class="block py-3.5 px-4 rounded-2xl bg-amber-500 hover:bg-amber-400 text-slate-950 font-black text-xl shadow-md" dir="ltr">{PHONE_ALT}</a>
            <span class="text-[11px] font-bold text-emerald-700 block">✓ متاح على مدار الساعة</span>
          </div>

          <div class="card-light rounded-3xl p-7 text-center space-y-3">
            <div class="w-14 h-14 mx-auto rounded-2xl bg-emerald-50 text-emerald-700 flex items-center justify-center text-2xl">💬</div>
            <h2 class="text-xl font-black text-slate-900">إرسال اللوكيشن واتساب</h2>
            <p class="text-xs text-slate-600">شارك موقعك بالـ GPS ليصل السائق لمكانك بالدقيقة.</p>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" data-track="contact-wa" class="block py-3.5 px-4 rounded-2xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-base shadow-md">فتح محادثة واتساب GPS</a>
            <span class="text-[11px] font-bold text-slate-500 block">يدعم إرسال اللوكيشن وصور العطل</span>
          </div>
        </div>

        <!-- Working Interactive Dispatch Form + NAP Details -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          <div class="lg:col-span-7 card-light rounded-3xl p-6 sm:p-8 space-y-4">
            <h2 class="text-xl sm:text-2xl font-black text-slate-900">نموذج طلب ونش أونلاين أو حجز نقل مجدول</h2>
            <p class="text-xs sm:text-sm text-slate-600">سجل بياناتك ليتم تحويلها فوراً إلى غرفة العمليات وتأكيد السعر الصافي معك. تعرف أيضاً على <a href="/pricing.html" class="text-amber-700 underline font-bold">الأسعار</a> و<a href="/coverage.html" class="text-amber-700 underline font-bold">نطاق التغطية</a>.</p>
            <form id="quick-dispatch-form" class="space-y-4" novalidate>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label for="req-name" class="block text-xs font-bold text-slate-700 mb-1">الاسم</label>
                  <input id="req-name" type="text" placeholder="اسم العميل" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-900">
                </div>
                <div>
                  <label for="req-phone" class="block text-xs font-bold text-slate-700 mb-1">رقم الموبايل *</label>
                  <input id="req-phone" type="tel" required placeholder="010xxxxxxxx" dir="ltr" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-900 text-right">
                </div>
              </div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <div class="flex items-center justify-between gap-1 mb-1">
                    <label for="req-location" class="block text-xs font-bold text-slate-700">نقطة الالتقاط / المنطقة</label>
                    <button type="button" id="btn-detect-gps" class="text-[11px] font-black text-emerald-700 hover:text-emerald-800 underline">📍 حدد موقعي GPS</button>
                  </div>
                  <input id="req-location" type="text" placeholder="مثال: مدينة العبور الحي الخامس" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-900">
                  <span id="gps-note" class="hidden" aria-live="polite"></span>
                </div>
                <div>
                  <label for="req-car" class="block text-xs font-bold text-slate-700 mb-1">فئة المركبة</label>
                  <select id="req-car" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-900">
                    <option value="سيارة ملاكي / سيدان">سيارة ملاكي / سيدان</option>
                    <option value="دفع رباعي SUV">دفع رباعي SUV</option>
                    <option value="سيارة رياضية / منخفضة / كهربائية">سيارة رياضية / منخفضة / كهربائية</option>
                    <option value="نقل تجاري / كلارك / معدة">نقل تجاري / كلارك / معدة</option>
                  </select>
                </div>
              </div>
              <button type="submit" class="w-full py-3.5 px-6 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-sm shadow-md transition">
                💬 إرسال الطلب الفوري لغرفة العمليات
              </button>
              <div id="req-status" class="hidden" aria-live="polite"></div>
            </form>
          </div>

          <div class="lg:col-span-5 card-light rounded-3xl p-6 sm:p-8 space-y-4">
            <h3 class="text-lg font-black text-slate-900 border-r-4 border-amber-500 pr-3">بيانات المقر والاعتماد</h3>
            <ul class="space-y-3 text-xs sm:text-sm text-slate-700">
              <li class="p-3 bg-slate-50 rounded-xl border border-slate-200">
                <strong class="block text-slate-900 mb-0.5">نقطة التمركز الرسمية:</strong>
                كارفور العبور - جولف سيتي مول، تقاطع الطريق الدائري ومحور الإسماعيلية
              </li>
              <li class="p-3 bg-slate-50 rounded-xl border border-slate-200">
                <strong class="block text-slate-900 mb-0.5">ساعات التشغيل:</strong>
                24 ساعة متواصلة — 7 أيام أسبوعياً على مدار 365 يوماً
              </li>
              <li class="p-3 bg-slate-50 rounded-xl border border-slate-200">
                <strong class="block text-slate-900 mb-0.5">وسائل السداد المتاحة:</strong>
                نقدي (كاش)، فودافون كاش، إنستاباي (InstaPay)، وتحويل بنكي
              </li>
            </ul>
            <div class="text-xs space-x-2 space-x-reverse pt-1 font-bold text-amber-700">
              <a href="/blog/winch-obour-city.html" class="underline">ونش العبور</a> •
              <a href="/blog/winch-daeri-cairo.html" class="underline">الدائري</a> •
              <a href="/blog/whatsapp-gps-winch-request-guide.html" class="underline">كيف ترسل اللوكيشن؟</a> •
              <a href="/about.html" class="underline">عن أولاد حجازي</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    {get_map_section()}

    <section class="py-12 bg-slate-50 border-t border-slate-200">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5">
        <h2 class="text-2xl font-black text-slate-900 text-center">أسئلة شائعة حول التواصل والطلب</h2>
        <div class="space-y-3">{render_faq_cards(faqs, light=True)}</div>
      </div>
    </section>
  </main>

  {calculator_and_form_js()}
{get_footer(depth=0)}"""
    with open(os.path.join(BASE_DIR, "contact.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ Built contact.html")


def build_about_and_legal():
    # 1. about.html
    title_a = "عن شركة أوناش إنقاذ أولاد حجازي | أسطولنا منذ 2012"
    desc_a = f"تأسست أوناش إنقاذ أولاد حجازي عام {FOUNDING_YEAR} في العبور والدائري بأحدث سطحات هيدروليك مسطحة. اتصل {PHONE_DISPLAY} على مدار 24 ساعة لخدمة آمنة بدون إكرامية."
    check_meta("about.html", title_a, desc_a)
    url_a = f"{DOMAIN}/about.html"
    faqs_a = [
        ("متى تأسست شركة أوناش إنقاذ أولاد حجازي؟", f"نعمل في مجال إنقاذ وسحب ونقل السيارات والمعدات في مصر منذ عام {FOUNDING_YEAR} بخبرة ميدانية تتجاوز عقداً كاملاً مع تحديث سنوي لأسطول السطحات الهيدروليكية."),
        ("أين يقع المقر ونقطة الارتكاز الأساسية لأسطولكم؟", "نقطة ارتكازنا الرئيسية أمام كارفور العبور وجولف سيتي مول عند التقاء الطريق الدائري بطريق مصر الإسماعيلية الصحراوي، مع وحدات إسناد في التجمع، الشروق، نصر، والمعادي وأكتوبر."),
        ("هل السائقون مدربون على التعامل مع السيارات الكهربائية والفاخرة؟", "نعم، يخضع سائقو وفنيو أولاد حجازي لتدريب دوري على تحميل السيارات المنخفضة، قفل الفتيس الأوتوماتيك، وتثبيت الإطارات بالأربطة المطاطية."),
    ]
    about_html = f"""{get_head(title_a, desc_a, url_a, depth=0)}
  {generate_local_business_schema("عن أوناش إنقاذ أولاد حجازي", desc_a, url_a)}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("عن الشركة", url_a)])}
  {generate_faq_schema(faqs_a)}
</head>
{get_header("about", depth=0)}
  <main id="main-content">
    <section class="bg-[#182234] text-white py-12 sm:py-16 border-b border-slate-700/80 text-center">
      <div class="max-w-4xl mx-auto px-4 space-y-4">
        <span class="px-3 py-1 rounded-full text-xs font-black bg-amber-500/15 text-amber-300 border border-amber-500/30 inline-block">منذ عام {FOUNDING_YEAR} في خدمة طرق مصر</span>
        <h1 class="text-2xl sm:text-4xl lg:text-5xl font-black text-white leading-[1.52] sm:leading-[1.48]">من نحن: منظومة أوناش إنقاذ أولاد حجازي</h1>
        <p class="text-slate-200 text-sm sm:text-base leading-loose max-w-2xl mx-auto">رسالتنا منذ اليوم الأول هي تحويل لحظة تعطل السيارة على الطريق من أزمة مقلقة إلى تجربة إنقاذ سريعة وآمنة بتكلفة عادلة دون أي استغلال.</p>
      </div>
    </section>

    <section class="py-14 bg-white">
      <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div class="lg:col-span-6 space-y-5">
          <h2 class="text-2xl sm:text-3xl font-black text-slate-900 leading-[1.48]">خبرة ميدانية، سطحات هيدروليكية حديثة، والتزام بالتسعير العادل</h2>
          <p class="text-slate-700 text-sm sm:text-base leading-loose">
            انطلقت <strong class="text-slate-900">أوناش إنقاذ أولاد حجازي</strong> عام {FOUNDING_YEAR} بهدف بناء بديل منظم لخدمات السحب العشوائي على طرق مصر. ومع نمو الحركة المرورية بين <a href="/blog/winch-obour-city.html" class="text-amber-700 underline font-bold">مدينة العبور</a> وشرق القاهرة ومدن الدلتا، استثمرنا في أسطول حديث من الأوناش المسطحة كاملة النزول (Full Flatbed) والونشات الثقيلة المخصصة للوادر والكلاركات.
          </p>
          <p class="text-slate-700 text-sm sm:text-base leading-loose">
            تعمل غرفة العمليات لدينا بنظام التوزيع الذكي المرتبط بـ GPS لتوجيه أقرب سائق من نقطة ارتكازنا بكارفور العبور أو من نقاط التمركز على <a href="/blog/winch-daeri-cairo.html" class="text-amber-700 underline font-bold">الطريق الدائري</a> و<a href="/blog/winch-ismailia-desert-road.html" class="text-amber-700 underline font-bold">طريق الإسماعيلية</a> و<a href="/blog/winch-tagamoa-new-cairo.html" class="text-amber-700 underline font-bold">التجمع الخامس</a>، مما يختصر وقت الانتظار إلى {ETA_RANGE} فقط.
          </p>
          <div class="grid grid-cols-2 gap-3 pt-2">
            <div class="card-light-soft p-4 rounded-2xl">
              <strong class="text-lg font-black text-rescue-700 block">+12 عاماً</strong>
              <span class="text-xs text-slate-600 font-bold">خبرة إنقاذ طرق وسحب سيارات</span>
            </div>
            <div class="card-light-soft p-4 rounded-2xl">
              <strong class="text-lg font-black text-emerald-700 block">100% التزام</strong>
              <span class="text-xs text-slate-600 font-bold">بسعر المكالمة ومنع الإكراميات</span>
            </div>
          </div>
          <div class="flex flex-wrap gap-3 pt-2">
            <a href="tel:{PHONE}" class="px-5 py-3 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm shadow">📞 اتصل بغرفة العمليات: <span dir="ltr">{PHONE_DISPLAY}</span></a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-5 py-3 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-sm shadow">💬 واتساب GPS</a>
            <a href="/services.html" class="px-5 py-3 rounded-xl bg-slate-900 text-white font-bold text-sm">استعراض الخدمات والأوناش</a>
            <a href="/coverage.html" class="px-5 py-3 rounded-xl bg-slate-100 border border-slate-300 text-slate-800 font-bold text-sm">خريطة التغطية</a>
          </div>
        </div>
        <div class="lg:col-span-6 space-y-4">
          <div class="grid grid-cols-2 gap-4">
            <img src="assets/images/thumbs/hegazy_red_truck_branding.webp" alt="ونش أولاد حجازي الهيدروليكي الأحمر" width="560" height="420" loading="lazy" class="rounded-2xl shadow-lg w-full h-64 object-cover">
            <img src="assets/images/thumbs/hegazy_lamborghini_night.webp" alt="نقل سيارة رياضية ليلاً على سطحة أولاد حجازي" width="560" height="420" loading="lazy" class="rounded-2xl shadow-lg w-full h-64 object-cover">
          </div>
          <div class="card-light-soft rounded-2xl p-5 grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs text-slate-700 leading-relaxed">
            <div><strong class="text-slate-900 block mb-1">صيانة وقائية دورية للأسطول</strong>تخضع جميع المكابس الهيدروليكية ووايرات السحب لفحص أسبوعي لضمان سلاسة النزول والتحميل لسيارات الملاكي والفاخرة.</div>
            <div><strong class="text-slate-900 block mb-1">منظومة تتبع وانطلاق فورية</strong>يربط مركز التشغيل طلبك بأقرب سائق عبر GPS في العبور أو المحاور ليصلك بأسرع زمن استجابة في شرق القاهرة.</div>
          </div>
        </div>
      </div>
    </section>

    <section class="py-12 bg-slate-50 border-t border-slate-200">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5">
        <h2 class="text-2xl font-black text-slate-900 text-center">أسئلة متكررة عن أولاد حجازي</h2>
        <div class="space-y-3">{render_faq_cards(faqs_a, light=True)}</div>
      </div>
    </section>
    {get_map_section()}
  </main>
{get_footer(depth=0)}"""
    with open(os.path.join(BASE_DIR, "about.html"), "w", encoding="utf-8") as f:
        f.write(about_html)

    # 2. privacy-policy.html & terms.html
    legal_pages = [
        ("privacy-policy.html", "سياسة الخصوصية وحماية البيانات | أوناش إنقاذ أولاد حجازي",
         f"سياسة الخصوصية وحماية بيانات العملاء والمواقع الجغرافية لدى أوناش إنقاذ أولاد حجازي 24 ساعة. تواصل معنا الآن على {PHONE_DISPLAY} لطلب ونش إنقاذ سريع وآمن.",
         "سياسة الخصوصية وحماية بيانات العملاء",
         [
             ("طبيعة البيانات المستخدمة وقت طلب الونش", "نجمع فقط الحد الأدنى اللازم لتنفيذ مهمة الإنقاذ بنجاح: اسم العميل، رقم الهاتف للتواصل عند الاقتراب، موقع الالتقاط المرسل طوعياً عبر واتساب أو المكالمة، وفئة المركبة لتجهيز الونش المناسب."),
             ("سرية الإحداثيات والمواقع الجغرافية (GPS)", "تُستخدم إحداثيات اللوكيشن حصرياً لتوجيه سائق الونش إلى موقع العطل وتحديد أقصر مسار وصول، ولا تتم مشاركتها أو بيعها لأي جهات تسويقية خارجية."),
             ("ملفات تعريف الارتباط وتحليلات الأداء", "يستخدم الموقع قياسات إحصائية قياسية عبر Google Tag Manager لتحسين سرعة التحميل ومعرفة المحاور الأكثر طلباً لزيادة تمركز الأوناش فيها."),
             ("تحديث السياسة وحقوق العملاء", f"لأي استفسار يتعلق بالبيانات أو السجلات يمكنك التواصل مع إدارة التشغيل مباشرة عبر {PHONE_DISPLAY} أو زيارة صفحة <a href=\"/contact.html\" class=\"text-amber-700 underline font-bold\">اتصل بنا</a>."),
         ]),
        ("terms.html", "الشروط والأحكام وسياسة التسعير - أوناش أولاد حجازي",
         f"الشروط والأحكام المنظمة لخدمات سحب السيارات والمعدات مع أوناش إنقاذ أولاد حجازي 24 ساعة. اطلب الآن {PHONE_DISPLAY} بدون إكرامية والتزام تام بالسعر المسبق.",
         "الشروط والأحكام وسياسة التشغيل والتسعير",
         [
             ("نطاق تقديم الخدمة والموافقة على السعر المسبق", "يلتزم فريق أولاد حجازي بتحديد السعر التقديري والنهائي في المكالمة أو محادثة واتساب قبل تحرك الونش، وتُعد موافقة العميل الهاتفية تفويضاً بتحرك الوحدة."),
             ("الأوراق الرسمية وسلامة الحمولة", "يُشترط وجود مالك السيارة أو تفويض قانوني أو ما يثبت الحيازة السليمة للمركبة عند السحب، كما يُرجى تفريغ المتعلقات الشخصية الثمينة من مقصورة السيارة قبل التحميل."),
             ("حالات الإلغاء بعد تحرك الونش", "في حال إلغاء الطلب قبل تحرك السائق من نقطة الارتكاز لا تُفرض أي رسوم نهائياً؛ أما بعد وصول السائق لموقع العميل فتُقدر تكلفة المشوار الأدنى بشفافية تامة."),
             ("منع الإكراميات وحماية حقوق العميل", f"تمنع الشركة فرض أي إكرامية أو رسوم غير متفق عليها في السعر الأساسي. لأي ملاحظات فورية تواصل مباشرة على {PHONE_DISPLAY} أو <a href=\"/pricing.html\" class=\"text-amber-700 underline font-bold\">راجع سياسة الأسعار</a>."),
         ]),
    ]
    for slug, t, d, h1, blocks in legal_pages:
        check_meta(slug, t, d)
        u = f"{DOMAIN}/{slug}"
        b_html = "\n".join(
            f'<div class="card-light rounded-2xl p-6 space-y-2"><h2 class="text-lg font-black text-slate-900">{bt}</h2><p class="text-sm text-slate-700 leading-relaxed">{bp}</p></div>'
            for bt, bp in blocks
        )
        out = f"""{get_head(t, d, u, depth=0)}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), (h1, u)])}
</head>
{get_header("contact", depth=0)}
  <main id="main-content">
    <section class="bg-[#182234] text-white py-12 border-b border-slate-700/80 text-center">
      <div class="max-w-4xl mx-auto px-4 space-y-3">
        <h1 class="text-2xl sm:text-4xl font-black text-white leading-[1.52] sm:leading-[1.48]">{h1}</h1>
        <p class="text-slate-200 text-xs sm:text-sm leading-relaxed">آخر تحديث: ديسمبر 2026 • أوناش إنقاذ أولاد حجازي</p>
      </div>
    </section>
    <section class="py-12 bg-slate-50">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5">
        {b_html}
        <div class="bg-[#1e293b] border border-slate-700/80 text-white rounded-2xl p-5 flex flex-col sm:flex-row items-center justify-between gap-4">
          <div class="text-xs">
            <strong class="text-amber-400 text-sm block font-black">هل تحتاج مساعدة طارئة الآن على الطريق؟</strong>
            <span class="text-slate-300">فريق أوناش أولاد حجازي جاهز على مدار 24 ساعة بالعبور والدائري ومصر.</span>
          </div>
          <div class="flex flex-wrap items-center gap-2.5 shrink-0">
            <a href="tel:{PHONE}" class="px-4 py-2.5 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-xs">📞 <span dir="ltr">{PHONE_DISPLAY}</span></a>
            <a href="tel:{PHONE_ALT}" class="px-4 py-2.5 rounded-xl bg-slate-800 border border-slate-700 text-white font-bold text-xs" dir="ltr">📱 {PHONE_ALT}</a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-4 py-2.5 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-xs">💬 واتساب GPS</a>
          </div>
        </div>
        <div class="text-center pt-4 space-x-3 space-x-reverse text-xs font-bold">
          <a href="/" class="text-rescue-700 underline">العودة للرئيسية</a> •
          <a href="/services.html" class="text-slate-700 underline">خدماتنا</a> •
          <a href="/pricing.html" class="text-slate-700 underline">الأسعار</a> •
          <a href="/contact.html" class="text-slate-700 underline">اتصل بنا</a>
        </div>
      </div>
    </section>
  </main>
{get_footer(depth=0)}"""
        with open(os.path.join(BASE_DIR, slug), "w", encoding="utf-8") as f:
            f.write(out)
    print("✓ Built about.html, privacy-policy.html, terms.html")


def build_videos():
    videos_data = [
        {
            "slug": "lamborghini-night-rescue.html",
            "title": "فيديو سحب لامبورجيني هوراكان ليلاً بسطحة - أولاد حجازي",
            "meta_desc": f"فيديو حقيقي لسحب سيارة لامبورجيني ليلاً بأوناش أولاد حجازي المسطحة في القاهرة بدون خدش أو إكرامية. اتصل {PHONE_DISPLAY} 24 ساعة لأقرب ونش في 10 دقائق.",
            "video_file": "hegazy_lamborghini_vip_night.mp4",
            "poster_file": "poster_lamborghini_night.webp",
            "duration": "PT45S",
            "duration_sec": 45,
            "upload_date": "2026-11-06T20:00:00+02:00",
            "car_badge": "سوبر كار VIP",
            "headline": "توثيق بالفيديو: سحب وتأمين سيارة لامبورجيني هوراكان ليلاً",
            "intro_p": "تحتاج سيارات السوبر كار والسيارات الرياضية الفاخرة مثل لامبورجيني وبورش وفيراري معاملة هندسية دقيقة وقت النقل. يوثق هذا الفيديو عملية سحب سيارة لامبورجيني ليلاً بواسطة أسطول أوناش أولاد حجازي الهيدروليكي الحديث.",
            "points": [
                ("زاوية ميلان هيدروليكية منخفضة للغاية", "الخلوص الأرضي في اللامبورجيني لا يتجاوز 10 سم؛ لذلك نزلت الطبلية الهيدروليكية حتى مستوى الأسفلت بالكامل دون ملامسة الصدام الرياضي."),
                ("تثبيت حصري بأربطة الإطارات المطاطية", "تم الربط حول العجلات الأربع بأحزمة مطاطية مبطنة دون وضع أي خطافات معدنية في الشاسيه أو نظام التعليق الرياضي."),
                ("تأمين مروري وإضاءات ليد ليلية", "تغطي وحداتنا الطرق السريعة كالدائري وطريق الإسماعيلية والتجمع بإضاءات تحذيرية واضحة ليلاً."),
            ],
            "extra_links": [
                ("/blog/vip-zero-car-transport.html", "دليل نقل السيارات الفاخرة والزيرو"),
                ("/blog/luxury-sports-car-zero-clearance.html", "بروتوكول تحميل السيارات المهبطة"),
                ("/blog/winch-tagamoa-new-cairo.html", "ونش التجمع الخامس والقاهرة الجديدة"),
            ],
        },
        {
            "slug": "caterpillar-loader-transport.html",
            "title": "فيديو نقل لودر كاتربيلر CAT 930 للمواقع - أولاد حجازي",
            "meta_desc": f"فيديو تحميل ونقل لودر كاتربيلر CAT 930 ومعدات المصانع بأوناش أولاد حجازي الهيدروليكية. اتصل {PHONE_DISPLAY} 24 ساعة بالعبور والقاهرة لأسرع نقل آمن.",
            "video_file": "hegazy_caterpillar_loader_day.mp4",
            "poster_file": "poster_caterpillar_loader.webp",
            "duration": "PT35S",
            "duration_sec": 35,
            "upload_date": "2026-11-06T20:30:00+02:00",
            "car_badge": "معدات هندسية CAT 930",
            "headline": "توثيق بالفيديو: تحميل ونقل لودر كاتربيلر CAT 930 للمشروعات",
            "intro_p": "يغطي أسطول أوناش أولاد حجازي نقل اللوادر والكلاركات ومعدات البناء إلى مصانع العبور والعاشر وبدر ومواقع العاصمة الإدارية بسرعة وثبات ميكانيكي كامل.",
            "points": [
                ("طبلية صلب مقواة للأوزان الثقيلة", "مكابس هيدروليكية مزدوجة ترفع الحمولات الشاقة دون التواء أو اهتزاز أثناء الصعود."),
                ("جنازير ومشدات عزم ثقيلة معتمدة", "ربط اللودر من أربع نقاط أساسية على الشاسيه لضمان الثبات على المنحنيات السريعة والطرق الصحراوية."),
                ("تخطيط مسار النقل والارتفاعات", "معرفة دقيقة بارتفاعات الكباري ومحاور النقل الثقيل لتوصيل المعدة دون أي عوائق."),
            ],
            "extra_links": [
                ("/blog/winch-obour-industrial-zone.html", "ونش نقل معدات المنطقة الصناعية بالعبور"),
                ("/blog/forklift-bobcat-caravan-transport.html", "نقل الكلاركات والبوب كات والكرفانات"),
                ("/blog/winch-new-capital.html", "ونش العاصمة الإدارية الجديدة"),
            ],
        },
        {
            "slug": "commercial-truck-rescue.html",
            "title": "فيديو إنقاذ سيارة نقل تجاري بحمولتها - أولاد حجازي",
            "meta_desc": f"فيديو إنقاذ شاحنة بضائع محملة ليلاً على الطريق السريع بأوناش أولاد حجازي دون تفريغ الحمولة. اتصل الآن {PHONE_DISPLAY} لوصول ونش خلال 10 دقائق 24 ساعة.",
            "video_file": "hegazy_commercial_pickup_night.mp4",
            "poster_file": "poster_commercial_pickup.webp",
            "duration": "PT40S",
            "duration_sec": 40,
            "upload_date": "2026-11-06T21:00:00+02:00",
            "car_badge": "نقل بضائع وتجاري",
            "headline": "توثيق بالفيديو: إنقاذ وسحب سيارة نقل تجاري بحمولتها ليلاً",
            "intro_p": "يوثق هذا المقطع قدرة أوناش أولاد حجازي على رفع وسحب سيارة بيك آب ونقل تجاري بكامل بضائعها على الطريق السريع ليلاً دون الحاجة لتفريغ الشحنة.",
            "points": [
                ("سحب بحمولة كاملة دون تفريغ", "ونش سحب جبار يسحب السيارة التجارية المحملة على الطبلية في دقائق، ما يحفظ الشحنة من التلف والتأخير."),
                ("تثبيت إضافي للطرود والصناديق", "تأمين شبكة الأحزمة حول البضائع لمنع أي انزلاق أثناء السير على المحاور السريعة."),
                ("إنارة تحذيرية واضحة ليلاً", "أضواء محيطية تنبه المركبات القادمة من مسافة بعيدة على الطريق الدائري والإسماعيلية."),
            ],
            "extra_links": [
                ("/blog/winch-salam-herfeyein-nahda.html", "ونش السلام والحرفيين وسوق العبور"),
                ("/blog/winch-ismailia-desert-road.html", "ونش طريق مصر الإسماعيلية الصحراوي"),
                ("/services.html#commercial-pickups", "خدمات نقل السيارات التجارية"),
            ],
        },
    ]

    for v in videos_data:
        check_meta(v["slug"], v["title"], v["meta_desc"])
        page_url = f"{DOMAIN}/videos/{v['slug']}"
        video_url = f"{DOMAIN}/assets/videos/{v['video_file']}"
        poster_url = f"{DOMAIN}/assets/images/{v['poster_file']}"

        video_schema = {
            "@type": "VideoObject",
            "name": v["headline"],
            "description": v["meta_desc"],
            "thumbnailUrl": poster_url,
            "uploadDate": v["upload_date"],
            "duration": v["duration"],
            "contentUrl": video_url,
            "embedUrl": page_url,
        }
        pts = "\n".join(
            f'<div class="card-light rounded-2xl p-5 space-y-1.5"><h3 class="text-base font-black text-slate-900">{pt}</h3><p class="text-xs sm:text-sm text-slate-700 leading-relaxed">{pd}</p></div>'
            for pt, pd in v["points"]
        )
        related = "\n".join(
            f'<a href="{href}" class="px-4 py-2.5 rounded-xl bg-white border border-slate-300 hover:border-amber-500 text-slate-800 font-bold text-xs transition">{lbl} ←</a>'
            for href, lbl in v["extra_links"]
        )
        others = "\n".join(
            f"""<a href="/videos/{ov['slug']}" class="card-light rounded-2xl p-3 flex items-center gap-3 hover:border-amber-500 transition">
              <img src="../assets/images/{ov['poster_file']}" alt="{ov['headline']}" width="96" height="64" class="w-24 h-16 rounded-xl object-cover shrink-0 bg-black">
              <span class="text-xs font-black text-slate-900 line-clamp-2">{ov['headline']}</span>
            </a>"""
            for ov in videos_data if ov["slug"] != v["slug"]
        )

        out = f"""{get_head(v['title'], v['meta_desc'], page_url, depth=1, og_image=poster_url)}
  {generate_local_business_schema(v['headline'], v['meta_desc'], page_url, extra_nodes=[video_schema])}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("فيديوهات الإنقاذ", f"{DOMAIN}/#videos"), (v['headline'], page_url)])}
</head>
{get_header("services", depth=1)}
  <main id="main-content" class="bg-slate-50 pb-14">
    <div class="bg-[#182234] text-white py-10 sm:py-12 border-b border-slate-700/80">
      <div class="max-w-5xl mx-auto px-4 space-y-4">
        <nav class="text-xs text-slate-300 flex items-center gap-2 font-bold" aria-label="مسار التنقل">
          <a href="/" class="hover:text-amber-400">الرئيسية</a><span>/</span>
          <a href="/#videos" class="hover:text-amber-400">فيديوهات العمليات</a><span>/</span>
          <span class="text-amber-300 truncate">{v['headline']}</span>
        </nav>
        <span class="inline-block px-3 py-1 rounded-full text-xs font-black bg-amber-500/20 text-amber-300 border border-amber-500/30">{v['car_badge']} • {v['duration_sec']} ثانية</span>
        <h1 class="text-2xl sm:text-4xl font-black text-white leading-[1.52] sm:leading-[1.48]">{v['headline']}</h1>
      </div>
    </div>

    <article class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 pt-8 space-y-8">
      <div class="rounded-3xl overflow-hidden bg-slate-900 border-2 border-amber-500/40 shadow-2xl p-2 sm:p-4">
        <div class="aspect-[9/16] max-h-[580px] mx-auto rounded-2xl overflow-hidden bg-black">
          <video controls playsinline preload="metadata" poster="../assets/images/{v['poster_file']}" class="w-full h-full object-cover">
            <source src="../assets/videos/{v['video_file']}" type="video/mp4">
            <track kind="captions" src="../assets/videos/captions.vtt" srclang="ar" label="عربي" default>
          </video>
        </div>
      </div>

      <div class="bg-[#1e293b] border border-slate-700/80 text-white rounded-2xl p-5 flex flex-col sm:flex-row items-center justify-between gap-4">
        <div>
          <strong class="text-sm font-black block leading-relaxed">تحتاج ونش إنقاذ بنفس مستوى الأمان الآن؟</strong>
          <span class="text-xs text-amber-300 leading-relaxed">وصول في {ETA_RANGE} حول العبور وشرق القاهرة والدائري</span>
        </div>
        <div class="flex flex-wrap items-center gap-2.5 w-full sm:w-auto">
          <a href="tel:{PHONE}" class="flex-1 sm:flex-initial px-5 py-3 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm text-center">📞 <span dir="ltr">{PHONE_DISPLAY}</span></a>
          <a href="tel:{PHONE_ALT}" class="px-4 py-3 rounded-xl bg-slate-800 border border-slate-600 text-white font-bold text-xs text-center" dir="ltr">📱 {PHONE_ALT}</a>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-5 py-3 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-bold text-sm">💬 واتساب</a>
        </div>
      </div>

      <div class="space-y-4">
        <h2 class="text-xl sm:text-2xl font-black text-slate-900 leading-[1.48]">التفاصيل الهندسية لعملية السحب والتأمين</h2>
        <p class="text-slate-700 text-sm sm:text-base leading-loose">{v['intro_p']}</p>
        <div class="space-y-3">{pts}</div>
        <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs sm:text-sm">
          <span class="font-bold text-slate-800">للحجز المباشر أو طلب ونش طوارئ فوري بنفس المعايير تواصل مع غرفة العمليات:</span>
          <a href="tel:{PHONE}" class="px-4 py-2 rounded-xl bg-rescue-600 text-white font-black shrink-0" dir="ltr">📞 {PHONE_DISPLAY}</a>
        </div>
      </div>

      <div class="space-y-3">
        <h3 class="text-lg font-black text-slate-900">أدلة وصفحات مرتبطة بالخدمة</h3>
        <div class="flex flex-wrap gap-2.5">{related}</div>
      </div>

      <div class="space-y-3 pt-4 border-t border-slate-200">
        <h3 class="text-lg font-black text-slate-900">فيديوهات أخرى من أسطول أولاد حجازي</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">{others}</div>
      </div>
    </article>
  </main>
{get_footer(depth=1)}"""
        with open(os.path.join(VIDEOS_DIR, v["slug"]), "w", encoding="utf-8") as f:
            f.write(out)
    print("✓ Built 3 /videos/*.html watch pages")


if __name__ == "__main__":
    build_homepage()
    build_services()
    build_pricing()
    build_contact()
    build_about_and_legal()
    build_videos()
