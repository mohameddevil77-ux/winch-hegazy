import json
from typing import List, Dict, Optional

DOMAIN = "https://winchawladhegazy.com"
BRAND_NAME = "أوناش إنقاذ أولاد حجازي"
PHONE = "01032194206"
PHONE_DISPLAY = "01032194206"
PHONE_TEL = "+201032194206"
PHONE_ALT = "01283038303"
PHONE_ALT_TEL = "+201283038303"
WHATSAPP_MSG = (
    "%D8%B7%D9%88%D8%A7%D8%B1%D8%A6!%20%D8%A3%D8%AD%D8%AA%D8%A7%D8%AC%20"
    "%D9%88%D9%86%D8%B4%20%D8%A5%D9%86%D9%82%D8%A7%D8%B0%20%D8%B3%D9%8A%D8%A7%D8%B1%D8%A7%D8%AA%20"
    "%D9%81%D9%88%D8%B1%D8%A7%D9%8B%D8%8C%20%D9%85%D9%88%D9%82%D8%B9%D9%8A%20%D8%A7%D9%84%D8%AD%D8%A7%D9%84%D9%8A:%20"
)
WHATSAPP_LINK = f"https://wa.me/201032194206?text={WHATSAPP_MSG}"
MAPS_URL = "https://maps.app.goo.gl/4JvQjcJFPNFqesXS7?g_st=awb"
MAPS_EMBED_URL = "https://maps.google.com/maps?q=30.1741147,31.4761952&hl=ar&z=16&output=embed"
GEO_LAT = 30.1741147
GEO_LNG = 31.4761952
FOUNDING_YEAR = "2012"
ETA_RANGE = "8 - 12 دقيقة"
DEFAULT_OG_IMAGE = f"{DOMAIN}/assets/images/og_banner.webp"
LASTMOD_ISO = "2026-12-23"


def rel_prefix(depth: int = 0) -> str:
    return "" if depth == 0 else "../" * depth


def esc_attr(val: str) -> str:
    return (
        val.replace("&", "&amp;")
        .replace('"', "&quot;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def get_head(
    title: str,
    description: str,
    canonical_url: str,
    depth: int = 0,
    preload_lcp: Optional[str] = None,
    preload_lcp_mobile: Optional[str] = None,
    og_image: Optional[str] = None,
    geo_region: str = "EG-KB",
    geo_placename: str = "مدينة العبور، شرق القاهرة، مصر",
    geo_position: str = "30.1741147;31.4761952",
) -> str:
    rp = rel_prefix(depth)
    img_abs = og_image if og_image and og_image.startswith("http") else DEFAULT_OG_IMAGE
    if preload_lcp and preload_lcp_mobile:
        lcp_tag = (
            f'<link rel="preload" as="image" href="{rp}{preload_lcp_mobile}" media="(max-width: 767px)" fetchpriority="high">\n'
            f'  <link rel="preload" as="image" href="{rp}{preload_lcp}" media="(min-width: 768px)" fetchpriority="high">\n'
        )
    elif preload_lcp:
        lcp_tag = f'<link rel="preload" as="image" href="{rp}{preload_lcp}" fetchpriority="high">\n'
    else:
        lcp_tag = ""
    icbm = geo_position.replace(";", ", ")
    t_safe = esc_attr(title)
    d_safe = esc_attr(description)
    geo_safe = esc_attr(geo_placename)

    return f"""<!DOCTYPE html>
<html lang="ar-EG" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{t_safe}</title>
  <meta name="description" content="{d_safe}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <link rel="canonical" href="{canonical_url}">
  <link rel="alternate" hreflang="ar-EG" href="{canonical_url}">
  <link rel="alternate" hreflang="x-default" href="{canonical_url}">

  <!-- Hyper-Local Geo Meta Tags -->
  <meta name="geo.region" content="{geo_region}">
  <meta name="geo.placename" content="{geo_safe}">
  <meta name="geo.position" content="{geo_position}">
  <meta name="ICBM" content="{icbm}">

  <!-- Open Graph & Social Meta -->
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{BRAND_NAME}">
  <meta property="og:locale" content="ar_EG">
  <meta property="og:title" content="{t_safe}">
  <meta property="og:description" content="{d_safe}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:image" content="{img_abs}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t_safe}">
  <meta name="twitter:description" content="{d_safe}">
  <meta name="twitter:image" content="{img_abs}">

  <!-- Icons & Theme -->
  <link rel="icon" type="image/webp" href="{rp}assets/images/favicon.webp">
  <link rel="apple-touch-icon" href="{rp}assets/images/logo_sm.png">
  <meta name="theme-color" content="#182234">

  <!-- Preload Self-Hosted Cairo Variable WOFF2 + Inline Fonts & CSS -->
  <link rel="preload" as="font" type="font/woff2" href="{rp}assets/fonts/cairo-arabic.woff2" crossorigin>
  <link rel="preload" as="font" type="font/woff2" href="{rp}assets/fonts/cairo-latin.woff2" crossorigin>
  {lcp_tag}<style>@font-face{{font-family:'Cairo';font-style:normal;font-weight:400 900;font-display:optional;src:url({rp}assets/fonts/cairo-arabic.woff2) format('woff2');unicode-range:U+0600-06FF,U+0750-077F,U+0870-0891,U+0897-08E1,U+08E3-08FF,U+200C-200E,U+2010-2011,U+204F,U+2E41,U+FB50-FDFF,U+FE70-FE74,U+FE76-FEFC,U+102E0-102FB,U+10E60-10E7E,U+10EC2-10EC7,U+10EC9-10EEE,U+10EF0-10EFF,U+1EE00-1EE03,U+1EE05-1EE1F,U+1EE21-1EE22,U+1EE24,U+1EE27,U+1EE29-1EE32,U+1EE34-1EE37,U+1EE39,U+1EE3B,U+1EE42,U+1EE47,U+1EE49,U+1EE4B,U+1EE4D-1EE4F,U+1EE51-1EE52,U+1EE54,U+1EE57,U+1EE59,U+1EE5B,U+1EE5D,U+1EE5F,U+1EE61-1EE62,U+1EE64,U+1EE67-1EE6A,U+1EE6C-1EE72,U+1EE74-1EE77,U+1EE79-1EE7C,U+1EE7E,U+1EE80-1EE89,U+1EE8B-1EE9B,U+1EEA1-1EEA3,U+1EEA5-1EEA9,U+1EEAB-1EEBB,U+1EEF0-1EEF1}}@font-face{{font-family:'Cairo';font-style:normal;font-weight:400 900;font-display:optional;src:url({rp}assets/fonts/cairo-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}}</style>
  <link rel="preload" as="style" href="{rp}assets/css/styles.min.css?v=20261224b">
  <link rel="stylesheet" href="{rp}assets/css/styles.min.css?v=20261224b">

  <!-- Interaction-Deferred Google Tag Manager (Preserves DataLayer from t=0) -->
  <script>
    window.dataLayer=window.dataLayer||[];
    (function(){{
      var loaded=false;
      function loadGTM(){{
        if(loaded)return;loaded=true;
        window.dataLayer.push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});
        var f=document.getElementsByTagName('script')[0],j=document.createElement('script');
        j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id=GTM-K723JPQV';
        f.parentNode.insertBefore(j,f);
      }}
      ['pointerdown','touchstart','keydown','scroll','mousemove'].forEach(function(ev){{
        window.addEventListener(ev,loadGTM,{{once:true,passive:true}});
      }});
      window.addEventListener('load',function(){{setTimeout(loadGTM,8000);}},{{once:true}});
    }})();
  </script>
</head>"""


def get_header(active_page: str = "home", depth: int = 0) -> str:
    rp = rel_prefix(depth)
    nav_items = [
        ("home", "/", "الرئيسية", "الرئيسية"),
        ("services", "/services.html", "خدماتنا", "خدماتنا"),
        ("coverage", "/coverage.html", "مناطق التغطية", "التغطية"),
        ("pricing", "/pricing.html", "حاسبة الأسعار", "الأسعار"),
        ("blog", "/blog/", "دليل الإنقاذ", "المقالات"),
        ("about", "/about.html", "عن الشركة", "عن الشركة"),
        ("contact", "/contact.html", "اتصل بنا", "اتصل بنا"),
    ]

    desktop_links = []
    drawer_links = []
    for key, href, d_label, m_label in nav_items:
        is_active = key == active_page
        d_cls = (
            "px-2.5 py-1.5 text-sm font-black text-amber-400 border-b-2 border-amber-400 whitespace-nowrap transition-colors"
            if is_active
            else "px-2.5 py-1.5 text-sm font-bold text-slate-300 hover:text-amber-300 whitespace-nowrap transition-colors"
        )
        dr_cls = (
            "flex items-center justify-between px-4 py-3 rounded-xl bg-gradient-to-l from-amber-500 to-orange-500 text-slate-950 font-black text-sm shadow transition"
            if is_active
            else "flex items-center justify-between px-4 py-3 rounded-xl bg-slate-900/90 border border-slate-800 text-slate-100 hover:border-amber-500/60 hover:text-amber-300 font-bold text-sm transition"
        )
        desktop_links.append(f'<a href="{href}" class="{d_cls}">{d_label}</a>')
        drawer_links.append(f'<a href="{href}" class="{dr_cls}"><span>{d_label}</span><span class="text-xs opacity-80">←</span></a>')

    return f"""<body class="bg-slate-50 text-slate-900 antialiased selection:bg-amber-400 selection:text-slate-950">
  <div id="scroll-progress" aria-hidden="true"></div>
  <!-- Google Tag Manager (noscript) -->
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-K723JPQV" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>

  <!-- Compact Emergency Announcement Bar -->
  <div class="bg-gradient-to-l from-rescue-700 via-amber-600 to-rescue-700 text-white text-[11px] sm:text-xs py-1.5 px-3 text-center font-bold flex flex-wrap items-center justify-center gap-x-3 gap-y-1">
    <span class="inline-flex items-center gap-1.5 min-w-0">
      <span class="radar-dot shrink-0"></span>
      <button type="button" data-copy="HEGAZY50" title="انقر لنسخ كود الخصم" class="px-2 py-0.5 rounded-full bg-white/15 hover:bg-white/25 text-white font-black cursor-pointer whitespace-nowrap transition">خصم 50% كود: HEGAZY50 📋</button>
      <span class="hidden sm:inline text-white/75">•</span>
      <span class="hidden sm:inline text-emerald-100">بدون إكرامية نهائياً</span>
    </span>
    <span class="text-white/50 hidden sm:inline">|</span>
    <a href="tel:{PHONE}" class="hover:text-amber-100 font-black shrink-0 whitespace-nowrap" dir="ltr">📞 {PHONE_DISPLAY}</a>
  </div>

  <!-- Sticky Steel-Slate Navigation with Mobile & Tablet Burger Menu -->
  <header class="sticky top-0 z-40 bg-[#182234] border-b border-slate-700/80 shadow-lg">
    <div class="max-w-7xl mx-auto px-3 sm:px-6 lg:px-8 h-14 md:h-16 flex items-center justify-between gap-2">
      <div class="flex items-center gap-2 sm:gap-2.5 min-w-0">
        <!-- Mobile Burger Menu Button -->
        <button type="button" id="mobile-menu-toggle" aria-label="فتح قائمة التنقل" aria-expanded="false" aria-controls="mobile-drawer" class="lg:hidden w-10 h-10 rounded-xl bg-slate-800/95 border border-amber-500/50 text-amber-400 hover:bg-amber-500 hover:text-slate-950 flex items-center justify-center transition shrink-0 shadow">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>

        <a href="/" class="flex items-center gap-2 group min-w-0">
          <img src="{rp}assets/images/logo_sm.webp" alt="شعار {BRAND_NAME}" width="44" height="44" class="w-9 h-9 md:w-11 md:h-11 rounded-full border-2 border-amber-400 shadow shrink-0 group-hover:scale-105 transition-transform">
          <div class="min-w-0">
            <div class="text-[13px] sm:text-lg md:text-xl font-black text-white leading-normal whitespace-nowrap">
              <span class="sm:hidden">ونش</span><span class="hidden sm:inline">أوناش إنقاذ</span> <span class="hero-mixed-word">أولاد حجازي</span>
            </div>
            <p class="hidden xl:block text-[11px] text-slate-300 font-semibold leading-normal whitespace-nowrap">العبور وشرق القاهرة والدائري • وصول {ETA_RANGE}</p>
          </div>
        </a>
      </div>

      <nav class="hidden lg:flex items-center gap-1" aria-label="التنقل الرئيسي">
        {"".join(desktop_links)}
      </nav>

      <div class="flex items-center gap-2 shrink-0">
        <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="hidden sm:inline-flex items-center gap-1.5 bg-emerald-700 hover:bg-emerald-800 text-white px-3 py-2 rounded-xl font-bold text-xs whitespace-nowrap shadow transition">
          <span>واتساب GPS</span>
        </a>
        <a href="tel:{PHONE}" data-track="header-call" class="btn-shimmer inline-flex items-center gap-1.5 bg-gradient-to-r from-rescue-600 to-amber-500 hover:brightness-110 text-white px-3 sm:px-4 py-1.5 sm:py-2 rounded-xl font-black text-xs sm:text-sm whitespace-nowrap shadow-md transition">
          <svg class="w-4 h-4 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"/></svg>
          <span dir="ltr">{PHONE_DISPLAY}</span>
        </a>
      </div>
    </div>
  </header>

  <!-- Mobile Slide-Out Navigation Drawer -->
  <div id="mobile-drawer-backdrop" class="fixed inset-0 bg-black/75 z-[60] opacity-0 pointer-events-none transition-opacity duration-300 lg:hidden" aria-hidden="true"></div>
  <aside id="mobile-drawer" role="dialog" aria-modal="true" aria-label="قائمة التنقل على الموبايل" class="fixed top-0 right-0 bottom-0 w-80 max-w-[85vw] bg-[#182234] border-l-2 border-amber-500/60 z-[70] translate-x-full transition-transform duration-300 ease-out flex flex-col justify-between overflow-y-auto p-5 pb-8 lg:hidden">
    <div class="space-y-5">
      <div class="flex items-center justify-between border-b border-slate-800 pb-4">
        <div class="flex items-center gap-2.5">
          <img src="{rp}assets/images/logo_sm.webp" alt="شعار {BRAND_NAME}" width="38" height="38" class="w-9 h-9 rounded-full border border-amber-400">
          <div>
            <strong class="text-sm font-black text-white block">أولاد حجازي للإنقاذ</strong>
            <span class="text-[11px] text-amber-400 font-bold">طوارئ 24 ساعة بالعبور ومصر</span>
          </div>
        </div>
        <button type="button" id="mobile-drawer-close" aria-label="إغلاق القائمة" class="w-9 h-9 rounded-xl bg-slate-800 text-slate-200 hover:bg-rescue-600 hover:text-white flex items-center justify-center font-black text-lg transition">✕</button>
      </div>

      <nav class="space-y-2" aria-label="روابط الموبايل السريعة">
        {"".join(drawer_links)}
      </nav>
    </div>

    <div class="pt-5 mt-5 border-t border-slate-800 space-y-2.5">
      <button type="button" data-copy="HEGAZY50" class="w-full py-2.5 px-3 rounded-xl bg-amber-500/15 border border-amber-500/40 text-amber-300 font-black text-xs text-center cursor-pointer">
        🎁 انقر لنسخ كود الخصم: HEGAZY50
      </button>
      <a href="tel:{PHONE}" data-track="drawer-call-1" class="btn-shimmer block w-full py-3 px-4 rounded-xl bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black text-sm text-center shadow-lg">
        📞 اتصال فوري: <span dir="ltr">{PHONE_DISPLAY}</span>
      </a>
      <a href="tel:{PHONE_ALT}" data-track="drawer-call-2" class="block w-full py-2.5 px-4 rounded-xl bg-slate-800 border border-slate-700 text-white font-bold text-xs text-center">
        📱 الخط البديل: <span dir="ltr">{PHONE_ALT}</span>
      </a>
      <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" data-track="drawer-wa" class="block w-full py-2.5 px-4 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-black text-xs text-center">
        💬 إرسال اللوكيشن GPS واتساب
      </a>
    </div>
  </aside>"""


def generate_local_business_schema(
    page_name: str,
    page_desc: str,
    page_url: str,
    extra_nodes: Optional[List[Dict]] = None,
) -> str:
    graph = [
        {
            "@type": "WebSite",
            "@id": f"{DOMAIN}/#website",
            "url": f"{DOMAIN}/",
            "name": BRAND_NAME,
            "alternateName": ["ونش إنقاذ أولاد حجازي", "ونش العبور أولاد حجازي"],
            "inLanguage": "ar-EG",
        },
        {
            "@type": ["AutoTowingService", "EmergencyService", "AutoRepair", "LocalBusiness"],
            "@id": f"{DOMAIN}/#business",
            "name": BRAND_NAME,
            "alternateName": "ونش إنقاذ سيارات أولاد حجازي - العبور وشرق القاهرة",
            "description": page_desc,
            "url": f"{DOMAIN}/",
            "telephone": PHONE_TEL,
            "priceRange": "750 - 3000 EGP",
            "currenciesAccepted": "EGP",
            "paymentAccepted": "Cash, Vodafone Cash, Orange Cash, InstaPay, Visa, Bank Transfer",
            "foundingDate": FOUNDING_YEAR,
            "image": f"{DOMAIN}/assets/images/hegazy_red_truck_branding.webp",
            "logo": f"{DOMAIN}/assets/images/logo.png",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "ميدان كارفور العبور - جولف سيتي مول، تقاطع الطريق الدائري وطريق مصر الإسماعيلية الصحراوي",
                "addressLocality": "مدينة العبور",
                "addressRegion": "القليوبية - شرق القاهرة",
                "postalCode": "11828",
                "addressCountry": "EG",
            },
            "geo": {
                "@type": "GeoCoordinates",
                "latitude": GEO_LAT,
                "longitude": GEO_LNG,
            },
            "hasMap": MAPS_URL,
            "areaServed": [
                {
                    "@type": "GeoCircle",
                    "geoMidpoint": {
                        "@type": "GeoCoordinates",
                        "latitude": GEO_LAT,
                        "longitude": GEO_LNG,
                    },
                    "geoRadius": "25000",
                },
                {"@type": "City", "name": "مدينة العبور"},
                {"@type": "City", "name": "القاهرة الجديدة والتجمع"},
                {"@type": "City", "name": "مدينة الشروق وبدر"},
                {"@type": "AdministrativeArea", "name": "الطريق الدائري ومحاور شرق القاهرة"},
                {"@type": "Country", "name": "جمهورية مصر العربية"},
            ],
            "openingHoursSpecification": [
                {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": [
                        "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"
                    ],
                    "opens": "00:00",
                    "closes": "23:59",
                }
            ],
            "contactPoint": [
                {
                    "@type": "ContactPoint",
                    "telephone": PHONE_TEL,
                    "contactType": "emergency",
                    "areaServed": "EG",
                    "availableLanguage": ["Arabic", "English"],
                },
                {
                    "@type": "ContactPoint",
                    "telephone": PHONE_ALT_TEL,
                    "contactType": "customer service",
                    "areaServed": "EG",
                    "availableLanguage": ["Arabic"],
                },
            ],
            "sameAs": [
                MAPS_URL,
                f"{DOMAIN}/videos/lamborghini-night-rescue.html",
                f"{DOMAIN}/videos/caterpillar-loader-transport.html",
            ],
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": "خدمات أوناش إنقاذ أولاد حجازي",
                "itemListElement": [
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "ونش إنقاذ سيارات ملاكي وسوبر كار مسطح هيدروليك"}},
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "إنقاذ سيارات الطرق السريعة والحوادث 24 ساعة"}},
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "سحب السيارات العالقة في الجراجات والبدرومات المنخفضة"}},
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "نقل اللوادر والمعدات الثقيلة والكرفانات والفود تراك"}},
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "تبديل الإطارات وشحن البطارية وإنقاذ نفاد الوقود"}},
                ],
            },
        },
        {
            "@type": "WebPage",
            "@id": f"{page_url}#webpage",
            "url": page_url,
            "name": page_name,
            "description": page_desc,
            "inLanguage": "ar-EG",
            "isPartOf": {"@id": f"{DOMAIN}/#website"},
            "about": {"@id": f"{DOMAIN}/#business"},
        },
    ]
    if extra_nodes:
        graph.extend(extra_nodes)
    payload = {"@context": "https://schema.org", "@graph": graph}
    return f'<script type="application/ld+json">\n{json.dumps(payload, ensure_ascii=False, indent=2)}\n</script>'


def generate_faq_schema(faq_list: List[tuple]) -> str:
    main_entity = [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        }
        for q, a in faq_list
    ]
    payload = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": main_entity,
    }
    return f'<script type="application/ld+json">\n{json.dumps(payload, ensure_ascii=False, indent=2)}\n</script>'


def generate_breadcrumb_schema(items: List[tuple]) -> str:
    payload = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx,
                "name": name,
                "item": url,
            }
            for idx, (name, url) in enumerate(items, start=1)
        ],
    }
    return f'<script type="application/ld+json">\n{json.dumps(payload, ensure_ascii=False, indent=2)}\n</script>'


def get_map_section() -> str:
    return f"""
  <!-- Verified GPS Base & Ring Road / Obour Hub Section -->
  <section class="py-16 bg-white border-t border-slate-200">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div class="lg:col-span-5 space-y-4">
          <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs font-black">
            <span class="w-2 h-2 rounded-full bg-emerald-500 animate-ping"></span>
            <span>نقطة الارتكاز الرئيسية الموثقة (Live GPS)</span>
          </div>
          <h2 class="text-2xl md:text-3xl font-black text-slate-900 leading-[1.48]">
            مقر ونقطة تمركز أوناش أولاد حجازي بالعبور والدائري
          </h2>
          <p class="text-slate-600 text-sm leading-loose">
            يتمركز أسطول <strong class="text-slate-900">أوناش إنقاذ أولاد حجازي</strong> عند تقاطع
            <strong>الطريق الدائري</strong> و<strong>طريق مصر الإسماعيلية الصحراوي</strong> أمام
            <strong>كارفور العبور وجولف سيتي مول</strong>، لتغطية دائرة قطرها 25 كم في شرق القاهرة خلال
            <strong class="text-rescue-700">{ETA_RANGE}</strong> فقط، مع وحدات إسناد مستمرة لكافة القاهرة والجيزة والمحافظات.
          </p>
          <div class="space-y-2.5 text-xs text-slate-700 pt-1">
            <div class="flex items-start gap-2.5 p-3 rounded-xl bg-slate-50 border border-slate-200">
              <span class="text-base text-amber-600">📍</span>
              <div>
                <strong class="text-slate-900 block mb-0.5">المقر ونقطة الانطلاق:</strong>
                كارفور العبور - جولف سيتي مول، تقاطع الدائري وطريق الإسماعيلية الصحراوي
              </div>
            </div>
            <div class="flex items-start gap-2.5 p-3 rounded-xl bg-slate-50 border border-slate-200">
              <span class="text-base text-emerald-600">⚡</span>
              <div>
                <strong class="text-slate-900 block mb-0.5">نطاق الوصول السريع ({ETA_RANGE}):</strong>
                العبور، الشروق، السلام، الحرفيين، مدينتي، النزهة، التجمع، مدينة نصر، ومصر الجديدة
              </div>
            </div>
          </div>
          <div class="flex flex-col sm:flex-row items-center gap-3 pt-2">
            <a href="{MAPS_URL}" target="_blank" rel="noopener noreferrer" class="w-full sm:w-auto px-5 py-3 bg-emerald-50 hover:bg-emerald-100 border border-emerald-300 text-emerald-800 font-extrabold rounded-xl transition flex items-center justify-center gap-2 text-sm">
              <span>فتح في خرائط Google</span>
            </a>
            <a href="tel:{PHONE}" data-track="map-call" class="w-full sm:w-auto px-5 py-3 bg-gradient-to-r from-rescue-600 to-amber-500 text-white font-black rounded-xl text-sm shadow-md hover:brightness-105 flex items-center justify-center gap-2">
              <span>اطلب ونش فوراً ({PHONE_DISPLAY})</span>
            </a>
          </div>
        </div>
        <div class="lg:col-span-7">
          <div class="relative rounded-3xl overflow-hidden border-2 border-slate-200 shadow-xl bg-slate-100 aspect-[16/10] sm:aspect-[16/9]">
            <iframe
              src="{MAPS_EMBED_URL}"
              width="100%"
              height="100%"
              style="border:0;"
              allowfullscreen=""
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade"
              title="موقع تمركز أوناش إنقاذ أولاد حجازي أمام كارفور العبور"
              class="w-full h-full">
            </iframe>
          </div>
        </div>
      </div>
    </div>
  </section>"""


def get_footer(depth: int = 0) -> str:
    rp = rel_prefix(depth)
    return f"""
  <!-- Authoritative Steel-Slate Footer -->
  <footer class="bg-[#182234] text-slate-200 border-t-4 border-amber-500 pt-14 pb-28 md:pb-16">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
      <!-- Brand NAP -->
      <div class="space-y-3">
        <div class="flex items-center gap-2.5">
          <img src="{rp}assets/images/logo_sm.webp" alt="شعار {BRAND_NAME}" width="44" height="44" class="w-11 h-11 rounded-full border border-amber-400">
          <span class="text-lg font-black text-white">أوناش إنقاذ <span class="text-amber-400">أولاد حجازي</span></span>
        </div>
        <p class="text-xs leading-relaxed text-slate-300">
          منظومة الإنقاذ السريع وسحب السيارات بأوناش هيدروليكية حديثة منذ {FOUNDING_YEAR}. ارتكازنا الرئيسي أمام كارفور العبور على تقاطع الدائري وطريق الإسماعيلية لخدمة شرق القاهرة وكافة محافظات مصر 24 ساعة بدون إكرامية.
        </p>
        <div class="text-xs text-slate-300">
          📍 كارفور العبور - جولف سيتي مول، تقاطع الدائري والإسماعيلية
        </div>
      </div>

      <!-- Core Pages -->
      <div>
        <h3 class="text-white font-black text-sm mb-3 border-r-4 border-amber-400 pr-2">صفحات الموقع الأساسية</h3>
        <ul class="space-y-1.5 text-xs">
          <li><a href="/" class="hover:text-amber-400 transition-colors">الرئيسية وحاسبة التكلفة</a></li>
          <li><a href="/services.html" class="hover:text-amber-400 transition-colors">خدمات الأوناش والمعدات</a></li>
          <li><a href="/coverage.html" class="hover:text-amber-400 transition-colors">دليل التغطية ومحافظات مصر</a></li>
          <li><a href="/pricing.html" class="hover:text-amber-400 transition-colors">جدول الأسعار وسياسة التسعير</a></li>
          <li><a href="/blog/" class="hover:text-amber-400 transition-colors">مدونة وإرشادات الإنقاذ</a></li>
          <li><a href="/about.html" class="hover:text-amber-400 transition-colors">عن شركة أولاد حجازي والأسطول</a></li>
          <li><a href="/contact.html" class="hover:text-amber-400 transition-colors">اتصل بنا وطلب ونش أونلاين</a></li>
          <li><a href="/privacy-policy.html" class="hover:text-amber-400 transition-colors">سياسة الخصوصية</a> | <a href="/terms.html" class="hover:text-amber-400 transition-colors">الشروط والأحكام</a></li>
        </ul>
      </div>

      <!-- Primary Regional Corridors -->
      <div>
        <h3 class="text-white font-black text-sm mb-3 border-r-4 border-rescue-500 pr-2">نطاقات التمركز الأولى</h3>
        <ul class="space-y-1.5 text-xs">
          <li><a href="/blog/winch-obour-city.html" class="hover:text-amber-400 transition-colors">ونش إنقاذ مدينة العبور (المقر)</a></li>
          <li><a href="/blog/winch-ismailia-desert-road.html" class="hover:text-amber-400 transition-colors">ونش طريق مصر الإسماعيلية الصحراوي</a></li>
          <li><a href="/blog/winch-daeri-cairo.html" class="hover:text-amber-400 transition-colors">ونش إنقاذ الطريق الدائري</a></li>
          <li><a href="/blog/winch-shorouk-badr.html" class="hover:text-amber-400 transition-colors">ونش إنقاذ الشروق وبدر والمستقبل</a></li>
          <li><a href="/blog/winch-rehab-madinaty.html" class="hover:text-amber-400 transition-colors">ونش إنقاذ الرحاب ومدينتي</a></li>
          <li><a href="/blog/winch-salam-herfeyein-nahda.html" class="hover:text-amber-400 transition-colors">ونش السلام والحرفيين والنهضة</a></li>
          <li><a href="/blog/winch-tagamoa-new-cairo.html" class="hover:text-amber-400 transition-colors">ونش إنقاذ التجمع والقاهرة الجديدة</a></li>
          <li><a href="/blog/winch-nasr-city.html" class="hover:text-amber-400 transition-colors">ونش إنقاذ مدينة نصر ومصر الجديدة</a></li>
        </ul>
      </div>

      <!-- 24/7 Hotlines -->
      <div>
        <h3 class="text-white font-black text-sm mb-3 border-r-4 border-emerald-400 pr-2">خطوط الطوارئ 24 ساعة</h3>
        <div class="space-y-2 text-xs">
          <a href="tel:{PHONE}" data-track="footer-call-1" class="block bg-slate-900 border border-amber-500/40 p-2.5 rounded-xl text-center font-black text-amber-300 text-sm hover:border-amber-400 transition" dir="ltr">
            📞 {PHONE_DISPLAY} (الخط الساخن 1)
          </a>
          <a href="tel:{PHONE_ALT}" data-track="footer-call-2" class="block bg-slate-900 border border-slate-700 p-2.5 rounded-xl text-center font-bold text-white text-sm hover:border-amber-400 transition" dir="ltr">
            📞 {PHONE_ALT} (خط الطوارئ 2)
          </a>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" data-track="footer-whatsapp" class="block bg-emerald-600/20 border border-emerald-500/40 p-2.5 rounded-xl text-center font-black text-emerald-300 hover:bg-emerald-600/30 transition">
            💬 إرسال موقعك GPS عبر واتساب
          </a>
        </div>
      </div>
    </div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mt-8 pt-5 border-t border-slate-800/80 flex flex-col sm:flex-row items-center justify-between gap-2 text-[11px] text-slate-300">
      <div>© 2026 أوناش إنقاذ أولاد حجازي — جميع الحقوق محفوظة.</div>
      <div>تغطية فورية من العبور إلى كافة أنحاء مصر خلال 24 ساعة.</div>
    </div>
  </footer>

  <!-- Unified Flush Mobile Bottom Emergency Dock (Zero Gap Peek) -->
  <div class="md:hidden fixed bottom-0 inset-x-0 z-50 bg-[#182234] border-t-2 border-amber-500/85 px-2.5 py-2 shadow-[0_-8px_24px_rgba(15,23,42,0.25)]">
    <div class="max-w-xl mx-auto grid grid-cols-3 gap-2 text-center">
      <a href="tel:{PHONE}" data-track="sticky-call-1" class="bg-gradient-to-r from-rescue-600 to-amber-500 text-white py-2.5 px-1.5 rounded-xl font-black text-[11px] whitespace-nowrap flex items-center justify-center gap-1 min-h-[44px] shadow">
        <span>📞</span><span>اتصال فوري</span>
      </a>
      <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" data-track="sticky-whatsapp" class="bg-emerald-700 hover:bg-emerald-800 text-white py-2.5 px-1.5 rounded-xl font-black text-[11px] whitespace-nowrap flex items-center justify-center gap-1 min-h-[44px] shadow">
        <span>💬</span><span>واتساب GPS</span>
      </a>
      <a href="tel:{PHONE_ALT}" data-track="sticky-call-2" class="bg-slate-800 border border-slate-600 text-slate-100 py-2.5 px-1.5 rounded-xl font-bold text-[11px] whitespace-nowrap flex items-center justify-center gap-1 min-h-[44px]">
        <span>📱</span><span dir="ltr">01283038303</span>
      </a>
    </div>
  </div>

  <!-- Desktop Sleek Combined Emergency Dock -->
  <div class="hidden md:inline-flex fixed bottom-5 left-5 z-40 items-center rounded-full bg-[#182234]/95 border border-amber-400/50 p-1 shadow-xl">
    <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" aria-label="واتساب GPS - إرسال موقعك" class="inline-flex items-center gap-1.5 bg-emerald-700 hover:bg-emerald-800 text-white px-3.5 py-2 rounded-full font-black text-xs transition">
      <span>💬</span>
      <span>واتساب GPS</span>
    </a>
    <a href="tel:{PHONE}" data-track="desktop-dock-call" aria-label="اتصال طوارئ مباشر {PHONE_DISPLAY}" class="inline-flex items-center gap-1.5 text-amber-300 hover:text-white px-3.5 py-2 rounded-full font-black text-xs transition" dir="ltr">
      <span>📞 {PHONE_DISPLAY}</span>
    </a>
  </div>

  <!-- Desktop Back-To-Top Button -->
  <button type="button" id="back-to-top" aria-label="العودة للأعلى" class="hidden md:flex fixed bottom-5 right-5 z-40 w-10 h-10 rounded-full bg-[#182234]/95 hover:bg-amber-500 hover:text-slate-950 text-amber-400 border border-amber-500/45 shadow-xl items-center justify-center font-black text-base opacity-0 pointer-events-none transition-all duration-300">
    ↑
  </button>

  <!-- Copy Notification Toast -->
  <div id="copy-toast" role="status" aria-live="polite" class="fixed bottom-20 md:bottom-16 left-1/2 -translate-x-1/2 z-50 px-4 py-2 rounded-full bg-slate-900 text-amber-300 border border-amber-400/50 text-xs font-black shadow-2xl opacity-0 pointer-events-none transition-all duration-300"></div>

  <!-- Interactive Effects, Copy Helper & Analytics DataLayer -->
  <script>
    (function(){{
      window.dataLayer = window.dataLayer || [];
      document.addEventListener('click', function(e){{
        var a = e.target.closest('a[href^="tel:"], a[href*="wa.me"]');
        if(a) {{
          window.dataLayer.push({{
            event: a.href.indexOf('tel:') === 0 ? 'phone_call_click' : 'whatsapp_click',
            cta_location: a.getAttribute('data-track') || 'inline',
            link_url: a.href
          }});
          return;
        }}
        var cBtn = e.target.closest('[data-copy]');
        if(cBtn) {{
          var val = cBtn.getAttribute('data-copy');
          if(navigator.clipboard && navigator.clipboard.writeText) {{
            navigator.clipboard.writeText(val).catch(function(){{}});
          }}
          var toast = document.getElementById('copy-toast');
          if(toast) {{
            toast.textContent = '✓ تم نسخ كود الخصم: ' + val;
            toast.style.opacity = '1';
            clearTimeout(window.__toastTimer);
            window.__toastTimer = setTimeout(function(){{ toast.style.opacity = '0'; }}, 2400);
          }}
        }}
      }});

      var drawer = document.getElementById('mobile-drawer');
      var drawerBtn = document.getElementById('mobile-menu-toggle');
      var drawerClose = document.getElementById('mobile-drawer-close');
      var drawerBack = document.getElementById('mobile-drawer-backdrop');
      function setDrawer(open) {{
        if (!drawer || !drawerBack) return;
        if (open) {{
          drawer.classList.remove('translate-x-full');
          drawerBack.classList.remove('opacity-0', 'pointer-events-none');
          if (drawerBtn) drawerBtn.setAttribute('aria-expanded', 'true');
          document.body.style.overflow = 'hidden';
        }} else {{
          drawer.classList.add('translate-x-full');
          drawerBack.classList.add('opacity-0', 'pointer-events-none');
          if (drawerBtn) drawerBtn.setAttribute('aria-expanded', 'false');
          document.body.style.overflow = '';
        }}
      }}
      if (drawerBtn) drawerBtn.addEventListener('click', function(){{ setDrawer(true); }});
      if (drawerClose) drawerClose.addEventListener('click', function(){{ setDrawer(false); }});
      if (drawerBack) drawerBack.addEventListener('click', function(){{ setDrawer(false); }});
      if (drawer) drawer.addEventListener('click', function(e){{ if (e.target.closest('a')) setDrawer(false); }});
      document.addEventListener('keydown', function(e){{ if (e.key === 'Escape') setDrawer(false); }});

      document.addEventListener('click', function(e){{
        var flip = e.target.closest('.flip-card');
        if (flip && !e.target.closest('a, button')) {{
          flip.classList.toggle('is-flipped');
        }}
        var stepBox = e.target.closest('.article-step-card');
        if (stepBox && !e.target.closest('a, button')) {{
          stepBox.classList.toggle('is-tilted');
        }}
      }});

      /* Mouse Drag-to-Scroll & Prev/Next Carousel Controls (No Native Scrollbar) */
      var slider = document.getElementById('areas-drag-carousel');
      if (slider) {{
        var isDown = false, startX = 0, scrollStart = 0, dragged = false;
        slider.addEventListener('mousedown', function(e) {{
          if (e.button !== 0) return;
          isDown = true;
          dragged = false;
          startX = e.pageX;
          scrollStart = slider.scrollLeft;
          slider.classList.add('is-dragging');
        }});
        window.addEventListener('mousemove', function(e) {{
          if (!isDown) return;
          var dx = e.pageX - startX;
          if (Math.abs(dx) > 6) dragged = true;
          if (dragged) slider.scrollLeft = scrollStart - dx * 1.15;
        }});
        window.addEventListener('mouseup', function() {{
          if (!isDown) return;
          isDown = false;
          slider.classList.remove('is-dragging');
        }});
        slider.addEventListener('click', function(e) {{
          if (dragged) {{ e.preventDefault(); dragged = false; }}
        }}, true);
        var prevBtn = document.getElementById('carousel-prev');
        var nextBtn = document.getElementById('carousel-next');
        if (prevBtn) prevBtn.addEventListener('click', function() {{ slider.scrollBy({{ left: -320, behavior: 'smooth' }}); }});
        if (nextBtn) nextBtn.addEventListener('click', function() {{ slider.scrollBy({{ left: 320, behavior: 'smooth' }}); }});
      }}

      var bar = document.getElementById('scroll-progress');
      var topBtn = document.getElementById('back-to-top');
      if(topBtn) {{
        topBtn.addEventListener('click', function(){{ window.scrollTo({{ top: 0, behavior: 'smooth' }}); }});
      }}
      window.addEventListener('scroll', function(){{
        var st = window.scrollY || document.documentElement.scrollTop || 0;
        var docH = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
        if(bar) bar.style.width = Math.min(100, Math.max(0, (st / docH) * 100)) + '%';
        if(topBtn) {{
          if(st > 450) {{
            topBtn.style.opacity = '1';
            topBtn.style.pointerEvents = 'auto';
          }} else {{
            topBtn.style.opacity = '0';
            topBtn.style.pointerEvents = 'none';
          }}
        }}
      }}, {{ passive: true }});

      if('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{
        var revealArmed = false;
        var armReveal = function(){{
          if(revealArmed) return; revealArmed = true;
          var targets = Array.prototype.slice.call(document.querySelectorAll('main > section:nth-of-type(n+3), main > article > section:nth-of-type(n+2)'));
          if(!targets.length) return;
          var vh = window.innerHeight * 0.96;
          var belowFold = [];
          for(var idx = 0; idx < targets.length; idx++) {{
            if(targets[idx].getBoundingClientRect().top >= vh) belowFold.push(targets[idx]);
          }}
          if(!belowFold.length) return;
          document.documentElement.classList.add('reveal-ready');
          var io = new IntersectionObserver(function(entries){{
            entries.forEach(function(en){{
              if(en.isIntersecting) {{
                en.target.classList.add('is-revealed');
                io.unobserve(en.target);
              }}
            }});
          }}, {{ threshold: 0.04, rootMargin: '0px 0px -16px 0px' }});
          for(var j = 0; j < belowFold.length; j++) {{
            belowFold[j].classList.add('reveal-item');
            io.observe(belowFold[j]);
          }}
        }};
        window.addEventListener('scroll', armReveal, {{ once: true, passive: true }});
      }}
    }})();
  </script>
</body>
</html>"""
