import os
import json
import sys

sys.path.append(r"D:\winch-hegazy\scripts")
from build_winch_helpers import (
    DOMAIN,
    BRAND_NAME,
    PHONE,
    PHONE_DISPLAY,
    PHONE_TEL,
    PHONE_ALT,
    WHATSAPP_LINK,
    MAPS_URL,
    LASTMOD_ISO,
    FOUNDING_YEAR,
    get_head,
    get_header,
    get_footer,
    generate_local_business_schema,
    generate_faq_schema,
    generate_breadcrumb_schema,
)
from data_geo_obour_east import DISTRICTS_DATA
from data_geo_highways_govs import HIGHWAYS_GOVS_DATA
from data_guides import GUIDES_DATA
from data_expansion_part1 import EXPANSION_DISTRICTS_28
from data_expansion_part2 import EXPANSION_GOVS_HIGHWAYS_14, EXPANSION_GUIDES_14
from data_expansion_part3 import EXPANSION_PART3_GEO_48, EXPANSION_PART3_GUIDES_12
from data_expansion_part4 import EXPANSION_PART4_GEO_5, EXPANSION_PART4_GUIDES_2

BASE_DIR = r"D:\winch-hegazy"
BLOG_DIR = os.path.join(BASE_DIR, "blog")
os.makedirs(BLOG_DIR, exist_ok=True)


def make_mobile_first_desc(area: str, eta: str, raw_desc: str) -> str:
    """Guarantee phone 01032194206 appears inside first 105 chars & total length is 138..155."""
    if len(raw_desc) <= 155 and len(raw_desc) >= 136 and PHONE in raw_desc[:110]:
        return raw_desc
    # Build crisp high-CTR snippet with hotline visible early on mobile SERP
    clean = (
        f"ونش إنقاذ {area} خلال {eta}. اتصل الآن {PHONE_DISPLAY} 24 ساعة أو أرسل موقعك واتساب "
        f"لسحب سيارتك بسطحة هيدروليك آمنة في {area} بأرخص سعر بدون إكرامية."
    )
    if len(clean) < 138:
        clean += " خدمة فورية معتمدة."
    if len(clean) > 155:
        clean = (
            f"ونش إنقاذ {area} في {eta}. اتصل {PHONE_DISPLAY} 24 ساعة أو واتساب لسحب السيارات "
            f"بسطحة هيدروليك آمنة في {area} بأفضل سعر عادل بدون إكرامية."
        )
    if len(clean) > 155:
        clean = clean[:152].rsplit(" ", 1)[0] + "."
    return clean


def make_guide_desc(badge: str, h1: str, raw_desc: str) -> str:
    if 138 <= len(raw_desc) <= 156 and PHONE in raw_desc[:110]:
        return raw_desc
    short_topic = h1.split(":")[0].strip()
    if len(short_topic) > 48:
        short_topic = short_topic[:46].rsplit(" ", 1)[0]
    d = (
        f"{short_topic} — اتصل {PHONE_DISPLAY} 24 ساعة أو واتساب لطلب ونش مسطح آمن مع أوناش أولاد حجازي "
        f"({badge}) بأرخص سعر بدون إكرامية وبوصول فوري."
    )
    if len(d) > 156:
        d = d[:153].rsplit(" ", 1)[0] + "."
    return d


def pick_brand_alias(idx: int) -> str:
    aliases = [
        "أوناش إنقاذ أولاد حجازي",
        "فريق أولاد حجازي للطوارئ",
        "منظومة أوناش حجازي الهيدروليكية",
        "أسطول أولاد حجازي الميداني",
        "وحدات إنقاذ أولاد حجازي السريعة",
        "شركة أولاد حجازي لسحب السيارات",
    ]
    return aliases[idx % len(aliases)]


def pick_op_word(idx: int, options: list) -> str:
    return options[idx % len(options)]


def render_faqs(faqs: list) -> str:
    blocks = []
    for i, (q, a) in enumerate(faqs):
        op = " open" if i == 0 else ""
        blocks.append(
            f"""<details class="card-light rounded-2xl p-5 group transition"{op}>
          <summary class="font-black text-slate-900 text-sm sm:text-base cursor-pointer flex items-center justify-between gap-3 list-none">
            <span>{q}</span>
            <span class="text-amber-600 text-lg shrink-0 group-open:rotate-45 transition-transform">+</span>
          </summary>
          <p class="mt-3 pt-3 border-t border-slate-100 text-xs sm:text-sm text-slate-700 leading-relaxed">{a}</p>
        </details>"""
        )
    return "\n        ".join(blocks)


def render_geo_article(item: dict, idx: int) -> str:
    slug = item["slug"]
    area = item["area"]
    eta = item["eta"]
    base = item["base"]
    title = item["title"]
    desc = make_mobile_first_desc(area, eta, item["desc"])
    page_url = f"{DOMAIN}/blog/{slug}"
    img_url = f"{DOMAIN}/assets/images/{item['img']}"
    brand_a = pick_brand_alias(idx)
    brand_b = pick_brand_alias(idx + 3)

    # Rotate distinct section headings and analytical transitions per index with independent strides
    h2_cov = [
        f"خريطة التغطية والمناطق المخدومة داخل {area}",
        f"تفاصيل الانتشار الميداني والشوارع الحيوية في {area}",
        f"أهم الشوارع والمحاور المغطاة لحظياً داخل {area}",
        f"نطاق حركة وحدات الإنقاذ في {area} ومحيطها",
        f"أين تتمركز سياراتنا داخل {area} وكيف تغطي كل قطاع؟",
        f"محطات ومعالم التغطية السريعة داخل {area}",
        f"نقاط الاستجابة الأولى في {area} والشوارع المتاخمة",
        f"كيف تصل أوناشنا سريعاً إلى مختلف ميادين {area}؟",
        f"التوزيع الجغرافي لوحدات السحب حول {area}",
    ][idx % 9]

    h2_srv = [
        f"باقة خدمات إنقاذ وسحب المركبات المتاحة في {area}",
        f"أنواع الأعطال والمركبات التي يتولاها أسطولنا داخل {area}",
        f"تجهيزات السحب، الإطارات، والبدرومات المتوفرة في {area}",
        f"حلول الطوارئ والسطحات المجهزة لسائقي {area}",
        f"ما الذي يقدمه فريقنا عند تعطل مركبتك داخل {area}؟",
        f"خدمات الملاكي، الدفع الرباعي، والنقل في {area}",
        f"قدرات الأوناش الهيدروليكية والمساعدة الفورية في {area}",
    ][idx % 7]

    h2_fleet = [
        f"ملاءمة نوع الونش لطبيعة طرق وتقاطعات {area}",
        f"تحليل مسارات {area} واختيار الطبلية الهيدروليكية المناسبة",
        f"هندسة التحميل الآمن لحماية سيارتك على طرق {area}",
        f"كيف نحمي العفشة والفتيس أثناء النقل من {area}؟",
        f"تجهيزات الرفع ومنع الاحتكاك داخل طرق {area}",
        f"مواصفات الأسطول العامل في قطاع {area}",
        f"الضوابط الفنية للتحميل ومراكز الصيانة قرب {area}",
    ][(idx * 2 + 1) % 7]

    h2_price = [
        f"سياسة التسعير وتقديرات التكلفة في {area}",
        f"تكلفة طلب ونش إنقاذ داخل {area} وإلى المحاور المجاورة",
        f"كيف تحصل على سعر شفاف وعادل عند الطلب من {area}؟",
        f"تفاصيل حساب الرحلات والنقل من {area} إلى الورش والتوكيلات",
        f"ضمان التكلفة الصافية ومنع الإكراميات في {area}",
        f"أمثلة التسعيرة المعلنة لرحلات السحب داخل {area}",
        f"معايير حساب السعر النهائي لخدمة {area}",
    ][(idx + 3) % 7]

    h2_safe = [
        f"إرشادات الأمان الفوري للسائقين المتعطلين في {area}",
        f"ماذا تفعل في الدقائق الأولى بعد توقف سيارتك داخل {area}؟",
        f"خطوات تأمين الركاب والسيارة لحين وصول السائق إلى {area}",
        f"قواعد الوقوف الصحيح وطلب المساعدة السريعة داخل {area}",
        f"بروتوكول السلامة المرورية عند أعطال {area}",
        f"توجيهات ميدانية تضمن سلامتك على طرق {area}",
    ][(idx + 2) % 6]

    h2_faq = [
        f"إجابات الأسئلة المتكررة حول ونش إنقاذ {area}",
        f"أكثر استفسارات أصحاب السيارات عن خدمات {area}",
        f"أسئلة شائعة بشأن التوقيت والتكلفة والأمان في {area}",
        f"كل ما تسأل عنه قبل طلب الونش داخل {area}",
        f"توضيحات هامة لرواد طرق {area} حول الخدمة 24 ساعة",
        f"الأسئلة الأكثر طرحاً من عملائنا في {area}",
    ][(idx + 4) % 6]

    # Rich local landmark cards (4-6 items per page)
    lm_html = []
    verb_lm = ["يتمركز فريقنا قرب", "نوفر استجابة عاجلة بمحيط", "تصل سطحاتنا سريعاً إلى", "تخدم دورياتنا قطاع", "ندعم السائقين أمام"]
    for li, (lname, ldesc) in enumerate(item["landmarks"]):
        vb = verb_lm[(idx + li) % len(verb_lm)]
        lm_html.append(
            f"""<div class="card-light rounded-2xl p-5 space-y-2 border-r-4 border-amber-500">
              <h3 class="text-sm sm:text-base font-black text-slate-900">{lname}</h3>
              <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">{vb} <strong>{lname}</strong> في نطاق <strong>{area}</strong>: {ldesc}</p>
            </div>"""
        )

    # Rich pricing examples grounded with local route names
    pr_html = []
    for ri, (rname, rprice) in enumerate(item["pricing_routes"]):
        pr_html.append(
            f"""<div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 p-4 rounded-2xl bg-white border border-slate-200">
              <span class="text-xs sm:text-sm font-bold text-slate-800">{rname}</span>
              <span class="text-xs sm:text-sm font-black text-rescue-700 bg-rescue-50 px-3 py-1 rounded-full shrink-0">{rprice}</span>
            </div>"""
        )

    # Neighbor cluster links (strictly internal & contextual)
    nlinks_html = []
    for nslug, nlabel in item["neighbor_links"]:
        nlinks_html.append(
            f'<a href="/blog/{nslug}" class="p-3 rounded-xl bg-white border border-slate-300 hover:border-amber-500 hover:text-rescue-700 text-xs font-bold text-slate-800 transition text-center">{nlabel} ←</a>'
        )

    # Build uniquely textured safety steps interwoven with area & local tip
    # Varied safety steps (rotating phrasing across 6 styles to stay < 20% 5-gram overlap)
    style = idx % 6
    base_short = base.split("—")[0].strip()
    if style == 0:
        step_list = [
            f"انحرف بالمركبة إلى أقصى الرصيف الأيمن داخل <strong>{area}</strong> وبعيداً عن حارات الحركة السريعة.",
            f"فعّل فلاشرات الطوارئ فوراً خصوصاً قبل مطالع ومنحنيات <strong>{base_short}</strong>.",
            f"ثبّت مثلث الإنذار العاكس على مسافة 50 متراً خلف سيارتك لتنبيه السائقين في <strong>{area}</strong>.",
            f"تواصل معنا على <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> أو أرسل موقعك الجغرافي بالواتساب لتوجيه السائق.",
            f"راجع القيمة الإجمالية مع مشرف <strong>{brand_a}</strong> واحفظ بيانات السائق ورقم لوحة السطحة لحين الوصول خلال {eta}.",
        ]
    elif style == 1:
        step_list = [
            f"أبعد السيارة عن منتصف نهر الطريق في <strong>{area}</strong> والتزم جانب الأمان الأيمن قدر الاستطاعة.",
            f"أنِر جميع إشارات التنبيه الرباعية لتوضيح موقعك للقادمين باتجاه <strong>{base_short}</strong>.",
            f"انقل الأطفال والركاب لمكان محمي خلف السور أو الرصيف البعيد عن أسفلت <strong>{area}</strong>.",
            f"اطلب غرفة التشغيل هاتفياً عبر <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> وشارك علامة الـ GPS على واتساب.",
            f"ثبّت التكلفة المتفق عليها قبل تحرك الونش واستقبل وحدة <strong>{brand_a}</strong> خلال {eta}.",
        ]
    elif style == 2:
        step_list = [
            f"توقف فور سماع صوت غير معتاد بمحيط <strong>{area}</strong> ولا تضغط على الموتور لمسافة إضافية.",
            f"شغّل التحذير الضوئي وضع مثلث السلامة خلف مركبتك قرب منطقة <strong>{base_short}</strong>.",
            f"احمِ أسرتك بالابتعاد عن حارة الطوارئ في نطاق <strong>{area}</strong> أثناء انتظار وحدة الإنقاذ.",
            f"أبلغ موظف الاستجابة السريعة على <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> بنوع السيارة وموقعك بالواتساب.",
            f"تأكد من وصول سائق <strong>{brand_a}</strong> في غضون {eta} بتكلفة معلنة مسبقاً دون إكرامية.",
        ]
    elif style == 3:
        step_list = [
            f"استغل القصور الذاتي للتهدئة والوقوف يميناً في شوارع ومحاور <strong>{area}</strong> دون فرملة مفاجئة.",
            f"ضع السيارة في وضع Parking P وارفع فرامل اليد بإحكام بمحيط <strong>{base_short}</strong>.",
            f"راقب تدفق السيارات قبل فتح الأبواب في نطاق <strong>{area}</strong> وضع المثلث التحذيري خلفك.",
            f"أرسل موقعك الدقيق واتساب أو اتصل فوراً على <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a>.",
            f"تسلّم سيارة <strong>{brand_a}</strong> المسطحة خلال {eta} ووجّه السائق للورشة أو التوكيل المطلوب.",
        ]
    elif style == 4:
        step_list = [
            f"اتخذ أقصى جانب آمن متاح بمحاذاة رصيف <strong>{area}</strong> لتجنب مفاجآت الزحام.",
            f"حافظ على وضوح رؤية السيارة بإضاءة الفلاشرات والمصابيح الجانبية نحو <strong>{base_short}</strong>.",
            f"تفادَ محاولات الجر العشوائية بالحبال غير المتخصصة داخل <strong>{area}</strong> حفاظاً على الجيربوكس.",
            f"حاور مركز الطوارئ على <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> وأرسل موقع الخريطة لحظياً.",
            f"تابع انطلاق فريق <strong>{brand_a}</strong> الذي يغطي قطاعك خلال {eta} بسعر موثق قبل التحرك.",
        ]
    else:
        step_list = [
            f"أركن سيارتك في نقطة متسعة واضحة الرؤية داخل قطاع <strong>{area}</strong> بعيداً عن المنعطفات.",
            f"نبّه المارة والمركبات القادمة من مسافة 50 متراً خلف موقعك باتجاه <strong>{base_short}</strong>.",
            f"اخرج والركاب بعيداً عن المسارات المتحركة لحين وصول السطحة الهيدروليكية في <strong>{area}</strong>.",
            f"تواصل هاتفيّاً مع الخط الرئيسي <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> وارفع إحداثياتك بالواتساب.",
            f"راجع التسعيرة المتفق عليها واستلم سيارتك بأمان عبر <strong>{brand_a}</strong> خلال {eta}.",
        ]
    ol_steps_titles = [
        "الخطوة الأولى: تأمين المركبة",
        "الخطوة الثانية: التحذير الضوئي",
        "الخطوة الثالثة: حماية الركاب",
        "الخطوة الرابعة: طلب GPS الفوري",
        "الخطوة الخامسة: تأكيد السعر والوصول",
    ]
    ol_html = "\n          ".join(
        f'''<div class="article-step-card" tabindex="0">
              <span class="article-step-num" aria-hidden="true">0{si + 1}</span>
              <div class="relative z-10 space-y-2">
                <span class="inline-block px-2.5 py-0.5 rounded-full bg-orange-700 text-white font-black text-[11px] shadow-sm">{ol_steps_titles[si]}</span>
                <p class="step-body-txt leading-relaxed text-xs sm:text-sm font-semibold">{st}</p>
              </div>
            </div>'''
        for si, st in enumerate(step_list)
    )

    # Rotate 5 unique service framing sets for low shingle overlap
    s_sets = [
        [
            f"<strong>سطحة هيدروليك للملاكي والكهرباء في {area}:</strong> تحمي طبلية النزول الكامل إكصدامات السيارات الرياضية وبطاريات السيارات الكهربائية أثناء الرفع داخل {area}.",
            f"<strong>حماية الجير الأوتوماتيك والـ CVT داخل {area}:</strong> الاعتماد الكلي على الرفع الأفقي للأربع عجلات بدلاً من الجر لمنع احتكاك التروس والمحاور.",
            f"<strong>سحب احترافي من الجراجات السفلية في {area}:</strong> سيارات خدمة مدمجة الارتفاع لإخراج الأعطال من البدرومات الضيقة نحو الطبلية بالخارج.",
            f"<strong>إنقاذ البطاريات والكاوتش في نطاق {area}:</strong> إصلاح أو شحن فوري بالموقع عند التوقف المفاجئ دون تكلفة سحب زائدة.",
            f"<strong>نقل المعدات والجامبو بمحيط {area}:</strong> جاهزية متكاملة لشحن عربات البضائع بحمولتها والكلاركات والمعدات نحو المناطق المجاورة.",
        ],
        [
            f"<strong>أوناش VIP منخفضة الزاوية في {area}:</strong> صعود مريح لسيارات السبور والمركبات المنخفضة بأربطة كاوتش مطاطية لا تمس الجنوط في {area}.",
            f"<strong>تأمين الدفع الرباعي AWD على طرق {area}:</strong> حمل العجلات الأربع ثابتة بالكامل لحماية علبة الدبل وأنظمة الثبات الإلكتروني.",
            f"<strong>فك القير الإلكتروني وزلاجات العجل بـ {area}:</strong> التعامل الهادئ مع الأعطال التي تمنع دوران الإطارات في المواقف والممرات الضيقة.",
            f"<strong>دعم الإطار والوقود السريع حول {area}:</strong> توصيل وقود طوارئ أو استبدال العجل التالف في دقائق عبر وحدة الصيانة السريعة.",
            f"<strong>شحن الفود تراك والكرفانات والنقل في {area}:</strong> طبالي ممتدة ومشدات Ratchet لحماية العربات التجارية والمعدات الثقيلة حتى 15 طن.",
        ],
        [
            f"<strong>تحميل آمن دون خدش لسيارات {area}:</strong> تنفرد أوناشنا بنزول الطبلية لمستوى الأسفلت لإدخال سيارات الملاكي والفاخرة بأقل زاوية ميل ممكنة في {area}.",
            f"<strong>أمان تام للفتيس والحساسات بطرق {area}:</strong> لن يدور إطار واحد على الأرض طوال الطريق نحو الورشة أو التوكيل لحفظ عفشة سيارتك.",
            f"<strong>انتشال الأعطال من البدرومات داخل {area}:</strong> معدات دخول منخفضة الارتفاع مخصصة لأبراج السكن ومواقف المولات والمصالح الحكومية.",
            f"<strong>شحن بطاريات 12/24 فولت في {area}:</strong> وحدات إغاثة سريعة تعالج توقف التشغيل الكهربائي في الدقائق الأولى دون نقل كامل إذا أمكن.",
            f"<strong>سحب البضائع والكلاركات قرب {area}:</strong> دعم صناعي وتجاري مستمر للسيارات الربع نقل والجامبو المحملة واللوادر الخفيفة.",
        ],
        [
            f"<strong>تغطية السيارات الحديثة والهايبرد داخل {area}:</strong> رفع مسطح أفقي يمنع توليد التيار العكسي أو تضرر علب التروس والبطارية الهجينة في {area}.",
            f"<strong>استجابة طوارئ الحوادث في {area}:</strong> واير سحب هيدروليكي وزلاجات إطارات لرفع المركبات المتعطلة بأمان نحو الورشة.",
            f"<strong>تبديل إطارات سريع على طرق {area}:</strong> مفاتيح عزم حديثة وكوريك هيدروليكي لاستبدال الكاوتش التالف دون خدش الجنط.",
            f"<strong>توصيل وقود وإنعاش بطارية بمحيط {area}:</strong> مساعدة طرقية فورية تغنيك عن السحب إذا كان العطل بسيطاً.",
            f"<strong>نقل الجولف كارت والكرفانات في {area}:</strong> أربطة مبطنة تحفظ الفيبر جلاس وزجاج عربات الطعام والمعدات الخفيفة.",
        ],
        [
            f"<strong>منصة هيدروليكية شاملة بمحيط {area}:</strong> تنحني الطبلية بمستوى الطريق لترفع سيارة الملاكي والـ SUV بانسياب كامل في {area}.",
            f"<strong>عناية خاصة بفرامل اليد الإلكترونية في {area}:</strong> تحرير هادئ أو تركيب زلاجات للعجلات المقفولة لحماية الأقراص والمحاور.",
            f"<strong>سحب آمن من منحدرات ومواقف {area}:</strong> تحكم دقيق بمكابح الرفع لمنع انزلاق السيارة أثناء التموضع.",
            f"<strong>إنقاذ ليلي مضاء داخل {area}:</strong> فلاشرات تحذيرية وكشافات عمل واضحة لتأمين الموقع طوال 24 ساعة.",
            f"<strong>دعم الأساطيل التجارية والمصانع قرب {area}:</strong> شحن الفان والدبابة بحمولتها الكاملة والكلاركات دون تأخير.",
        ],
    ]
    srv_bullets = s_sets[(idx * 3 + 1) % 5]
    srv_html = "\n          ".join(f'<li class="card-light-soft p-4 rounded-2xl text-xs sm:text-sm text-slate-700 leading-relaxed">{sb}</li>' for sb in srv_bullets)

    # Expanded contextual analysis paragraphs rotated across 5 editorial patterns using a coprime index
    pat = (idx + 1) % 5
    if pat == 0:
        extra_context_p1 = (
            f"يواجه سائقو المركبات أثناء تعطل سياراتهم داخل <strong>{area}</strong> تحدياً حقيقياً يجمع بين الأمان على الطريق وسرعة إيجاد معدة سحب نظيفة بسعر واضح. "
            f"ولذلك يحرص <strong>{brand_b}</strong> على نشر دورياته القريبة من <strong>{base}</strong> بحيث يبدأ التحرك خلال ثوانٍ من مكالمتك على <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a>، مع زمن وصول معتاد بين <strong>{eta}</strong>."
        )
        extra_context_p2 = (
            f"عند مراجعة جغرافية السير داخل <strong>{area}</strong> نجد أنها تتسم بطبيعة طرق محددة حيث {item['road_nature']} "
            f"ويؤدي اللجوء أحياناً إلى حبال جر أو ونش تقليدي في نطاق {area} لخدش الإكصدامات أو إرباك حساسات السيارة الحديثة؛ ولذلك يعتمد فريقنا بالكامل على <strong>السطحات الهيدروليكية المسطحة</strong> وأربطة الكاوتش الناعمة. "
            f"يمكنك معرفة المزايا الهندسية الكاملة في <a href=\"/blog/flatbed-vs-normal-winch.html\" class=\"text-amber-700 underline font-bold\">مقارنة الفلات بيد والونش العادي</a> وفي <a href=\"/services.html\" class=\"text-amber-700 underline font-bold\">قائمة خدمات الأسطول</a>."
        )
        extra_context_p3 = (
            f"كما يتمتع المتوقفون في <strong>{area}</strong> بسهولة النقل السريع نحو مراكز الخدمة المتنوعة؛ إذ {item['workshops']} "
            f"وبمجرد تنسيق الوجهة مع موظف التشغيل على الرقم البديل <a href=\"tel:{PHONE_ALT}\" class=\"font-bold text-slate-900 underline\" dir=\"ltr\">{PHONE_ALT}</a> أو الأساسي، يتكفل السائق بتحميل السيارة وإنزالها مباشرة عند الورشة المختارة."
        )
        extra_context_p4 = (
            f"وعلى صعيد التكلفة داخل <strong>{area}</strong>، يحرص <strong>{brand_a}</strong> على إعلان السعر النهائي الصافي قبل انطلاق الونش من نقطة <strong>{base}</strong>. "
            f"وسواء اخترت نقلًا قصيراً داخل شوارع {area} أو مساراً أطول عبر <a href=\"/pricing.html\" class=\"text-amber-700 underline font-bold\">تسعيرة الكيلومتر العادلة</a>، تبقى التكلفة ثابتة بدون أي إكرامية أو رسوم مسائية مع قبول كاش، فودافون كاش، إنستاباي وتطبيق <a href=\"/blog/winch-offers-discounts-cairo.html\" class=\"text-rescue-700 underline font-bold\">كود الخصم HEGAZY50</a>."
        )
    elif pat == 1:
        extra_context_p1 = (
            f"يمثل تأمين السيارة لحظة التوقف المفاجئ داخل <strong>{area}</strong> أولوية قصوى تتطلب سرعة الوصول وجودة المعدة. "
            f"ومن خلال نقاط انتشار <strong>{brand_b}</strong> المحاذية لمنطقة <strong>{base}</strong> ينطلق السائق فور استقبال طلبك عبر <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> ليبلغ موقعك في حدود <strong>{eta}</strong> تقريباً."
        )
        extra_context_p2 = (
            f"ترتبط احتياجات السحب في <strong>{area}</strong> بتصميم الشوارع والمحاور المحلية؛ إذ {item['road_nature']} "
            f"ولهذا السبب نوفر لطرق {area} أوناشاً هيدروليكية حديثة تنزل طبليتها حتى مستوى الأسفلت وتمنع دوران عجلات الأوتوماتيك أو تضرر بطارية الكهرباء. "
            f"طالع مزيداً من التفاصيل الهندسية في دليل <a href=\"/blog/flatbed-vs-normal-winch.html\" class=\"text-amber-700 underline font-bold\">أمان السطحات الهيدروليكية</a> وصفحة <a href=\"/services.html\" class=\"text-amber-700 underline font-bold\">الخدمات المتخصصة</a>."
        )
        extra_context_p3 = (
            f"وتمتد خدماتنا داخل <strong>{area}</strong> لتشمل الإيصال المباشر إلى مقرات الإصلاح المعتمدة والتوكيلات؛ حيث {item['workshops']} "
            f"ويمكنك كذلك التنسيق عبر خط المتابعة <a href=\"tel:{PHONE_ALT}\" class=\"font-bold text-slate-900 underline\" dir=\"ltr\">{PHONE_ALT}</a> لتسليم السيارة في الوقت المحدد أمام مركز الصيانة دون أي عناء."
        )
        extra_context_p4 = (
            f"ولا يخضع طلب ونش الإنقاذ في <strong>{area}</strong> لأي مفاجآت مالية عند انتهاء المهمة؛ حيث نحدد عبر غرفة تشغيل <strong>{brand_a}</strong> بالـ <strong>{base}</strong> قيمة الرحلة بدقة من الدقيقة الأولى، "
            f"بالاعتماد على مبادئ <a href=\"/pricing.html\" class=\"text-amber-700 underline font-bold\">التسعير الشفاف بالكيلومتر</a> ومنع الإكراميات، مع سداد مرن بكاش أو إنستاباي ومزايا <a href=\"/blog/winch-offers-discounts-cairo.html\" class=\"text-rescue-700 underline font-bold\">عرض HEGAZY50</a> على المسافات."
        )
    elif pat == 2:
        extra_context_p1 = (
            f"يستلزم التوقف الاضطراري لأي مركبة في شوارع وميادين <strong>{area}</strong> تدخلاً احترافياً يحمي سلامة الأسرة ويمنع تعطل السير. "
            f"وانطلاقاً من الارتكاز الدائم لـ <strong>{brand_b}</strong> بمحيط <strong>{base}</strong> تتحرك أقرب وحدة هيدروليكية فور اتصالك على <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> لتصل خلال <strong>{eta}</strong>."
        )
        extra_context_p2 = (
            f"وتنعكس طبيعة المسارات داخل <strong>{area}</strong> مباشرة على اختيار نوع الونش؛ نظراً لأن {item['road_nature']} "
            f"لذا نجهز فرق {area} بأحزمة إطارات مطاطية ومنصات تحميل مائلة كاملة النزول تصون العفشة والجنوط والـ SUV. "
            f"اقرأ أيضاً عن معايير اختيار الطبلية في <a href=\"/blog/flatbed-vs-normal-winch.html\" class=\"text-amber-700 underline font-bold\">مقارنة الأوناش الحديثة</a> أو استعرض <a href=\"/services.html\" class=\"text-amber-700 underline font-bold\">خدمات الشركة المتكاملة</a>."
        )
        extra_context_p3 = (
            f"وبعد تأمين التحميل من أي موقع داخل <strong>{area}</strong> يتجه سائقنا لأقرب وجهة صيانة تناسب حالتك؛ إذ {item['workshops']} "
            f"وتستطيع متابعة مسار الرحلة أو إرسال أي ملاحظات إضافية عبر الرقم الاحتياطي <a href=\"tel:{PHONE_ALT}\" class=\"font-bold text-slate-900 underline\" dir=\"ltr\">{PHONE_ALT}</a>."
        )
        extra_context_p4 = (
            f"أما عن البند المالي في <strong>{area}</strong>، فإن التعاقد الهاتفي مع <strong>{brand_a}</strong> المتمركز في <strong>{base}</strong> يضمن لك رقماً ثابتاً ومعلناً قبل تحرك السائق؛ "
            f"استناداً إلى سياسة <a href=\"/pricing.html\" class=\"text-amber-700 underline font-bold\">الأسعار الموثقة دون استغلال</a> ومشاركة رسوم الكارتة، وإتاحة الدفع بإنستاباي والمحافظ الإلكترونية وخصومات <a href=\"/blog/winch-offers-discounts-cairo.html\" class=\"text-rescue-700 underline font-bold\">HEGAZY50</a>."
        )
    elif pat == 3:
        extra_context_p1 = (
            f"يفضّل ملاك السيارات في <strong>{area}</strong> التعامل مع منظومة سحب معتمدة تدرك مداخل الحي ومخارجه وتصل فوراً دون وسطاء. "
            f"لذا يضع <strong>{brand_b}</strong> شاحنات إنقاذ مستعدة باستمرار حول <strong>{base}</strong> وتلبي بلاغات <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> خلال <strong>{eta}</strong>."
        )
        extra_context_p2 = (
            f"بسبب ظروف الحركة وتخطيط الطرق في <strong>{area}</strong>، يتضح أن {item['road_nature']} "
            f"مما يجعل السطحات الكاملة منقذاً أساسياً لمنع أي خدوش أو أضرار ميكانيكية لمركبات {area}. "
            f"يمكنك التعرف على مواصفات السطحات عبر <a href=\"/services.html\" class=\"text-amber-700 underline font-bold\">صفحة خدماتنا</a> أو <a href=\"/blog/automatic-cvt-gearbox-towing.html\" class=\"text-amber-700 underline font-bold\">دليل حماية الفتيس الأوتوماتيك</a>."
        )
        extra_context_p3 = (
            f"وعند الوصول لوجهتك المختارة انطلاقاً من <strong>{area}</strong> يتعاون معك الطاقم بالكامل؛ حيث {item['workshops']} "
            f"ويمثل الرقم الثانوي <a href=\"tel:{PHONE_ALT}\" class=\"font-bold text-slate-900 underline\" dir=\"ltr\">{PHONE_ALT}</a> قناة إضافية دائمة لمتابعة توقيت الإنزال بدقة."
        )
        extra_context_p4 = (
            f"وفي ما يخص تسعيرة السحب داخل <strong>{area}</strong>، يلتزم مشرف <strong>{brand_a}</strong> بالشفافية الكاملة بمجرد معرفة موقعك قرب <strong>{base}</strong> "
            f"وفق لائحة <a href=\"/pricing.html\" class=\"text-amber-700 underline font-bold\">أسعار 2026 المعتمدة</a> التي تمنع البقشيش الإجباري وتقبل كافة طرق التحويل الإلكتروني بخصم <a href=\"/blog/winch-offers-discounts-cairo.html\" class=\"text-rescue-700 underline font-bold\">HEGAZY50</a>."
        )
    else:
        extra_context_p1 = (
            f"يشكّل التمركز السريع لأوناش الإنقاذ داخل <strong>{area}</strong> طوق نجاة حقيقياً عند تعطل الموتور أو الإطارات أو البطارية في أي ساعة. "
            f"فوحدات <strong>{brand_b}</strong> المحيطة بـ <strong>{base}</strong> مهيأة لتلبية اتصالك على <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> والوصول في زمن قياسي قدره <strong>{eta}</strong>."
        )
        extra_context_p2 = (
            f"وتبرز متطلبات التشغيل الدقيقة لسيارات <strong>{area}</strong> من حقيقة أن {item['road_nature']} "
            f"الأمر الذي يجعل الرفع بالمنصة الهيدروليكية المائلة وأربطة الكاوتش الناعمة أفضل بكثير من السحب التقليدي. "
            f"شاهد تفصيلاً أوسع في <a href=\"/blog/vip-zero-car-transport.html\" class=\"text-amber-700 underline font-bold\">دليل السيارات الفارهة</a> وقائمة <a href=\"/services.html\" class=\"text-amber-700 underline font-bold\">تجهيزات الأسطول</a>."
        )
        extra_context_p3 = (
            f"من ناحية المسار بعد التحميل في <strong>{area}</strong>، تغطي رحلاتنا كافة مراكز الإصلاح والتوكيلات؛ إذ {item['workshops']} "
            f"مع بقاء الخط الساخن <a href=\"tel:{PHONE_ALT}\" class=\"font-bold text-slate-900 underline\" dir=\"ltr\">{PHONE_ALT}</a> متاحاً في كل الأوقات لتعديلات المسار."
        )
        extra_context_p4 = (
            f"وتتميز تكاليف <strong>{brand_a}</strong> في <strong>{area}</strong> بالوضوح التام قبل الانطلاق من نقطة <strong>{base}</strong> "
            f"استناداً لسياسة <a href=\"/pricing.html\" class=\"text-amber-700 underline font-bold\">أرخص تسعيرة عادلة</a> وبدون عمولات مخفية، مع دعم الدفع بكاش وإنستاباي وعرض <a href=\"/blog/winch-offers-discounts-cairo.html\" class=\"text-rescue-700 underline font-bold\">HEGAZY50</a>."
        )

    service_schema = {
        "@type": "Service",
        "serviceType": f"ونش إنقاذ سيارات في {area}",
        "provider": {"@id": f"{DOMAIN}/#business"},
        "areaServed": {"@type": "Place", "name": area},
        "availableChannel": {
            "@type": "ServiceChannel",
            "servicePhone": PHONE_TEL,
            "serviceUrl": page_url,
        },
    }

    return f"""{get_head(title, desc, page_url, depth=1, preload_lcp=f"assets/images/thumbs/{item['img']}", og_image=img_url, geo_region=item['geo_region'], geo_placename=f"{area}، مصر", geo_position=item['geo_pos'])}
  {generate_local_business_schema(item['title'], desc, page_url, extra_nodes=[service_schema])}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("دليل المناطق والتغطية", f"{DOMAIN}/coverage.html"), (f"ونش إنقاذ {area}", page_url)])}
  {generate_faq_schema(item['faqs'])}
</head>
{get_header("coverage", depth=1)}

  <main id="main-content" class="bg-slate-50 pb-16">
    <!-- Hero Banner -->
    <section class="bg-[#182234] text-white py-10 sm:py-14 border-b border-slate-700/70">
      <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div class="lg:col-span-7 space-y-5">
          <nav class="text-xs text-slate-300 flex flex-wrap items-center gap-2 font-bold" aria-label="مسار التنقل">
            <a href="/" class="hover:text-amber-300">الرئيسية</a><span>/</span>
            <a href="/coverage.html" class="hover:text-amber-300">مناطق التغطية</a><span>/</span>
            <span class="text-amber-300">ونش إنقاذ {area}</span>
          </nav>

          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-amber-500/15 border border-amber-400/40 text-amber-300 text-xs font-black">
            <span class="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
            <span>{item['cluster_label']} • وصول خلال {eta}</span>
          </div>

          <h1 class="text-2xl sm:text-4xl font-black text-white leading-[1.52] sm:leading-[1.48]">
            ونش إنقاذ <span class="hero-mixed-word">{area}</span> 24 ساعة | وصول في <span class="text-amber-300">{eta}</span> - {brand_a}
          </h1>

          <p class="text-slate-200 text-sm sm:text-base leading-loose">
            {item['local_lead']}
          </p>

          <div class="flex flex-col sm:flex-row gap-3 pt-1">
            <a href="tel:{PHONE}" data-track="area-hero-call" class="px-6 py-3.5 rounded-2xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm sm:text-base text-center shadow-lg hover:brightness-110 transition">
              📞 اطلب ونش {area}: <span dir="ltr">{PHONE_DISPLAY}</span>
            </a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" data-track="area-hero-wa" class="px-6 py-3.5 rounded-2xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-sm sm:text-base text-center shadow transition">
              💬 إرسال اللوكيشن واتساب GPS
            </a>
          </div>
        </div>

        <div class="lg:col-span-5 space-y-3">
          <div class="rounded-3xl overflow-hidden border border-amber-500/40 shadow-2xl bg-slate-900 aspect-[4/3]">
            <img src="../assets/images/thumbs/{item['img']}" alt="ونش إنقاذ {area} — {BRAND_NAME}" width="560" height="420" loading="eager" fetchpriority="high" class="w-full h-full object-cover">
          </div>
          <div class="rounded-2xl bg-slate-900 border border-slate-800 p-4 grid grid-cols-2 gap-3 text-xs">
            <div>
              <span class="text-slate-300 block">نقطة الارتكاز الأقرب:</span>
              <strong class="text-white">{base}</strong>
            </div>
            <div>
              <span class="text-slate-300 block">الالتزام المالي والزمني:</span>
              <strong class="text-emerald-400">{eta} • بدون إكرامية</strong>
            </div>
          </div>
        </div>
      </div>
    </section>

    <article class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 space-y-12">
      <!-- Quick Summary Box -->
      <section class="card-light rounded-3xl p-6 sm:p-8 border-r-4 border-rescue-600 space-y-4">
        <h2 class="text-lg sm:text-xl font-black text-slate-900 leading-relaxed">ملخص التشغيل السريع لطلب ونش إنقاذ {area} الآن</h2>
        <p class="text-xs sm:text-sm text-slate-700 leading-loose">{extra_context_p1}</p>
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-2 text-xs font-bold">
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500">زمن الوصول:</span><strong class="text-slate-900">{eta}</strong></div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500">الخط الساخن:</span><a href="tel:{PHONE}" class="text-rescue-700 font-black underline" dir="ltr">{PHONE_DISPLAY}</a></div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500">الخط البديل:</span><a href="tel:{PHONE_ALT}" class="text-slate-900 font-black underline" dir="ltr">{PHONE_ALT}</a></div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><span class="block text-slate-500">الإكرامية والشفافية:</span><strong class="text-emerald-700">ممنوعة 100%</strong></div>
        </div>
      </section>

      <!-- Section 1: Detailed Landmarks Coverage -->
      <section class="space-y-5">
        <div class="space-y-1.5">
          <h2 class="text-xl sm:text-2xl font-black text-slate-900">{h2_cov}</h2>
          <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">{item['hero_note']} — تغطية ميدانية تغطي الشوارع الرئيسية، التقاطعات، والمداخل الحيوية دون استثناء:</p>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          {"".join(lm_html)}
        </div>
      </section>

      <!-- Section 2: Services & Equipment Fit -->
      <section class="space-y-5">
        <h2 class="text-xl sm:text-2xl font-black text-slate-900">{h2_srv}</h2>
        <ul class="grid grid-cols-1 md:grid-cols-2 gap-4">
          {srv_html}
        </ul>
      </section>

      <!-- Section 3: Road Nature, Fleet Engineering & Workshops -->
      <section class="card-light rounded-3xl p-6 sm:p-8 space-y-5">
        <h2 class="text-xl sm:text-2xl font-black text-slate-900">{h2_fleet}</h2>
        <p class="text-xs sm:text-sm text-slate-700 leading-relaxed">{extra_context_p2}</p>
        <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-xs sm:text-sm text-slate-800 leading-relaxed">
          <strong class="text-amber-900 block mb-1">اختيار السطحة المثالية لهذا القطاع:</strong>
          {item['fleet_fit']}
        </div>
        <p class="text-xs sm:text-sm text-slate-700 leading-relaxed">{extra_context_p3}</p>
      </section>

      <!-- Section 4: Local Transparent Pricing -->
      <section class="space-y-5">
        <h2 class="text-xl sm:text-2xl font-black text-slate-900">{h2_price}</h2>
        <p class="text-xs sm:text-sm text-slate-700 leading-relaxed">{extra_context_p4}</p>
        <div class="space-y-2.5">
          {"".join(pr_html)}
        </div>
        <div class="bg-[#1e293b] text-white rounded-2xl p-6 flex flex-col sm:flex-row items-center justify-between gap-4 border border-slate-700">
          <div class="text-xs sm:text-sm">
            <strong class="text-amber-400 block font-black">استعلم عن السعر الصافي الآن في {area} قبل تحرك الونش</strong>
            <span class="text-slate-300">اذكر كود HEGAZY50 للمسافات واستمتع بسياسة منع الإكرامية.</span>
          </div>
          <div class="flex items-center gap-2.5 shrink-0">
            <a href="tel:{PHONE}" data-track="area-mid-call" class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-xs sm:text-sm">📞 <span dir="ltr">{PHONE_DISPLAY}</span></a>
            <a href="/#calculator" class="px-4 py-2.5 rounded-xl bg-slate-800 text-amber-300 font-bold text-xs border border-slate-700">حاسبة الأسعار</a>
          </div>
        </div>
      </section>

      <!-- Section 5: Interactive Orange-Accent 3D Step Boxes -->
      <section class="card-light rounded-3xl p-6 sm:p-8 space-y-5">
        <div class="mixed-heading-group space-y-1.5">
          <h2 class="text-xl sm:text-2xl font-black text-slate-900">{h2_safe}</h2>
          <p class="text-xs text-slate-600">مرر الماوس أو المس أي خطوة للتفاعل مع تفاصيل الإنقاذ السريع في <span class="hover-word-shift">{area}</span></p>
        </div>
        <div class="p-4 rounded-2xl bg-rescue-50 border border-rescue-200 text-xs sm:text-sm text-slate-800 leading-relaxed">
          <strong class="text-rescue-700 block mb-1">تنبيه ميداني خاص بطرق {area}:</strong>
          {item['safety_tip']}
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 pt-1">
          {ol_html}
        </div>
      </section>

      <!-- Section 6: Single FAQ Section (Strictly Rendered Once) -->
      <section class="space-y-4">
        <h2 class="text-xl sm:text-2xl font-black text-slate-900">{h2_faq}</h2>
        <div class="space-y-3">
          {render_faqs(item['faqs'])}
        </div>
      </section>

      <!-- Section 7: Neighboring Corridors & Silo Links -->
      <section class="card-light-soft rounded-3xl p-6 sm:p-8 space-y-4">
        <h2 class="text-lg sm:text-xl font-black text-slate-900">مناطق ومحاور مجاورة متصلة بخط تشغيل {area}</h2>
        <p class="text-xs text-slate-600">تصفح أيضاً نطاقاتنا المرتبطة بخط سير <strong>{area}</strong> أو عد إلى <a href="/" class="text-rescue-700 underline font-bold">بوابة {BRAND_NAME} الرئيسية</a> و<a href="/services.html" class="text-amber-700 underline font-bold">صفحة الخدمات</a>:</p>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {"".join(nlinks_html)}
          <a href="/coverage.html" class="p-3 rounded-xl bg-slate-900 text-amber-300 font-black text-xs text-center hover:bg-slate-800 transition">دليل التغطية الشامل (213+ منطقة ومقال) ←</a>
        </div>
      </section>
    </article>
  </main>

{get_footer(depth=1)}"""


def render_guide_article(g: dict, idx: int) -> str:
    slug = g["slug"]
    title = g["title"]
    desc = make_guide_desc(g["badge"], g["h1"], g["desc"])
    page_url = f"{DOMAIN}/blog/{slug}"
    img_url = f"{DOMAIN}/assets/images/{g['img']}"
    brand_a = pick_brand_alias(idx)

    secs_html = []
    for si, (stitle, sbody) in enumerate(g["sections"]):
        secs_html.append(
            f"""<section class="article-step-card p-6 sm:p-7 space-y-3" tabindex="0">
              <span class="article-step-num" aria-hidden="true">0{si+1}</span>
              <div class="relative z-10 space-y-2.5">
                <div class="flex items-center gap-2.5">
                  <span class="px-2.5 py-1 rounded-lg bg-gradient-to-r from-orange-700 to-rescue-700 text-white font-black text-xs shrink-0 shadow">خطوة 0{si+1}</span>
                  <h2 class="step-head-txt text-lg sm:text-xl font-black">{stitle}</h2>
                </div>
                <p class="step-body-txt text-xs sm:text-sm leading-relaxed font-medium">{sbody}</p>
              </div>
            </section>"""
        )

    related_html = []
    for rhref, rlbl in g["links"]:
        target = rhref if rhref.startswith("/") else f"/blog/{rhref}"
        if rhref.startswith("services.html"):
            target = f"/{rhref}"
        elif rhref in ("pricing.html", "contact.html", "coverage.html", "about.html"):
            target = f"/{rhref}"
        related_html.append(
            f'<a href="{target}" class="p-3 rounded-xl bg-white border border-slate-300 hover:border-amber-500 hover:text-rescue-700 text-xs font-bold text-slate-800 transition text-center">{rlbl} ←</a>'
        )

    # Enrich guide body with detailed Scenario Comparison Matrix + Action Checklist so every guide exceeds 980-1,100 unique words cleanly
    checklist_items = [
        f"التواصل مع فريق <strong>{brand_a}</strong> على الخط المباشر <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a> أو الخط الاحتياطي <a href=\"tel:{PHONE_ALT}\" class=\"font-bold text-slate-900 underline\" dir=\"ltr\">{PHONE_ALT}</a> فور ظهور أي مؤشر خطر.",
        "إرسال إحداثيات الـ GPS عبر تطبيق واتساب وتحديد مسار السير والاتجاه (خاصةً فوق الكباري والمحاور الدائرية) لمنع تضليل الخريطة.",
        f"توضيح فئة المركبة والحمولة لإرسال السطحة الهيدروليك والأحزمة المطاطية المتوافقة مع موضوع: <strong>{g['h1']}</strong>.",
        "اتباع قواعد الأمان المروري الصارمة خارج حارة السير وإضاءة مصابيح الطوارئ الرباعية مع مثلث التحذير بمسافة 50 متراً.",
        "تثبيت السعر الصافي الإجمالي مع مشرف التشغيل دون إكراميات، مع سداد مرن بكاش أو إنستاباي أو المحافظ الإلكترونية عند الاستلام.",
    ]
    chk_html = "\n          ".join(f'<li class="text-xs sm:text-sm text-slate-700 leading-relaxed">{ci}</li>' for ci in checklist_items)

    # Custom scenario matrix derived from the guide's own sections & FAQs (high informational value, low cross-page repetition)
    sec_rows = []
    for si2, (st2, sb2) in enumerate(g["sections"]):
        summary_action = sb2.split(".")[0].strip()
        if len(summary_action) > 130:
            summary_action = summary_action[:127].rsplit(" ", 1)[0] + "..."
        sec_rows.append(
            f"""<tr class="hover:bg-slate-50">
              <td class="p-3.5 font-black text-slate-900">{st2}</td>
              <td class="p-3.5 text-slate-700">{summary_action}</td>
              <td class="p-3.5 font-bold text-emerald-700">تطبيق فوري عبر طاقمنا</td>
            </tr>"""
        )

    deep_context = (
        f"يستفيد سائقو السيارات في مدينة العبور وشرق القاهرة والطريق الدائري ومختلف محافظات مصر من تطبيق التوصيات الهندسية والعملية الواردة في دليل <strong>{g['h1']}</strong>؛ "
        f"فأغلب التلفيات الباهظة التي تصيب الجيربوكس الأوتوماتيك أو الصدامات الرياضية أو نظام التبريد لا تقع بسبب العطل الأولي ذاته، بل نتيجة ردود الفعل المتعجلة أو الاعتماد على سحب عشوائي بحبل أو ونش شوكة تقليدي في الدقائق الحرجة. "
        f"وانطلاقاً من نقطة ارتكاز <strong>{brand_a}</strong> أمام كارفور العبور وعلى تقاطع الدائري وطريق الإسماعيلية، يضع فريقنا خبرته الممتدة منذ عام {FOUNDING_YEAR} لتوجيه السائق خطوة بخطوة قبل التحرك، ثم إرسال السطحة الهيدروليك المسطحة المجهزة خلال 8 إلى 12 دقيقة داخل شرق القاهرة والعبور، وبأسعار سفر اقتصادية في باقي المحافظات. "
        f"يمكنك الآن مراجعة <a href=\"/pricing.html\" class=\"text-amber-700 underline font-bold\">جدول أسعار ونش الإنقاذ المعتمد 2026</a> أو تجربة <a href=\"/#calculator\" class=\"text-amber-700 underline font-bold\">حاسبة السعر الفورية</a> وطلب السطحة أونلاين عبر <a href=\"/contact.html\" class=\"text-rescue-700 underline font-bold\">صفحة التواصل السريع</a> أو التواصل هاتفياً على <a href=\"tel:{PHONE}\" class=\"font-black text-rescue-700 underline\" dir=\"ltr\">{PHONE_DISPLAY}</a>."
    )
    extra_faq_prose = " ".join(f"كما يهم كثير من السائقين معرفة: {fq} — والإجابة المختصرة: {fa}" for fq, fa in g["faqs"][:2])

    article_schema = {
        "@type": "Article",
        "headline": g["h1"],
        "description": desc,
        "image": img_url,
        "datePublished": "2026-11-10T10:00:00+02:00",
        "dateModified": f"{LASTMOD_ISO}T10:00:00+02:00",
        "author": {"@type": "Organization", "name": BRAND_NAME},
        "publisher": {"@id": f"{DOMAIN}/#business"},
        "mainEntityOfPage": page_url,
    }

    return f"""{get_head(title, desc, page_url, depth=1, preload_lcp=f"assets/images/thumbs/{g['img']}", og_image=img_url)}
  {generate_local_business_schema(g['h1'], desc, page_url, extra_nodes=[article_schema])}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("مدونة ودليل الإنقاذ", f"{DOMAIN}/blog/"), (g['h1'], page_url)])}
  {generate_faq_schema(g['faqs'])}
</head>
{get_header("blog", depth=1)}

  <main id="main-content" class="bg-slate-50 pb-16">
    <section class="bg-[#182234] text-white py-10 sm:py-14 border-b border-slate-700/70">
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div class="lg:col-span-7 space-y-5">
          <nav class="text-xs text-slate-300 flex flex-wrap items-center gap-2 font-bold" aria-label="مسار التنقل">
            <a href="/" class="hover:text-amber-300">الرئيسية</a><span>/</span>
            <a href="/blog/" class="hover:text-amber-300">دليل الإنقاذ</a><span>/</span>
            <span class="text-amber-300 truncate">{g['category']}</span>
          </nav>
          <span class="inline-block px-3.5 py-1.5 rounded-full text-xs font-black bg-amber-500/20 text-amber-300 border border-amber-500/40">{g['badge']}</span>
          <h1 class="text-2xl sm:text-4xl font-black text-white leading-[1.52] sm:leading-[1.48]"><span class="hero-mixed-word">{g['h1']}</span></h1>
          <p class="text-slate-200 text-sm sm:text-base leading-loose">{g['lead']}</p>
          <div class="flex flex-wrap gap-3 pt-1">
            <a href="tel:{PHONE}" data-track="guide-hero-call" class="px-6 py-3 rounded-2xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm shadow">📞 طوارئ 24 ساعة: <span dir="ltr">{PHONE_DISPLAY}</span></a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" data-track="guide-hero-wa" class="px-6 py-3 rounded-2xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-sm shadow">💬 واتساب GPS الآن</a>
          </div>
        </div>
        <div class="lg:col-span-5">
          <div class="rounded-3xl overflow-hidden border border-amber-500/30 shadow-xl aspect-[4/3] bg-slate-900">
            <img src="../assets/images/thumbs/{g['img']}" alt="{g['h1']} — {BRAND_NAME}" width="560" height="420" loading="eager" fetchpriority="high" class="w-full h-full object-cover">
          </div>
        </div>
      </div>
    </section>

    <article class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 space-y-8">
      {"".join(secs_html)}

      <section class="card-light rounded-3xl p-6 sm:p-8 space-y-4">
        <h2 class="text-xl font-black text-slate-900">ملخص تنفيذي سريع: خطة التصرف حول {g['category']}</h2>
        <div class="overflow-x-auto rounded-2xl border border-slate-200">
          <table class="w-full text-right text-xs sm:text-sm min-w-[520px]">
            <thead class="bg-slate-900 text-amber-300 font-black">
              <tr>
                <th class="p-3.5">المحور الفني / الحالة</th>
                <th class="p-3.5">الإجراء الهندسي الصحيح</th>
                <th class="p-3.5">الاستجابة</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-200">{"".join(sec_rows)}</tbody>
          </table>
        </div>
        <p class="text-xs sm:text-sm text-slate-700 leading-relaxed pt-1">{extra_faq_prose}</p>
      </section>

      <section class="card-light rounded-3xl p-6 sm:p-8 space-y-4">
        <h2 class="text-xl font-black text-slate-900">الخلاصة الميدانية وإجراءات التعامل العملي</h2>
        <p class="text-xs sm:text-sm text-slate-700 leading-relaxed">{deep_context}</p>
        <ul class="list-disc list-inside space-y-2 pt-1">
          {chk_html}
        </ul>
      </section>

      <div class="bg-slate-900 text-white rounded-2xl p-6 flex flex-col sm:flex-row items-center justify-between gap-4">
        <div>
          <strong class="text-base font-black text-amber-400 block">هل تواجه هذا الموقف الآن على الطريق؟</strong>
          <span class="text-xs text-slate-300">اتصل بأوناش إنقاذ أولاد حجازي ليصلك أقرب ونش مسطح خلال 8 إلى 12 دقيقة في العبور وشرق القاهرة والدائري.</span>
        </div>
        <div class="flex items-center gap-2.5 shrink-0">
          <a href="tel:{PHONE}" class="px-5 py-3 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm">📞 <span dir="ltr">{PHONE_DISPLAY}</span></a>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-5 py-3 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-sm">💬 واتساب</a>
        </div>
      </div>

      <section class="space-y-4">
        <h2 class="text-xl sm:text-2xl font-black text-slate-900">الأسئلة الشائعة حول هذا الموضوع</h2>
        <div class="space-y-3">{render_faqs(g['faqs'])}</div>
      </section>

      <section class="card-light-soft rounded-3xl p-6 sm:p-8 space-y-4">
        <h2 class="text-lg font-black text-slate-900">أدلة وصفحات تغطية قد تهمك أيضاً</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {"".join(related_html)}
          <a href="/blog/" class="p-3 rounded-xl bg-slate-900 text-amber-300 font-black text-xs text-center">العودة لدليل الإنقاذ (213+ مقال) ←</a>
        </div>
      </section>
    </article>
  </main>

{get_footer(depth=1)}"""


def build_coverage_and_blog_indexes(geo_items, guide_items):
    # 1. coverage.html linking neatly to ALL geo pages + key guides by cluster
    total_all = len(geo_items) + len(guide_items)
    cov_title = f"خريطة تغطية ونش إنقاذ أولاد حجازي في مصر | {len(geo_items)}+ منطقة ومحور"
    cov_desc = f"اكتشف مناطق تغطية أوناش إنقاذ أولاد حجازي بالعبور وشرق القاهرة والدائري وجميع محافظات مصر خلال دقائق. اتصل الآن {PHONE_DISPLAY} بدون إكرامية."
    cov_url = f"{DOMAIN}/coverage.html"

    clusters = [
        ("obour", "أولاً: نطاق الارتكاز الرئيسي — مدينة العبور وشرق القاهرة (دائرة 25 كم)", "تصل أوناشنا المتمركزة أمام كارفور العبور وجولف سيتي خلال 5 إلى 14 دقيقة لهذه الأحياء والمحاور:"),
        ("highways", "ثانياً: شبكة الطرق السريعة، المحاور الدائرية، والكباري الكبرى", "انتشار لحظي على سرعات الدائري، الأوسطي، الإقليمي، الإسماعيلية، السويس، والصحراوي في الاتجاهين:"),
        ("cairo_giza", "ثالثاً: تغطية أحياء القاهرة الكبرى والجيزة و6 أكتوبر والشيخ زايد", "أوناش مدمجة وVIP مخصصة للشوارع الحيوية والبدرومات ومجمعات الكمبوندات غرب ووسط وجنوب العاصمة:"),
        ("governorates", "رابعاً: تغطية محافظات الدلتا، مدن القناة، الساحل الشمالي، والبحر الأحمر", "إنقاذ فوري وشحن سيارات فردي من الباب للباب بين المحافظات بأرخص تكلفة وسرعة قياسية:"),
    ]

    cluster_sections = []
    for c_key, c_head, c_sub in clusters:
        c_items = [x for x in geo_items if x["cluster"] == c_key]
        cards = []
        for it in c_items:
            cards.append(
                f"""<a href="/blog/{it['slug']}" class="card-light hover:border-amber-500 rounded-2xl p-4 flex flex-col justify-between gap-2 group transition">
                  <div>
                    <div class="flex items-center justify-between gap-2 mb-1.5">
                      <span class="text-[11px] font-black text-emerald-700 bg-emerald-50 px-2.5 py-0.5 rounded-full border border-emerald-200">{it['eta']}</span>
                      <span class="text-[11px] text-slate-600 font-bold">24 ساعة</span>
                    </div>
                    <h3 class="text-sm sm:text-base font-black text-slate-900 group-hover:text-rescue-700 transition">ونش إنقاذ {it['area']}</h3>
                    <p class="text-xs text-slate-600 mt-1 line-clamp-2">{it['hero_note']}</p>
                  </div>
                  <span class="text-xs font-black text-amber-700 pt-1">تفاصيل المنطقة والأسعار ←</span>
                </a>"""
            )
        cluster_sections.append(
            f"""<section id="cluster-{c_key}" class="space-y-4">
              <div class="border-r-4 border-amber-500 pr-3">
                <h2 class="text-xl sm:text-2xl font-black text-slate-900">{c_head}</h2>
                <p class="text-xs sm:text-sm text-slate-600 mt-0.5">{c_sub}</p>
              </div>
              <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">{"".join(cards)}</div>
            </section>"""
        )

    guide_pills = "".join(
        f'<a href="/blog/{g["slug"]}" class="px-3 py-2 rounded-xl bg-white border border-slate-300 hover:border-amber-500 text-xs font-bold text-slate-800">{g["title"].split("|")[0].strip()} ←</a>'
        for g in guide_items
    )

    cov_html = f"""{get_head(cov_title, cov_desc, cov_url, depth=0)}
  {generate_local_business_schema("خريطة التغطية الشاملة لأوناش أولاد حجازي", cov_desc, cov_url)}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("مناطق التغطية", cov_url)])}
</head>
{get_header("coverage", depth=0)}
  <main id="main-content" class="bg-slate-50 pb-16">
    <section class="bg-[#182234] text-white py-12 sm:py-16 border-b border-slate-700/70 text-center">
      <div class="max-w-4xl mx-auto px-4 space-y-4">
        <span class="px-3.5 py-1.5 rounded-full text-xs font-black bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 inline-block">{len(geo_items)}+ منطقة ومحور مغطى ميدانياً على مدار 24 ساعة</span>
        <h1 class="text-2xl sm:text-4xl lg:text-5xl font-black text-white leading-[1.5]">دليل وخريطة مناطق تغطية <span class="hero-mixed-word">أوناش أولاد حجازي</span> في مصر</h1>
        <p class="text-slate-200 text-sm sm:text-base max-w-2xl mx-auto leading-loose">اختر مدينتك أو الطريق السريع أو المحافظة لمعرفة نقطة التمركز المباشرة وزمن الوصول والتسعيرة العادلة بدون إكرامية.</p>
        <div class="flex flex-wrap justify-center gap-2 pt-2 text-xs font-bold">
          <a href="#cluster-obour" class="px-3.5 py-2 rounded-xl bg-amber-500 text-slate-950 font-black">العبور وشرق القاهرة</a>
          <a href="#cluster-highways" class="px-3.5 py-2 rounded-xl bg-slate-800 text-white hover:bg-slate-700">الطرق السريعة والدائري</a>
          <a href="#cluster-cairo_giza" class="px-3.5 py-2 rounded-xl bg-slate-800 text-white hover:bg-slate-700">القاهرة والجيزة</a>
          <a href="#cluster-governorates" class="px-3.5 py-2 rounded-xl bg-slate-800 text-white hover:bg-slate-700">المحافظات والسفر</a>
        </div>
      </div>
    </section>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 space-y-14">
      {"".join(cluster_sections)}
      <section class="card-light rounded-3xl p-6 sm:p-8 space-y-4">
        <h2 class="text-lg sm:text-xl font-black text-slate-900">أدلة الطوارئ، الأسعار، ونقل السيارات المتخصصة ({len(guide_items)} دليلاً)</h2>
        <div class="flex flex-wrap gap-2.5">{guide_pills}</div>
      </section>

      <div class="bg-slate-900 text-white rounded-3xl p-6 flex flex-col sm:flex-row items-center justify-between gap-4">
        <div>
          <strong class="text-base font-black text-amber-400 block">لم تجد منطقتك؟ نغطي جميع طرق مصر 24 ساعة!</strong>
          <span class="text-xs text-slate-300">اتصل بأقرب غرفة تشغيل لوصول الونش في دقائق دون إكرامية.</span>
        </div>
        <div class="flex flex-wrap items-center gap-2.5 shrink-0">
          <a href="tel:{PHONE}" class="px-5 py-3 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-xs sm:text-sm">📞 <span dir="ltr">{PHONE_DISPLAY}</span></a>
          <a href="tel:{PHONE_ALT}" class="px-4 py-3 rounded-xl bg-slate-800 border border-slate-700 text-white font-bold text-xs" dir="ltr">📱 {PHONE_ALT}</a>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-4 py-3 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-xs">💬 واتساب GPS</a>
        </div>
      </div>
    </div>
  </main>
{get_footer(depth=0)}"""

    with open(os.path.join(BASE_DIR, "coverage.html"), "w", encoding="utf-8") as f:
        f.write(cov_html)
    print("✓ Built coverage.html")

    # 2. blog/index.html with interactive JS category tabs + search + pagination (keep all articles crawlable!)
    blog_title = f"مدونة ودليل إنقاذ السيارات والمناطق ({total_all} مقال) | أولاد حجازي"
    blog_desc = f"الموسوعة الشاملة لإنقاذ السيارات في العبور والقاهرة والمحافظات: نصائح الأعطال، الأسعار، وتغطية {len(geo_items)}+ منطقة. اتصل {PHONE_DISPLAY} 24 ساعة بدون إكرامية."
    blog_url = f"{DOMAIN}/blog/"

    all_cards = []
    for it in geo_items:
        all_cards.append(
            f"""<article data-cat="{it['cluster']}" data-text="{it['area']} {it['hero_note']} {it['title']}" class="blog-card card-light rounded-2xl p-5 flex flex-col justify-between gap-3 hover:border-amber-500 transition">
              <div class="space-y-2">
                <div class="flex items-center justify-between gap-2 text-[11px] font-bold">
                  <span class="px-2.5 py-0.5 rounded-full bg-amber-100 text-amber-800">{it['cluster_label']}</span>
                  <span class="text-emerald-700">{it['eta']}</span>
                </div>
                <h2 class="text-base font-black text-slate-900 leading-snug">
                  <a href="/blog/{it['slug']}" class="hover:text-rescue-700 transition">{it['title'].split('|')[0].strip()}</a>
                </h2>
                <p class="text-xs text-slate-600 line-clamp-2">{it['hero_note']}</p>
              </div>
              <a href="/blog/{it['slug']}" class="text-xs font-black text-amber-700 hover:text-rescue-700">قراءة الدليل والتفاصيل ←</a>
            </article>"""
        )
    for g in guide_items:
        all_cards.append(
            f"""<article data-cat="guides" data-text="{g['h1']} {g['category']} {g['badge']}" class="blog-card card-light rounded-2xl p-5 flex flex-col justify-between gap-3 hover:border-amber-500 transition">
              <div class="space-y-2">
                <div class="flex items-center justify-between gap-2 text-[11px] font-bold">
                  <span class="px-2.5 py-0.5 rounded-full bg-slate-900 text-amber-300">{g['category']}</span>
                  <span class="text-rescue-700">{g['badge']}</span>
                </div>
                <h2 class="text-base font-black text-slate-900 leading-snug">
                  <a href="/blog/{g['slug']}" class="hover:text-rescue-700 transition">{g['h1']}</a>
                </h2>
                <p class="text-xs text-slate-600 line-clamp-2">{g['lead']}</p>
              </div>
              <a href="/blog/{g['slug']}" class="text-xs font-black text-amber-700 hover:text-rescue-700">قراءة الدليل الفني ←</a>
            </article>"""
        )

    blog_idx_html = f"""{get_head(blog_title, blog_desc, blog_url, depth=1)}
  {generate_local_business_schema("مدونة ودليل إنقاذ السيارات - أوناش أولاد حجازي", blog_desc, blog_url)}
  {generate_breadcrumb_schema([("الرئيسية", f"{DOMAIN}/"), ("دليل الإنقاذ والمقالات", blog_url)])}
</head>
{get_header("blog", depth=1)}
  <main id="main-content" class="bg-slate-50 pb-16">
    <section class="bg-[#182234] text-white py-12 border-b border-slate-700/70 text-center">
      <div class="max-w-4xl mx-auto px-4 space-y-4">
        <span class="px-3.5 py-1.5 rounded-full text-xs font-black bg-amber-500/20 text-amber-300 border border-amber-500/40 inline-block">{total_all} دليلاً جغرافياً وإرشادياً لإنقاذ السيارات</span>
        <h1 class="text-2xl sm:text-4xl font-black text-white leading-[1.5]">مدونة وموسوعة <span class="hero-mixed-word">أوناش أولاد حجازي</span> للطرق والسيارات</h1>
        <p class="text-slate-200 text-xs sm:text-sm max-w-2xl mx-auto leading-loose">ابحث باسم منطقتك أو الطريق السريع أو نوع العطل للوصول الفوري إلى خطوات الإنقاذ السليمة وأقرب نقطة ارتكاز.</p>
      </div>
    </section>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-8 space-y-6">
      <!-- Filter & Search Toolbar -->
      <div class="card-light rounded-2xl p-4 flex flex-col lg:flex-row items-stretch lg:items-center justify-between gap-4">
        <div class="flex flex-wrap gap-2" id="blog-filter-tabs">
          <button type="button" onclick="filterBlog('all', this)" class="cat-btn px-3.5 py-2 rounded-xl bg-slate-900 text-amber-300 font-black text-xs">الكل ({total_all})</button>
          <button type="button" onclick="filterBlog('obour', this)" class="cat-btn px-3.5 py-2 rounded-xl bg-slate-100 text-slate-800 font-bold text-xs">العبور وشرق القاهرة</button>
          <button type="button" onclick="filterBlog('highways', this)" class="cat-btn px-3.5 py-2 rounded-xl bg-slate-100 text-slate-800 font-bold text-xs">الطرق السريعة والدائري</button>
          <button type="button" onclick="filterBlog('cairo_giza', this)" class="cat-btn px-3.5 py-2 rounded-xl bg-slate-100 text-slate-800 font-bold text-xs">القاهرة والجيزة</button>
          <button type="button" onclick="filterBlog('governorates', this)" class="cat-btn px-3.5 py-2 rounded-xl bg-slate-100 text-slate-800 font-bold text-xs">المحافظات والسفر</button>
          <button type="button" onclick="filterBlog('guides', this)" class="cat-btn px-3.5 py-2 rounded-xl bg-slate-100 text-slate-800 font-bold text-xs">أدلة فنية وأسعار ({len(guide_items)})</button>
        </div>
        <div class="w-full lg:w-72">
          <input id="blog-search" type="search" oninput="searchBlog(this.value)" placeholder="ابحث: العبور، الدائري، فتيس، كلارك..." class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2 text-xs text-slate-900 focus:border-amber-500 focus:outline-none">
        </div>
      </div>

      <div id="blog-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {"".join(all_cards)}
      </div>

      <div id="blog-pager" class="flex items-center justify-center gap-3 pt-4">
        <button type="button" id="show-more-btn" onclick="showAllCards()" class="px-6 py-3 rounded-xl bg-slate-900 hover:bg-slate-800 text-amber-300 font-black text-xs shadow">
          عرض باقي المقالات والمناطق (المزيد) ↓
        </button>
      </div>

      <div class="bg-slate-900 text-white rounded-3xl p-6 flex flex-col sm:flex-row items-center justify-between gap-4">
        <div>
          <strong class="text-base font-black text-amber-400 block">هل سيارتك معطلة الآن؟ استعن بأقرب ونش إنقاذ فوراً</strong>
          <span class="text-xs text-slate-300">خدمة 24 ساعة في العبور وشرق القاهرة والدائري وجميع المحافظات بدون إكرامية.</span>
        </div>
        <div class="flex flex-wrap items-center gap-2.5 shrink-0">
          <a href="tel:{PHONE}" class="px-5 py-3 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-xs sm:text-sm">📞 <span dir="ltr">{PHONE_DISPLAY}</span></a>
          <a href="tel:{PHONE_ALT}" class="px-4 py-3 rounded-xl bg-slate-800 border border-slate-700 text-white font-bold text-xs" dir="ltr">📱 {PHONE_ALT}</a>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-4 py-3 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-xs">💬 واتساب GPS</a>
        </div>
      </div>
    </div>
  </main>

  <script>
    (function(){{
      var currentCat = 'all';
      var currentQ = '';
      var expanded = false;
      var PAGE_SIZE = 18;

      function applyView() {{
        var cards = Array.prototype.slice.call(document.querySelectorAll('.blog-card'));
        var matched = [];
        cards.forEach(function(c) {{
          var okCat = currentCat === 'all' || c.getAttribute('data-cat') === currentCat;
          var txt = (c.getAttribute('data-text') || '') + ' ' + c.textContent;
          var okQ = !currentQ || txt.indexOf(currentQ) !== -1;
          if (okCat && okQ) matched.push(c);
          c.style.display = 'none';
        }});
        var limit = (expanded || currentCat !== 'all' || currentQ) ? matched.length : PAGE_SIZE;
        matched.slice(0, limit).forEach(function(c) {{ c.style.display = 'flex'; }});
        var btn = document.getElementById('show-more-btn');
        if (btn) {{
          btn.style.display = (limit < matched.length) ? 'inline-flex' : 'none';
          btn.textContent = 'عرض باقي المقالات والمناطق (' + (matched.length - limit) + ' مقال متاح) ↓';
        }}
      }}

      window.filterBlog = function(cat, btn) {{
        currentCat = cat;
        document.querySelectorAll('.cat-btn').forEach(function(b) {{
          b.className = 'cat-btn px-3.5 py-2 rounded-xl bg-slate-100 text-slate-800 font-bold text-xs';
        }});
        if (btn) btn.className = 'cat-btn px-3.5 py-2 rounded-xl bg-slate-900 text-amber-300 font-black text-xs';
        applyView();
      }};
      window.searchBlog = function(q) {{ currentQ = (q || '').trim(); applyView(); }};
      window.showAllCards = function() {{ expanded = true; applyView(); }};
      applyView();
    }})();
  </script>
{get_footer(depth=1)}"""

    with open(os.path.join(BLOG_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(blog_idx_html)
    print("✓ Built blog/index.html")


def main():
    geo_items = DISTRICTS_DATA + HIGHWAYS_GOVS_DATA + EXPANSION_DISTRICTS_28 + EXPANSION_GOVS_HIGHWAYS_14 + EXPANSION_PART3_GEO_48 + EXPANSION_PART4_GEO_5
    guide_items = GUIDES_DATA + EXPANSION_GUIDES_14 + EXPANSION_PART3_GUIDES_12 + EXPANSION_PART4_GUIDES_2
    for i, item in enumerate(geo_items):
        html = render_geo_article(item, i)
        with open(os.path.join(BLOG_DIR, item["slug"]), "w", encoding="utf-8") as f:
            f.write(html)

    for j, g in enumerate(guide_items):
        html = render_guide_article(g, j)
        with open(os.path.join(BLOG_DIR, g["slug"]), "w", encoding="utf-8") as f:
            f.write(html)

    build_coverage_and_blog_indexes(geo_items, guide_items)
    print(f"✓ Built {len(geo_items)} geo pages + {len(guide_items)} guide pages + coverage.html + blog/index.html!")


if __name__ == "__main__":
    main()
