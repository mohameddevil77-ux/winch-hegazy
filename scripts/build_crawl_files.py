import os
import re
import json
import glob
import sys
from xml.sax.saxutils import escape as xml_esc

sys.path.append(r"D:\winch-hegazy\scripts")
from build_winch_helpers import DOMAIN, BRAND_NAME, PHONE, PHONE_ALT, WHATSAPP_LINK, MAPS_URL, LASTMOD_ISO
from data_geo_obour_east import DISTRICTS_DATA
from data_geo_highways_govs import HIGHWAYS_GOVS_DATA
from data_guides import GUIDES_DATA
from data_expansion_part1 import EXPANSION_DISTRICTS_28
from data_expansion_part2 import EXPANSION_GOVS_HIGHWAYS_14, EXPANSION_GUIDES_14
from data_expansion_part3 import EXPANSION_PART3_GEO_48, EXPANSION_PART3_GUIDES_12
from data_expansion_part4 import EXPANSION_PART4_GEO_5, EXPANSION_PART4_GUIDES_2

BASE_DIR = r"D:\winch-hegazy"
INDEXNOW_KEY = "3f8a92b104dc4a8e99b2e7fa811c7694"


def main():
    geo_items = DISTRICTS_DATA + HIGHWAYS_GOVS_DATA + EXPANSION_DISTRICTS_28 + EXPANSION_GOVS_HIGHWAYS_14 + EXPANSION_PART3_GEO_48 + EXPANSION_PART4_GEO_5
    guide_items = GUIDES_DATA + EXPANSION_GUIDES_14 + EXPANSION_PART3_GUIDES_12 + EXPANSION_PART4_GUIDES_2
    all_urls = [
        (f"{DOMAIN}/", "daily", "1.0"),
        (f"{DOMAIN}/services.html", "weekly", "0.9"),
        (f"{DOMAIN}/coverage.html", "weekly", "0.9"),
        (f"{DOMAIN}/pricing.html", "weekly", "0.9"),
        (f"{DOMAIN}/contact.html", "monthly", "0.85"),
        (f"{DOMAIN}/about.html", "monthly", "0.8"),
        (f"{DOMAIN}/blog/", "daily", "0.9"),
        (f"{DOMAIN}/videos/lamborghini-night-rescue.html", "monthly", "0.8"),
        (f"{DOMAIN}/videos/caterpillar-loader-transport.html", "monthly", "0.8"),
        (f"{DOMAIN}/videos/commercial-truck-rescue.html", "monthly", "0.8"),
    ]
    for it in geo_items:
        prio = "0.85" if it["cluster"] in ("obour", "highways") else "0.8"
        all_urls.append((f"{DOMAIN}/blog/{it['slug']}", "weekly", prio))
    for g in guide_items:
        all_urls.append((f"{DOMAIN}/blog/{g['slug']}", "weekly", "0.8"))
    all_urls.extend([
        (f"{DOMAIN}/privacy-policy.html", "yearly", "0.3"),
        (f"{DOMAIN}/terms.html", "yearly", "0.3"),
    ])

    # 1. sitemap.xml
    xml_entries = "\n".join(
        f"""  <url>
    <loc>{u}</loc>
    <lastmod>{LASTMOD_ISO}</lastmod>
    <changefreq>{cf}</changefreq>
    <priority>{pr}</priority>
  </url>"""
        for u, cf, pr in all_urls
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{xml_entries}
</urlset>
"""
    with open(os.path.join(BASE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)

    # 2. robots.txt
    robots = f"""User-agent: *
Allow: /

# Dedicated AI Crawlers for GEO / AEO
User-agent: GPTBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: Meta-ExternalAgent
Allow: /

User-agent: Amazonbot
Allow: /

# LLM Context Files
# {DOMAIN}/llms.txt
# {DOMAIN}/llms-full.txt

Sitemap: {DOMAIN}/sitemap.xml
Sitemap: {DOMAIN}/video-sitemap.xml
"""
    with open(os.path.join(BASE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)

    # 2b. video-sitemap.xml (from VideoObject schemas inside /videos/*.html)
    def _iso_to_sec(iso_d: str) -> int:
        m = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", iso_d or "")
        if not m:
            return 30
        mins = int(m.group(1) or 0)
        secs = int(m.group(2) or 0)
        return mins * 60 + secs

    vid_entries = []
    for fp in sorted(glob.glob(os.path.join(BASE_DIR, "videos", "*.html"))):
        txt = open(fp, encoding="utf-8").read()
        for blk in re.findall(r"<script[^>]+ld\+json[^>]*>(.*?)</script>", txt, flags=re.S):
            try:
                data = json.loads(blk)
            except Exception:
                continue
            nodes = data.get("@graph", []) if isinstance(data, dict) and "@graph" in data else [data]
            for node in nodes:
                if isinstance(node, dict) and node.get("@type") == "VideoObject":
                    loc = node.get("embedUrl") or f"{DOMAIN}/videos/{os.path.basename(fp)}"
                    thumb = node.get("thumbnailUrl")
                    if isinstance(thumb, list):
                        thumb = thumb[0]
                    content = node.get("contentUrl", "")
                    title = (node.get("name") or "")[:100]
                    desc = (node.get("description") or "")[:2000]
                    dur = _iso_to_sec(node.get("duration", "PT30S"))
                    pub = node.get("uploadDate", f"{LASTMOD_ISO}T12:00:00+02:00")
                    vid_entries.append(
                        f"""  <url>
    <loc>{xml_esc(loc)}</loc>
    <video:video>
      <video:thumbnail_loc>{xml_esc(thumb)}</video:thumbnail_loc>
      <video:title>{xml_esc(title)}</video:title>
      <video:description>{xml_esc(desc)}</video:description>
      <video:content_loc>{xml_esc(content)}</video:content_loc>
      <video:duration>{dur}</video:duration>
      <video:publication_date>{xml_esc(pub)}</video:publication_date>
    </video:video>
  </url>"""
                    )

    vid_sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'
        + "\n".join(vid_entries)
        + "\n</urlset>\n"
    )
    with open(os.path.join(BASE_DIR, "video-sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(vid_sitemap)

    # 3. llms.txt & llms-full.txt
    geo_lines = "\n".join(
        f"- [ونش إنقاذ {x['area']}]({DOMAIN}/blog/{x['slug']}): وصول {x['eta']} — {x['hero_note']}."
        for x in geo_items
    )
    guide_lines = "\n".join(
        f"- [{g['title'].split('|')[0].strip()}]({DOMAIN}/blog/{g['slug']}): {g['h1']}."
        for g in guide_items
    )
    llms_txt = f"""# {BRAND_NAME} (Awlad Hegazy Car Towing Egypt)
> أسطول الإنقاذ الهيدروليكي السريع المتمركز أمام كارفور العبور وجولف سيتي عند تقاطع الدائري وطريق الإسماعيلية لخدمة مدينة العبور وشرق القاهرة خلال 8-12 دقيقة، وكافة أنحاء جمهورية مصر العربية 24 ساعة بأوناش مسطحة كاملة النزول وأسعار عادلة تبدأ من 750 ج.م بدون أي إكرامية.

## الكيان وبيانات الاتصال الرسمية (Verified Entity & NAP)
- **الاسم التجاري:** {BRAND_NAME}
- **الخط الساخن الرئيسي (24 ساعة):** {PHONE} (+20{PHONE[1:]})
- **خط الطوارئ الاحتياطي:** {PHONE_ALT} (+20{PHONE_ALT[1:]})
- **رابط واتساب لإرسال اللوكيشن GPS:** {WHATSAPP_LINK}
- **موقع الارتكاز على خرائط Google:** {MAPS_URL}
- **العنوان الدقيق:** ميدان كارفور العبور - جولف سيتي مول، تقاطع الطريق الدائري ومحور الإسماعيلية الصحراوي، العبور، مصر.
- **نطاق التركيز الأول (25 كم):** مدينة العبور، المنطقة الصناعية بالعبور، الشروق، بدر، مدينتي، الرحاب، السلام، الحرفيين، التجمع، مدينة نصر، ومصر الجديدة.

## الصفحات الأساسية ({len(all_urls)} صفحة إجمالاً)
- [الرئيسية وحاسبة التكلفة]({DOMAIN}/)
- [خدمات الأوناش والمعدات (11 خدمة)]({DOMAIN}/services.html)
- [خريطة ومناطق التغطية الشاملة]({DOMAIN}/coverage.html)
- [جدول أسعار ونش الإنقاذ 2026]({DOMAIN}/pricing.html)
- [عن شركة أولاد حجازي ومواصفات الأسطول]({DOMAIN}/about.html)
- [اتصل بنا وطلب ونش أونلاين]({DOMAIN}/contact.html)
- [مدونة ودليل الإنقاذ الكامل]({DOMAIN}/blog/)
- [سياسة الخصوصية]({DOMAIN}/privacy-policy.html) | [الشروط والأحكام]({DOMAIN}/terms.html)

## توثيق بالفيديو
- [فيديو سحب سيارة سوبر كار لامبورجيني ليلاً]({DOMAIN}/videos/lamborghini-night-rescue.html)
- [فيديو نقل لودر كاتربيلر CAT 930]({DOMAIN}/videos/caterpillar-loader-transport.html)
- [فيديو إنقاذ سيارة نقل تجاري بحمولتها ليلاً]({DOMAIN}/videos/commercial-truck-rescue.html)

## التغطية الجغرافية للمدن والطرق السريعة والمحافظات ({len(geo_items)} صفحة)
{geo_lines}

## أدلة الأعطال والأسعار ونقل السيارات المتخصصة ({len(guide_items)} دليلاً)
{guide_lines}
"""
    with open(os.path.join(BASE_DIR, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms_txt)
    with open(os.path.join(BASE_DIR, "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write(llms_txt + "\n\n## ملخص سياسة التشغيل والأمان\nتعتمد جميع وحدات أولاد حجازي على السطحات الهيدروليكية المسطحة والأحزمة المطاطية لمنع أي تلف بالفتيس الأوتوماتيك أو السيارات الكهربائية أو الإكصدامات الرياضية، مع إلزامية إعلان السعر قبل التحرك ومنع الإكراميات.\n")

    # 4. seo/indexnow_payload.json
    seo_dir = os.path.join(BASE_DIR, "seo")
    os.makedirs(seo_dir, exist_ok=True)
    payload = {
        "host": "winchawladhegazy.com",
        "key": INDEXNOW_KEY,
        "keyLocation": f"{DOMAIN}/{INDEXNOW_KEY}.txt",
        "urlList": [u for u, _, _ in all_urls],
    }
    with open(os.path.join(seo_dir, "indexnow_payload.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(f"✓ Built sitemap.xml ({len(all_urls)} URLs), robots.txt, llms.txt, llms-full.txt, indexnow_payload.json")


if __name__ == "__main__":
    main()
