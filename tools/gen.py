#!/usr/bin/env python3
"""Generator for the Hassan Labib Digital Services staging site (EN primary + AR)."""
import os, html, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://hassan-labib.github.io/hl-digital-staging'

WA = 'https://wa.me/201222462332'
# Prefilled first message, in the language of the page. The site can prefill the
# visitor's opener; it cannot send a reply as the business (that lives in WhatsApp Business).
WA_TEXT = {
 'en': "Hi, I found your website and I would like a quote. What I need: ",
 'ar': "أهلاً، جيت من الموقع وعايز أعرف سعر. اللي محتاجه: ",
}
def wa(lang):
    return WA + '?text=' + urllib.parse.quote(WA_TEXT[lang])
FB = 'https://www.facebook.com/share/19rsyhPfBF/'
YT = 'https://www.youtube.com/@HekayatElFawakih'
YT_ASRAR = 'https://www.youtube.com/@AsrarBetHasal'
YT_DRL = 'https://www.youtube.com/@DailyRoutineLab'
LI = 'https://www.linkedin.com/company/hassan-labib-digital-services/'

NOINDEX = ('<meta name="robots" content="noindex,nofollow,noarchive,nosnippet">'
           '<meta name="googlebot" content="noindex,nofollow">'
           '<!-- STAGING COPY: not for search engines, not linked from the live site -->')

T = {
 'en': {
  'dir': 'ltr', 'lang': 'en', 'other': 'العربية',
  'brand': 'Hassan Labib', 'brand_sub': 'Digital Services',
  'nav': [('#services', 'Services'), ('work/index.html', 'Work'), ('about/index.html', 'About'), ('books/index.html', 'Books'), ('contact/index.html', 'Contact')],
  'cta': 'Get a free quote', 'wa': 'WhatsApp',
  'foot_tag': 'A digital studio in Cairo making video, content and websites for brands that want to be taken seriously.',
  'foot_services': 'Services', 'foot_company': 'Company', 'foot_elsewhere': 'Elsewhere',
  'foot_company_links': [('about/', 'About'), ('work/', 'All work'), ('#process', 'How we work'), ('#faq', 'FAQ'), ('quote/', 'Get a quote'), ('support/', 'Order tracking &amp; support'), ('contact/', 'Contact'), ('privacy/', 'Privacy'), ('terms/', 'Terms')],
  'foot_elsewhere_links': [(YT, 'YouTube — cartoon series'), (FB, 'Facebook'), (LI, 'LinkedIn'), ('demo/lili/', 'Demo builds')],
  'rights': 'All rights reserved.',
  'stage_note': 'Staging copy for review — not the live site.',
 },
 'ar': {
  'dir': 'rtl', 'lang': 'ar', 'other': 'English',
  'brand': 'حسن لبيب', 'brand_sub': 'خدمات رقمية',
  'nav': [('#services', 'الخدمات'), ('work/index.html', 'أعمالنا'), ('about/index.html', 'من نحن'), ('books/index.html', 'كتبنا'), ('contact/index.html', 'تواصل')],
  'cta': 'اطلب عرض سعر', 'wa': 'واتساب',
  'foot_tag': 'استوديو رقمي في القاهرة بيعمل فيديو ومحتوى ومواقع لعلامات عايزة تبان جدية.',
  'foot_services': 'الخدمات', 'foot_company': 'الشركة', 'foot_elsewhere': 'روابط',
  'foot_company_links': [('about/', 'من نحن'), ('work/', 'كل الأعمال'), ('#process', 'طريقة العمل'), ('#faq', 'أسئلة'), ('quote/', 'اطلب عرض سعر'), ('support/', 'متابعة الطلب والدعم'), ('contact/', 'تواصل'), ('privacy/', 'الخصوصية'), ('terms/', 'الشروط')],
  'foot_elsewhere_links': [(YT, 'يوتيوب — مسلسل الكرتون'), (FB, 'فيسبوك'), (LI, 'لينكدإن'), ('demo/lili/', 'نماذج تجريبية')],
  'rights': 'جميع الحقوق محفوظة.',
  'stage_note': 'نسخة تجريبية للمراجعة — ليست الموقع الرسمي.',
 },
}

def up(depth):
    return '../' * depth

def _jsonld(lang, title, desc, canonical_path):
    prod = 'https://hassanlabibdigital.xyz/'
    name = title.split(' | ')[0]
    org = {
        '@type': 'Organization', '@id': prod + '#org', 'name': 'Hassan Labib Digital Services',
        'url': prod, 'logo': prod + 'logo.svg',
        'description': ('A digital studio in Cairo producing AI-assisted video, running social channels, and building websites and apps in Arabic and English.'
                        if lang == 'en' else
                        'استوديو رقمي في القاهرة بينتج فيديو بالذكاء الاصطناعي ويدير سوشيال ميديا ويبني مواقع وتطبيقات بالعربي والإنجليزي.'),
        'areaServed': ['EG', 'SA', 'AE', 'KW', 'QA', 'GB', 'US'],
        'contactPoint': {'@type': 'ContactPoint', 'telephone': '+201222462332', 'contactType': 'sales', 'availableLanguage': ['ar', 'en']},
        'sameAs': [YT, FB, LI],
    }
    if canonical_path in ('index.html', 'ar/index.html'):
        data = [org, {'@type': 'WebSite', 'url': prod, 'name': 'Hassan Labib Digital Services',
                      'inLanguage': ['en', 'ar'], 'publisher': {'@id': prod + '#org'}}]
    elif canonical_path.startswith(('services/', 'ar/services/')):
        data = [{'@type': 'Service', 'name': name, 'serviceType': name, 'description': desc,
                 'provider': {'@id': prod + '#org'}, 'areaServed': ['EG', 'SA', 'AE', 'KW', 'QA', 'GB', 'US'],
                 'url': prod + canonical_path}]
    elif canonical_path.startswith(('books/', 'ar/books/')):
        data = [{'@type': 'CollectionPage', 'name': name, 'description': desc, 'url': prod + canonical_path,
                 'isPartOf': {'@id': prod + '#org'}}]
    else:
        data = [{'@type': 'WebPage', 'name': name, 'description': desc, 'url': prod + canonical_path,
                 'inLanguage': ('en' if lang == 'en' else 'ar'), 'isPartOf': {'@id': prod + '#org'}}]
    payload = {'@context': 'https://schema.org', '@graph': data}
    return '<script type="application/ld+json">' + _json.dumps(payload, ensure_ascii=False) + '</script>\n'


def head(lang, depth, title, desc, canonical_path, extra_head='', other_override=None):
    t = T[lang]
    u = up(depth)
    alt_other = other_override if other_override else (u + ('ar/index.html' if lang == 'en' else 'index.html'))
    def nh(h):
        if h.startswith('http'):
            return h
        if h.startswith('#'):
            return u + 'index.html' + h
        return u + h
    nav = ''.join(f'<a href="{nh(h)}">{l}</a>' for h, l in t['nav'])
    mnav = ''.join(f'<li><a href="{nh(h)}">{l}</a></li>' for h, l in t['nav'])
    alt_canonical = ('ar/' + canonical_path) if lang == 'en' else canonical_path[3:]
    return f"""<!doctype html>
<html lang="{t['lang']}" dir="{t['dir']}">
<head>{NOINDEX}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}/{canonical_path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hassan Labib Digital Services">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{BASE}/{canonical_path}">
<meta property="og:image" content="{BASE}/cover.svg">
<meta name="theme-color" content="#070d1c">
<link rel="alternate" hreflang="en" href="{BASE}/{(canonical_path if lang == 'en' else alt_canonical)}">
<link rel="alternate" hreflang="ar" href="{BASE}/{(alt_canonical if lang == 'en' else canonical_path)}">
<link rel="icon" href="{u}logo.svg">
<link rel="stylesheet" href="{u}assets/css/site.css?v=8">
<script src="{u}stage-mode.js"></script>
{_jsonld(lang, title, desc, canonical_path)}{extra_head}</head>
<body>
<header class="site-header">
  <div class="wrap site-header__in">
    <a class="brand" href="{u}index.html">
      <img src="{u}logo.svg" alt="">
      <span><b>{t['brand']}</b><span>{t['brand_sub']}</span></span>
    </a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <div class="header-actions">
      <a class="lang" href="{alt_other}">{t['other']}</a>
      <a class="btn btn--gold btn--sm" href="{u}quote/index.html">{t['cta']}</a>
    </div>
    <button class="nav-toggle" aria-expanded="false" aria-controls="mobileMenu">Menu</button>
  </div>
  <div class="mobile-menu" id="mobileMenu" data-open="false">
    <ul>{mnav}<li><a href="{alt_other}">{t['other']}</a></li></ul>
  </div>
</header>
<main id="main">
"""

def foot(lang, depth):
    t = T[lang]
    u = up(depth)
    svc = ''.join(f'<a href="{u}services/{sl}/index.html">{nm}</a>' for sl, nm in SERVICE_LINKS[lang])
    def link(href, label, extra=''):
        if href.startswith('http'):
            return f'<a href="{href}"{extra}>{label}</a>'
        if href.startswith('#'):
            return f'<a href="{u}index.html{href}"{extra}>{label}</a>'
        return f'<a href="{u}{href}"{extra}>{label}</a>'
    comp = ''.join(link(h, l) for h, l in t['foot_company_links'])
    els = ''.join(link(h, l, ' rel="noopener"') for h, l in t['foot_elsewhere_links'])
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer__grid">
      <div>
        <a class="brand" href="{u}index.html" style="margin-bottom:14px">
          <img src="{u}logo.svg" alt="">
          <span><b>{t['brand']}</b><span>{t['brand_sub']}</span></span>
        </a>
        <p class="muted" style="max-width:34ch">{t['foot_tag']}</p>
        <p class="muted" style="font-size:13px;margin-top:12px">{t['stage_note']}</p>
      </div>
      <div><h4>{t['foot_services']}</h4>{svc}</div>
      <div><h4>{t['foot_company']}</h4>{comp}</div>
      <div><h4>{t['foot_elsewhere']}</h4>{els}</div>
    </div>
    <div class="footer__bottom">
      <span>© 2026 Hassan Labib Digital Services. {t['rights']}</span>
      <span>Cairo, Egypt · English &amp; العربية</span>
    </div>
  </div>
</footer>
<div class="mobile-bar">
  <a href="{u}quote/index.html">{t['cta']}</a>
  <a href="{u}work/index.html">{t['nav'][1][1]}</a>
  <a href="{wa(lang)}" rel="noopener">{t['wa']}</a>
</div>
<script src="{u}assets/js/site.js?v=7"></script>
</body>
</html>
"""

HOME = {
 'en': {
  'title': 'Hassan Labib Digital Services — video, content and websites',
  'desc': 'A digital studio in Cairo producing AI-assisted video, running social channels, and building fast websites and apps. English and Arabic. Fixed price agreed before work starts.',
  'canonical': 'index.html',
  'hero_eyebrow': 'Digital studio · Cairo, working worldwide',
  'hero_h1': 'Video, content and websites that make a small brand look <em>serious</em>.',
  'hero_lead': 'We produce AI-assisted video, run social channels, and build fast websites and apps, in English and Arabic. One team from the first idea to the final file.',
  'hero_cta1': 'Get a free quote', 'hero_cta2': 'View our work',
  'hero_facts': ['English and Arabic', 'Remote delivery to the Gulf, Europe and the US', 'Price agreed before we start'],
  'strip': ['What we do', 'AI video production', 'Social media management', 'Websites &amp; apps', 'Design &amp; branding', 'AI automation', 'Digital marketing'],
  'svc_label': 'Services',
  'svc_title': 'Two things we do every day',
  'svc_lead': 'Video production and social media are our core work. The rest we do for the same clients when the project needs it.',
  'primary': [
    {'tag': 'Core service', 'title': 'AI-Powered Video Production',
     'text': 'Short-form video, cartoon episodes and ad films, produced with AI generation and finished by hand: script, voice, edit, sound and subtitles.',
     'bullets': ['Shorts and reels cut for the platform they run on', 'Animated episodes with characters that stay consistent',
                 'Voice in English or Egyptian Arabic, subtitles in either', 'Editable project files handed over on delivery'],
     'link': 'services/ai-video/index.html', 'link_text': 'See the video work', 'img': 'still1.svg', 'alt': 'Still from our animated fruit series'},
    {'tag': 'Core service', 'title': 'Social Media Management',
     'text': 'We plan the content, make it, post it, and answer the messages that come back, so the page keeps moving without you chasing it.',
     'bullets': ['A monthly plan you approve before anything is posted', 'Posts, reels and covers made in-house, not bought as templates',
                 'Captions and replies in Arabic and English', 'A monthly report of what ran and what it did'],
     'link': 'services/social-media/index.html', 'link_text': 'See how we work', 'img': 'design-en.svg', 'alt': 'Cover design made in-house'},
  ],
  'secondary_title': 'Also available',
  'secondary': [
    {'title': 'Website Development', 'slug': 'website-development', 'text': 'Fast sites and landing pages in Arabic and English, built to load on a phone and handed over with the source.'},
    {'title': 'Mobile App Development', 'slug': 'mobile-app-development', 'text': 'Android apps and installable web apps, built end to end, with the build and the source handed over.'},
    {'title': 'Graphic Design &amp; Branding', 'slug': 'design-branding', 'text': 'Logos, covers, social templates and print-ready files, in Arabic and English.'},
    {'title': 'Marketing &amp; Automation', 'slug': 'marketing-automation', 'text': 'Ad creative and targeting, plus simple automations for replies, order updates and reporting.'},
  ],
  'work_label': 'Selected work',
  'work_title': 'What we have actually made',
  'work_lead': 'Every item below says what it is: our own channel, an app we built, or a demo build made to show a style. Nothing here is dressed up as a client case study.',
  'work': [
    {'tag': 'Our own series', 'title': 'Hikayat al-Fawakih', 'sub': 'Animated cartoon series · YouTube',
     'text': 'An Egyptian-Arabic cartoon series with fruit characters. Written, generated, voiced and edited in-house; episodes run about two minutes.',
     'href': YT, 'link_text': 'Watch on YouTube', 'img': 'still1.svg', 'alt': 'Fruit cartoon still'},
    {'tag': 'Our own channel', 'title': 'Asrar', 'sub': 'Mystery &amp; horror Shorts · YouTube',
     'text': 'A daily short-video channel in Egyptian Arabic, plus a longer story every Friday. Script, voice, sound design and edit in-house.',
     'href': YT_ASRAR, 'link_text': 'Watch on YouTube', 'img': '', 'alt': '', 'mono': 'A'},
    {'tag': 'Our own channel', 'title': 'Daily Routine Lab', 'sub': 'English short-form · YouTube',
     'text': 'An English-language channel of short habit videos for a US and UK audience, built from licensed footage, motion text and our own voice.',
     'href': YT_DRL, 'link_text': 'Watch on YouTube', 'img': '', 'alt': '', 'mono': 'DRL'},
    {'tag': 'An app we built', 'title': 'Hisn al-Muslim', 'sub': 'Free Android app',
     'text': 'A free, ad-free app for daily adhkar, prayer times and a Quran reader, built end to end and now in store review.',
     'href': 'hisn-privacy.html', 'link_text': 'About the app', 'img': '', 'alt': '', 'mono': 'حصن'},
  ],
  'process_label': 'How we work',
  'process_title': 'Four steps, no surprises',
  'process': [
    {'title': 'Tell us what you need', 'text': 'Send the brief, any references you like, and your deadline. If something is unclear we ask before quoting, not after.'},
    {'title': 'Plan and price', 'text': 'You get the scope, the number of revisions and a fixed price in writing. Work starts after a 20% deposit.'},
    {'title': 'Production', 'text': 'We build it and show you a first cut or draft early enough that changes are cheap. You talk to the person doing the work.'},
    {'title': 'Delivery and revisions', 'text': 'You review, we revise within the agreed rounds, then you get the final files and the source. The rest is paid before handover.'},
  ],
  'why_label': 'Why us',
  'why_title': 'What you can actually count on',
  'why': [
    ['01', 'You talk to the person doing the work', 'No account manager passing messages. The same person who quotes it produces it.'],
    ['02', 'A price before anything starts', 'Scope, revisions and price agreed in writing first. A 20% deposit, the rest before handover.'],
    ['03', 'Arabic and English, both done properly', 'Not machine translation. Arabic copy written by a native speaker, English written for a Western reader.'],
    ['04', 'Honest labels on the portfolio', 'Our own channels, an app we built, demo builds: each one says which it is. No invented case studies or numbers.'],
  ],
  'faq_label': 'Questions',
  'faq_title': 'Before you write to us',
  'faq': [
    ['How much does a project cost?', 'It depends on the scope, so we do not publish a fixed list. Tell us what you need and you get one price for that job, in writing, before anything starts.'],
    ['How many revisions are included?', 'Video, design and cartoon work: two rounds. Websites and apps: three rounds. Anything beyond that is agreed and priced first.'],
    ['What kind of apps can you build?', 'Installable web apps that work on Android, iPhone and Huawei, and native Android apps (APK, plus AAB for publishing).'],
    ['Can you publish my app to the stores?', 'Yes, on your own developer account. Google Play charges a one-time fee and the App Store charges yearly; you pay those directly.'],
    ['How do I pay?', 'PayPal, Vodafone Cash, InstaPay or bank transfer. 20% to start, the rest before handover.'],
    ['When can I reach you?', 'Messages are answered every day, 10:00 to 19:00 Cairo time. Anything that arrives later is answered the next morning.'],
  ],
  'contact_label': 'Contact',
  'contact_title': 'Tell us what you need and get a price',
  'contact_text': 'Send the brief through the form, or message us on WhatsApp or Facebook. You get a plan and a price for your job, not a rate card.',
  'contact_btn_form': 'Open the quote form', 'contact_btn_wa': 'Message on WhatsApp', 'contact_btn_fb': 'Message on Facebook',
  'hours': 'Every day, 10:00 to 19:00 Cairo time (GMT+2).',
  'cap_series': 'Our series', 'cap_cover': 'Cover design', 'cap_anim': 'Animation',
 },
 'ar': {
  'title': 'حسن لبيب للخدمات الرقمية — فيديو ومحتوى ومواقع',
  'desc': 'استوديو رقمي في القاهرة بيعمل فيديو بالذكاء الاصطناعي، ويدير صفحات السوشيال، ويبني مواقع وتطبيقات سريعة. عربي وإنجليزي، وسعر متفق عليه قبل بدء الشغل.',
  'canonical': 'ar/index.html',
  'hero_eyebrow': 'استوديو رقمي · القاهرة، ونشتغل مع العالم',
  'hero_h1': 'فيديو ومحتوى ومواقع بتخلي البراند الصغير يبان <em>جدّي</em>.',
  'hero_lead': 'بنعمل فيديو بالذكاء الاصطناعي، وندير صفحات السوشيال، ونبني مواقع وتطبيقات سريعة، بالعربي والإنجليزي. فريق واحد من أول الفكرة لآخر ملف.',
  'hero_cta1': 'اطلب عرض سعر', 'hero_cta2': 'شوف أعمالنا',
  'hero_facts': ['عربي وإنجليزي', 'شغل عن بُعد للخليج وأوروبا وأمريكا', 'السعر بنتفق عليه قبل ما نبدأ'],
  'strip': ['بنعمل إيه', 'فيديو بالذكاء الاصطناعي', 'إدارة سوشيال ميديا', 'مواقع وتطبيقات', 'تصميم وهوية', 'أتمتة بالذكاء الاصطناعي', 'تسويق رقمي'],
  'svc_label': 'الخدمات',
  'svc_title': 'حاجتين بنعملهم كل يوم',
  'svc_lead': 'إنتاج الفيديو وإدارة السوشيال هما شغلنا الأساسي. والباقي بنعمله لنفس العملاء لما المشروع يحتاجه.',
  'primary': [
    {'tag': 'خدمة أساسية', 'title': 'إنتاج فيديو بالذكاء الاصطناعي',
     'text': 'فيديو قصير وحلقات كرتون وإعلانات، بننتجها بالذكاء الاصطناعي وبننهيها بإيدينا: سكريبت، صوت، مونتاج، مؤثرات، وترجمة.',
     'bullets': ['شورتس وريلز مقصوصة على مقاس المنصة اللي هتتنشر عليها', 'حلقات كرتون بشخصيات ثابتة من مشهد لمشهد',
                 'صوت بالعربي المصري أو الإنجليزي، وترجمة بالاتنين', 'ملفات المشروع القابلة للتعديل بتتسلّم مع الشغل'],
     'link': 'services/ai-video/index.html', 'link_text': 'شوف شغل الفيديو', 'img': 'still1.svg', 'alt': 'مشهد من مسلسل الفواكه'},
    {'tag': 'خدمة أساسية', 'title': 'إدارة سوشيال ميديا',
     'text': 'بنخطّط المحتوى، وبنعمله، وبننشره، وبنرد على الرسايل، فالصفحة ماشية من غير ما تلف وراها.',
     'bullets': ['خطة شهرية بتوافق عليها قبل نشر أي حاجة', 'بوستات وريلز وأغلفة من إنتاجنا، مش قوالب جاهزة',
                 'كابشن وردود بالعربي والإنجليزي', 'تقرير شهري بإيه اللي اتنشر وإيه اللي عمل نتيجة'],
     'link': 'services/social-media/index.html', 'link_text': 'شوف طريقة العمل', 'img': 'design-en.svg', 'alt': 'تصميم غلاف من شغلنا'},
  ],
  'secondary_title': 'وبنعمل كمان',
  'secondary': [
    {'title': 'تصميم وتطوير المواقع', 'slug': 'website-development', 'text': 'مواقع وصفحات هبوط سريعة بالعربي والإنجليزي، بتفتح على الموبايل وبتتسلّم بالسورس.'},
    {'title': 'تطوير تطبيقات الموبايل', 'slug': 'mobile-app-development', 'text': 'تطبيقات أندرويد وتطبيقات ويب قابلة للتثبيت، بتتبني من الأول للآخر وبتتسلّم بالسورس.'},
    {'title': 'تصميم وهوية بصرية', 'slug': 'design-branding', 'text': 'لوجوهات وأغلفة وقوالب سوشيال وملفات جاهزة للطبع، بالعربي والإنجليزي.'},
    {'title': 'التسويق والأتمتة', 'slug': 'marketing-automation', 'text': 'تصميم إعلانات واستهداف، وأتمتة بسيطة للردود وتحديث الطلبات والتقارير.'},
  ],
  'work_label': 'أعمال مختارة',
  'work_title': 'اللي عملناه فعلًا',
  'work_lead': 'كل حاجة تحت بتقول هي إيه: قناة بتاعتنا، تطبيق احنا بنيناه، أو نموذج تجريبي معمول عشان يوضّح الأسلوب. مفيش حاجة هنا متقدّمة كقصة نجاح لعميل.',
  'work': [
    {'tag': 'مسلسلنا', 'title': 'حكايات الفواكه', 'sub': 'مسلسل كرتون · يوتيوب',
     'text': 'مسلسل كرتون بالعامية المصرية شخصياته فواكه. اتكتب واتولّد واتكلّم واتعمل مونتاجه عندنا، والحلقة حوالي دقيقتين.',
     'href': YT, 'link_text': 'شاهد على يوتيوب', 'img': 'still1.svg', 'alt': 'مشهد من الكرتون'},
    {'tag': 'قناتنا', 'title': 'أسرار', 'sub': 'شورتس غموض ورعب · يوتيوب',
     'text': 'قناة فيديو قصير يومية بالعامية المصرية، وكل جمعة حكاية أطول. السكريبت والصوت والمؤثرات والمونتاج عندنا.',
     'href': YT_ASRAR, 'link_text': 'شاهد على يوتيوب', 'img': '', 'alt': '', 'mono': 'أ'},
    {'tag': 'قناتنا', 'title': 'Daily Routine Lab', 'sub': 'محتوى قصير بالإنجليزي · يوتيوب',
     'text': 'قناة إنجليزية بفيديوهات قصيرة عن العادات اليومية لجمهور أمريكا وبريطانيا، مبنية على لقطات مرخّصة ونصوص متحركة وصوتنا.',
     'href': YT_DRL, 'link_text': 'شاهد على يوتيوب', 'img': '', 'alt': '', 'mono': 'DRL'},
    {'tag': 'تطبيق بنيناه', 'title': 'حصن المسلم', 'sub': 'تطبيق أندرويد مجاني',
     'text': 'تطبيق مجاني بدون إعلانات لأذكار اليوم ومواقيت الصلاة وقارئ للقرآن، اتبنى من الأول للآخر وهو دلوقتي تحت المراجعة في المتجر.',
     'href': 'hisn-privacy.html', 'link_text': 'عن التطبيق', 'img': '', 'alt': '', 'mono': 'حصن'},
  ],
  'process_label': 'طريقة العمل',
  'process_title': 'أربع خطوات من غير مفاجآت',
  'process': [
    {'title': 'قولنا محتاج إيه', 'text': 'ابعت البريف وأي مرجع عاجبك والميعاد. ولو في حاجة مش واضحة بنسأل قبل ما نسعّر، مش بعدها.'},
    {'title': 'خطة وسعر', 'text': 'بتاخد نطاق الشغل وعدد التعديلات وسعر نهائي مكتوب. الشغل بيبدأ بعد ٢٠٪ مقدم.'},
    {'title': 'التنفيذ', 'text': 'بننفّذ وبنوريك أول نسخة بدري عشان التعديل يبقى رخيص. وبتتكلم مع اللي بيعمل الشغل نفسه.'},
    {'title': 'التسليم والتعديلات', 'text': 'بتراجع، وبنعدّل في حدود الجولات المتفق عليها، وبعدها بتاخد الملفات النهائية والملفات المصدر. والباقي بيتدفع قبل التسليم.'},
  ],
  'why_label': 'ليه احنا',
  'why_title': 'اللي تقدر تعتمد عليه فعلًا',
  'why': [
    ['01', 'بتتكلم مع اللي بيعمل الشغل', 'مفيش وسيط بينقّل كلام. نفس الشخص اللي سعّر هو اللي ينفّذ.'],
    ['02', 'السعر قبل ما نبدأ', 'النطاق والتعديلات والسعر بنتفق عليهم مكتوب الأول. ٢٠٪ مقدم والباقي قبل التسليم.'],
    ['03', 'عربي وإنجليزي كل واحد صح', 'مش ترجمة آلية. العربي بيكتبه حد أهله، والإنجليزي مكتوب لقارئ غربي.'],
    ['04', 'تسمية صريحة على كل شغل', 'قنواتنا، تطبيق بنيناه، ونماذج تجريبية: كل حاجة بتقول هي إيه. مفيش قصص نجاح أو أرقام مخترعة.'],
  ],
  'faq_label': 'أسئلة',
  'faq_title': 'قبل ما تكلمنا',
  'faq': [
    ['المشروع بيتكلف كام؟', 'على حسب حجم الشغل، عشان كده مفيش لستة أسعار ثابتة. قولنا محتاج إيه وبتاخد سعر واحد للشغل ده، مكتوب، قبل ما نبدأ.'],
    ['كام تعديل متضمّن؟', 'فيديو وتصميم وكرتون: جولتين. مواقع وتطبيقات: ٣ جولات. وأي زيادة بنتفق عليها ونسعّرها الأول.'],
    ['بتعملوا تطبيقات إيه؟', 'تطبيقات ويب قابلة للتثبيت على أندرويد وآيفون وهواوي، وتطبيقات أندرويد أصلية (APK، وAAB للنشر).'],
    ['تنشروا التطبيق على المتاجر؟', 'أيوه، على حساب المطوّر بتاعك. جوجل بلاي بتاخد رسم مرة واحدة، وآب ستور سنوي؛ وده بتدفعه انت مباشرة.'],
    ['بدفع إزاي؟', 'باي بال، فودافون كاش، إنستا باي، أو تحويل بنكي. ٢٠٪ في الأول والباقي قبل التسليم.'],
    ['أوصلكم امتى؟', 'الرسايل بنرد عليها كل يوم من ١٠ الصبح لـ ٧ بالليل بتوقيت القاهرة. وأي حاجة بتيجي بعد كده بنرد عليها الصبح.'],
  ],
  'contact_label': 'تواصل',
  'contact_title': 'قولنا محتاج إيه وخد سعر',
  'contact_text': 'ابعت البريف من الفورم، أو كلّمنا على واتساب أو فيسبوك. بتاخد خطة وسعر لشغلك، مش لستة أسعار.',
  'contact_btn_form': 'افتح فورم طلب السعر', 'contact_btn_wa': 'كلمنا على واتساب', 'contact_btn_fb': 'كلمنا على فيسبوك',
  'hours': 'كل يوم من ١٠ الصبح لـ ٧ بالليل بتوقيت القاهرة (GMT+2).',
  'cap_series': 'مسلسلنا', 'cap_cover': 'تصميم غلاف', 'cap_anim': 'أنيميشن',
 },
}

def card_media(img, alt, u, mono='', sub=''):
    if not img:
        return (f'<div class="card__media card__media--ph"><span>{html.escape(mono)}</span>'
                f'<small>{sub}</small></div>')
    return f'<div class="card__media"><img src="{u}{img}" alt="{html.escape(alt)}" loading="lazy"></div>'

def render_home(lang):
    c = HOME[lang]
    depth = 0 if lang == 'en' else 1
    u = up(depth)
    out = [head(lang, depth, c['title'], c['desc'], c['canonical'])]

    out.append(f"""
<section class="hero">
  <div class="wrap hero__grid">
    <div>
      <p class="eyebrow">{c['hero_eyebrow']}</p>
      <h1>{c['hero_h1']}</h1>
      <p class="lead hero__lead">{c['hero_lead']}</p>
      <div class="hero__cta">
        <a class="btn btn--gold" href="{u}quote/index.html">{c['hero_cta1']}</a>
        <a class="btn btn--ghost" href="#work">{c['hero_cta2']}</a>
      </div>
      <ul class="hero__facts">{''.join(f'<li>{f}</li>' for f in c['hero_facts'])}</ul>
    </div>
    <div class="collage">
      <figure><img src="{u}still2.svg" alt="" loading="eager"><figcaption>{c['cap_series']}</figcaption></figure>
      <figure><img src="{u}design-en.svg" alt="" loading="lazy"><figcaption>{c['cap_cover']}</figcaption></figure>
      <figure><img src="{u}still4.svg" alt="" loading="lazy"><figcaption>{c['cap_anim']}</figcaption></figure>
    </div>
  </div>
</section>
<div class="strip"><div class="wrap strip__in">
  <strong>{c['strip'][0]}</strong>
  {''.join(f'<span>{s}</span>' for s in c['strip'][1:])}
</div></div>
""")

    prim = ''.join(f"""
      <article class="card">
        {card_media(p['img'], p['alt'], u)}
        <div class="card__body">
          <span class="card__tag">{p['tag']}</span>
          <h3>{p['title']}</h3>
          <p>{p['text']}</p>
          <ul class="card__list">{''.join(f'<li>{b}</li>' for b in p['bullets'])}</ul>
          <a class="card__foot" href="{u}{p['link']}">{p['link_text']} →</a>
        </div>
      </article>""" for p in c['primary'])
    sec = ''.join(f"""
      <a class="card card--flat card--mini" href="{u}services/{s['slug']}/index.html">
        <h3 style="font-size:18px">{s['title']}</h3>
        <p>{s['text']}</p>
        <span class="card__foot">{'Learn more' if lang=='en' else 'اعرف أكتر'} →</span>
      </a>""" for s in c['secondary'])
    out.append(f"""
<section class="section" id="services">
  <div class="wrap">
    <div class="head"><div><p class="eyebrow">{c['svc_label']}</p><h2>{c['svc_title']}</h2><p>{c['svc_lead']}</p></div></div>
    <div class="grid grid--2">{prim}</div>
    <h3 style="margin:clamp(32px,4vw,48px) 0 18px;font-size:clamp(19px,2vw,24px)">{c['secondary_title']}</h3>
    <div class="grid grid--4">{sec}</div>
  </div>
</section>""")

    wc = ''.join(f"""
      <article class="card work-card">
        {card_media(w['img'], w['alt'], u, w.get('mono',''), w.get('sub',''))}
        <div class="card__body">
          <div class="label-row"><span class="card__tag card__tag--soft">{w['tag']}</span></div>
          <h3>{w['title']}</h3>
          <p class="muted" style="font-size:13.5px;margin-top:-6px">{w['sub']}</p>
          <p>{w['text']}</p>
          <a class="card__foot" href="{w['href'] if w['href'].startswith('http') else u + w['href']}" rel="noopener">{w['link_text']} →</a>
        </div>
      </article>""" for w in c['work'])
    out.append(f"""
<section class="section" id="work">
  <div class="wrap">
    <div class="head"><div><p class="eyebrow">{c['work_label']}</p><h2>{c['work_title']}</h2><p>{c['work_lead']}</p></div></div>
    <div class="grid grid--2">{wc}</div>
  </div>
</section>""")

    steps = ''.join(f'<div class="step"><h3>{s["title"]}</h3><p>{s["text"]}</p></div>' for s in c['process'])
    out.append(f"""
<section class="section section--tight" id="process">
  <div class="wrap">
    <div class="head"><div><p class="eyebrow">{c['process_label']}</p><h2>{c['process_title']}</h2></div></div>
    <div class="steps">{steps}</div>
  </div>
</section>""")

    why = ''.join(f'<div><span class="dot">{n}</span><div><h3>{h}</h3><p>{p}</p></div></div>' for n, h, p in c['why'])
    out.append(f"""
<section class="section section--tight">
  <div class="wrap">
    <div class="head"><div><p class="eyebrow">{c['why_label']}</p><h2>{c['why_title']}</h2></div></div>
    <div class="why">{why}</div>
  </div>
</section>""")

    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in c['faq'])
    out.append(f"""
<section class="section section--tight" id="faq">
  <div class="wrap">
    <div class="head"><div><p class="eyebrow">{c['faq_label']}</p><h2>{c['faq_title']}</h2></div></div>
    <div class="faq">{faq}</div>
  </div>
</section>""")

    out.append(f"""
<section class="section" id="contact">
  <div class="wrap">
    <div class="cta-band">
      <p class="eyebrow">{c['contact_label']}</p>
      <h2>{c['contact_title']}</h2>
      <p>{c['contact_text']}</p>
      <div class="cta-band__actions">
        <a class="btn btn--gold" href="{u}quote/index.html">{c['contact_btn_form']}</a>
        <a class="btn btn--wa" href="{wa(lang)}" rel="noopener">{c['contact_btn_wa']}</a>
        <a class="btn btn--ghost" href="{FB}" rel="noopener">{c['contact_btn_fb']}</a>
      </div>
      <p class="note" style="margin-top:18px">{c['hours']}</p>
    </div>
  </div>
</section>""")

    out.append(foot(lang, depth))
    return ''.join(out)

def write(path, content):
    full = os.path.join(ROOT, path)
    d = os.path.dirname(full)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)
    print('wrote', path, len(content), 'bytes')


# ---------------------------------------------------------------- services
# Content lives in services_en.py / services_ar.py so both languages stay in one place.
from services_en import EN as _EN
from services_ar import AR as _AR

SLUGS = ['ai-video', 'social-media', 'website-development', 'mobile-app-development', 'design-branding', 'marketing-automation']
SERVICES = {sl: {'en': _EN[sl], 'ar': _AR[sl]} for sl in SLUGS}

SERVICE_LINKS = {
 'en': [(s, SERVICES[s]['en']['nav']) for s in SLUGS],
 'ar': [(s, SERVICES[s]['ar']['nav']) for s in SLUGS],
}

EX_HREF = {
 'YT': YT, 'YT_DRL': YT_DRL, 'YT_ASRAR': YT_ASRAR,
 'hisn': 'hisn-privacy.html', 'design': 'gallery/',
 'index': 'index.html', 'support': 'support/',
}

def render_service(slug, lang):
    sv = dict(SERVICES[slug][lang])
    if slug in pricing.TURNAROUND:
        sv['timeline'] = pricing.TURNAROUND[slug][lang]
    depth = 2 if lang == 'en' else 3
    u = up(depth)
    other = ('../../ar/services/%s/index.html' % slug) if lang == 'en' else ('../../../services/%s/index.html' % slug)
    canonical = ('services/%s/index.html' % slug) if lang == 'en' else ('ar/services/%s/index.html' % slug)
    back = ('../../index.html#services' if lang == 'en' else '../../../index.html#services')
    labels = {
      'en': {'crumb': 'Services', 'what': 'What you get', 'not': 'What is not included', 'how': 'How it works',
             'ex': 'Real example', 'facts': 'The practical details', 'timeline': 'Typical turnaround',
             'revisions': 'Revisions', 'delivery': 'Delivery', 'payment': 'Payment',
             'cta': 'Get a free quote', 'cta2': 'See the work', 'work_href': '../../index.html#work',
             'faq': 'Questions', 'next': 'Other services'},
      'ar': {'crumb': 'الخدمات', 'what': 'بتاخد إيه', 'not': 'اللي مش شامل', 'how': 'بتشتغل إزاي',
             'ex': 'مثال حقيقي', 'facts': 'التفاصيل العملية', 'timeline': 'المدة التقديرية',
             'revisions': 'التعديلات', 'delivery': 'التسليم', 'payment': 'الدفع',
             'cta': 'اطلب عرض سعر', 'cta2': 'شوف الأعمال', 'work_href': '../../../index.html#work',
             'faq': 'أسئلة', 'next': 'خدمات تانية'},
    }[lang]
    out = [head(lang, depth, sv['meta_title'], sv['meta_desc'], canonical, other_override=other)]
    deliver = ''.join(f'<li>{d}</li>' for d in sv['deliver'])
    notinc = ''.join(f'<li>{d}</li>' for d in sv['not_included'])
    steps = ''.join(f'<div class="step"><h3>{t}</h3><p>{x}</p></div>' for t, x in sv['steps'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in sv['faq'])
    ex_t, ex_d, ex_key = sv['example']
    ex_href = EX_HREF.get(ex_key, ex_key)
    if not ex_href.startswith('http'):
        ex_href = u + ex_href
    facts = ''.join(f'<div class="fact"><dt>{labels[k]}</dt><dd>{sv[k]}</dd></div>'
                    for k in ('timeline', 'revisions', 'delivery', 'payment'))
    others = ''.join(f'<a class="pill" href="{u}services/{sl}/index.html">{SERVICES[sl][lang]["nav"]}</a>'
                     for sl in SLUGS if sl != slug)
    out.append(f"""
<section class="page-head">
  <div class="wrap">
    <p class="breadcrumb"><a href="{back}">{labels['crumb']}</a> / {sv['title']}</p>
    <h1>{sv['title']}</h1>
    <p class="lead">{sv['lead']}</p>
    <div class="hero__cta" style="margin-top:26px">
      <a class="btn btn--gold" href="{u}quote/index.html">{labels['cta']}</a>
      <a class="btn btn--ghost" href="{labels['work_href']}">{labels['cta2']}</a>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div>
      <h2 style="font-size:clamp(22px,2.4vw,30px);margin-bottom:14px">{labels['what']}</h2>
      <p class="lead" style="margin-bottom:18px">{sv['body']}</p>
      <ul class="card__list" style="gap:12px">{deliver}</ul>
      <h3 style="font-size:19px;margin:26px 0 10px">{labels['not']}</h3>
      <ul class="card__list card__list--x" style="gap:10px">{notinc}</ul>
    </div>
    <div>
      <aside class="card card--flat" style="padding:clamp(20px,2.4vw,28px)">
        <span class="card__tag card__tag--soft">{labels['ex']}</span>
        <h3 style="font-size:20px;margin:14px 0 8px">{ex_t}</h3>
        <p>{ex_d}</p>
        <a class="card__foot" href="{ex_href}" rel="noopener">{'Open' if lang=='en' else 'افتح'} →</a>
      </aside>
      <div class="facts">
        <h3 style="font-size:19px;margin-bottom:6px">{labels['facts']}</h3>
        <dl>{facts}</dl>
      </div>
    </div>
  </div>
</section>
<section class="section section--tight">
  <div class="wrap">
    <div class="head"><div><h2>{labels['how']}</h2></div></div>
    <div class="steps">{steps}</div>
  </div>
</section>
<section class="section section--tight">
  <div class="wrap">
    <div class="head"><div><h2>{labels['faq']}</h2></div></div>
    <div class="faq">{faq}</div>
  </div>
</section>
<section class="section section--tight">
  <div class="wrap">
    <h2 style="font-size:19px;margin-bottom:14px">{labels['next']}</h2>
    <div class="pills">{others}</div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="cta-band">
      <h2>{sv['title']}</h2>
      <p>{sv['lead']}</p>
      <div class="cta-band__actions">
        <a class="btn btn--gold" href="{u}quote/index.html">{labels['cta']}</a>
        <a class="btn btn--wa" href="{wa(lang)}" rel="noopener">{T[lang]['wa']}</a>
      </div>
    </div>
  </div>
</section>""")
    out.append(foot(lang, depth))
    return ''.join(out)

def render_all_services():
    for slug in SLUGS:
        write('services/%s/index.html' % slug, render_service(slug, 'en'))
        write('ar/services/%s/index.html' % slug, render_service(slug, 'ar'))

# ---------------------------------------------------------------- portfolio
WORK = {
 'en': {'title': 'Work | Hassan Labib Digital Services',
  'meta': 'Our own channels, an app we built, design samples and demo builds. Every item is labelled with what it is.',
  'canonical': 'work/index.html', 'h1': 'Work',
  'lead': 'Our own channels, an app we built, design samples, and demo builds made to show a style. Each item is labelled with what it is, so you can judge the work and not a claim.',
  'items': [
    {'tag': 'Our own series', 'type': 'AI video production', 'name': 'Hikayat al-Fawakih', 'img': 'still1.svg',
     'text': 'An Egyptian-Arabic cartoon series with fruit characters. Written, generated, voiced and edited in-house. Episodes run about two minutes and publish weekly on YouTube.',
     'href': YT, 'link': 'Watch the series'},
    {'tag': 'Our own channel', 'type': 'AI video production', 'name': 'Asrar', 'mono': 'A',
     'text': 'A daily mystery and horror Shorts channel in Egyptian Arabic, plus a longer story every Friday. Script, voice, sound design and edit in-house.',
     'href': YT_ASRAR, 'link': 'Watch the channel'},
    {'tag': 'Our own channel', 'type': 'AI video production', 'name': 'Daily Routine Lab', 'mono': 'DRL',
     'text': 'An English-language channel of short habit videos for a US and UK audience, built from licensed footage, motion text and our own voice.',
     'href': YT_DRL, 'link': 'Watch the channel'},
    {'tag': 'An app we built', 'type': 'Web &amp; app development', 'name': 'Hisn al-Muslim', 'mono': 'حصن',
     'text': 'A free, ad-free Android app for daily adhkar, prayer times and a Quran reader. Built end to end, now in store review.',
     'href': 'hisn-privacy.html', 'link': 'About the app'},
    {'tag': 'Sample work', 'type': 'Graphic design &amp; branding', 'name': 'Design gallery', 'img': 'design-ar.svg',
     'text': 'Covers, series art and social pieces made in Arabic and English. These are samples made to show a style, not work commissioned by a client.',
     'href': 'gallery/', 'link': 'Open the gallery'},
    {'tag': 'Demo build', 'type': 'Website design', 'name': 'Demo sites', 'mono': 'Demo',
     'text': 'Four small business site concepts (a salon, two clinics and a booking page). Fictional businesses, built to show layout and booking flow, not client work.',
     'href': 'demo/lili/', 'link': 'Open a demo'},
  ]},
 'ar': {'title': 'أعمالنا | حسن لبيب للخدمات الرقمية',
  'meta': 'قنواتنا، تطبيق بنيناه، عينات تصميم، ونماذج تجريبية. كل عنصر مكتوب جنبه هو إيه.',
  'canonical': 'ar/work/index.html', 'h1': 'أعمالنا',
  'lead': 'قنواتنا، وتطبيق بنيناه، وعينات تصميم، ونماذج تجريبية معمولة عشان توضّح الأسلوب. كل عنصر مكتوب جنبه هو إيه، عشان تحكم على الشغل مش على كلام.',
  'items': [
    {'tag': 'مسلسلنا', 'type': 'إنتاج فيديو بالذكاء الاصطناعي', 'name': 'حكايات الفواكه', 'img': 'still1.svg',
     'text': 'مسلسل كرتون بالعامية المصرية شخصياته فواكه. اتكتب واتولّد واتكلّم واتعمل مونتاجه عندنا. الحلقة حوالي دقيقتين وبتنزل كل أسبوع على يوتيوب.',
     'href': YT, 'link': 'شاهد المسلسل'},
    {'tag': 'قناتنا', 'type': 'إنتاج فيديو بالذكاء الاصطناعي', 'name': 'أسرار', 'mono': 'أسرار',
     'text': 'قناة شورتس غموض ورعب بالعامية المصرية كل يوم، وكل جمعة حكاية أطول. السكريبت والصوت والمؤثرات والمونتاج عندنا.',
     'href': YT_ASRAR, 'link': 'شاهد القناة'},
    {'tag': 'قناتنا', 'type': 'إنتاج فيديو بالذكاء الاصطناعي', 'name': 'Daily Routine Lab', 'mono': 'DRL',
     'text': 'قناة إنجليزية بفيديوهات قصيرة عن العادات اليومية لجمهور أمريكا وبريطانيا، مبنية على لقطات مرخّصة ونصوص متحركة وصوتنا.',
     'href': YT_DRL, 'link': 'شاهد القناة'},
    {'tag': 'تطبيق بنيناه', 'type': 'مواقع وتطبيقات', 'name': 'حصن المسلم', 'mono': 'حصن',
     'text': 'تطبيق أندرويد مجاني بدون إعلانات لأذكار اليوم ومواقيت الصلاة وقارئ للقرآن. اتبنى من الأول للآخر وتحت المراجعة في المتجر.',
     'href': 'hisn-privacy.html', 'link': 'عن التطبيق'},
    {'tag': 'عينات', 'type': 'تصميم وهوية بصرية', 'name': 'معرض التصميم', 'img': 'design-ar.svg',
     'text': 'أغلفة وفنون مسلسلات وشغل سوشيال بالعربي والإنجليزي. دي عينات معمولة عشان توضّح الأسلوب، مش شغل مطلوب من عميل.',
     'href': 'gallery/', 'link': 'افتح المعرض'},
    {'tag': 'نموذج تجريبي', 'type': 'تصميم مواقع', 'name': 'مواقع تجريبية', 'mono': 'تجريبي',
     'text': 'أربع أفكار مواقع لبيزنس صغير (صالون وعيادتين وصفحة حجز). بيزنس وهمي، معمولة عشان توضّح التخطيط ومسار الحجز، مش شغل عملاء.',
     'href': 'demo/lili/', 'link': 'افتح نموذج'},
  ]},
}

def render_work(lang):
    c = WORK[lang]
    depth = 1 if lang == 'en' else 2
    u = up(depth)
    other = ('../ar/work/index.html' if lang == 'en' else '../../work/index.html')
    out = [head(lang, depth, c['title'], c['meta'], c['canonical'], other_override=other)]
    cards = ''.join(f"""
      <article class="card work-card">
        {card_media(it.get('img',''), it['name'], u, it.get('mono',''), it['type'])}
        <div class="card__body">
          <div class="label-row"><span class="card__tag card__tag--soft">{it['tag']}</span><span class="muted" style="font-size:13px">{it['type']}</span></div>
          <h3>{it['name']}</h3>
          <p>{it['text']}</p>
          <a class="card__foot" href="{it['href'] if it['href'].startswith('http') else u + it['href']}" rel="noopener">{it['link']} →</a>
        </div>
      </article>""" for it in c['items'])
    out.append(f"""
<section class="page-head"><div class="wrap"><h1>{c['h1']}</h1><p class="lead">{c['lead']}</p></div></section>
<section class="section"><div class="wrap"><div class="grid grid--2">{cards}</div></div></section>
<section class="section"><div class="wrap"><div class="cta-band">
  <h2>{'Have something similar in mind?' if lang=='en' else 'في حاجة شبه دي في دماغك؟'}</h2>
  <div class="cta-band__actions">
    <a class="btn btn--gold" href="{u}quote/index.html">{T[lang]['cta']}</a>
    <a class="btn btn--wa" href="{wa(lang)}" rel="noopener">{T[lang]['wa']}</a>
  </div>
</div></div></section>""")
    out.append(foot(lang, depth))
    return ''.join(out)

# ---------------------------------------------------------------- quote form
QUOTE = {
 'en': {'title': 'Get a free quote | Hassan Labib Digital Services',
  'meta': 'Tell us what you need and get a plan and a price for that job. Name, email, service, budget and details.',
  'canonical': 'quote/index.html', 'h1': 'Get a free quote',
  'lead': 'Tell us what you need. You get a plan, a scope and one price for that job, in writing, before anything starts.',
  'name': 'Your name', 'email': 'Email', 'phone': 'Phone or WhatsApp', 'svc': 'Service', 'budget': 'Budget range', 'details': 'Project details', 'when': 'When do you need it?',
  'submit': 'Send the request', 'note': 'We answer every day, 10:00 to 19:00 Cairo time. Nothing is charged for a quote.',
  'ok_title': 'Your request is ready to send',
  'ok_body': 'Press the WhatsApp button below. The message is already written with what you typed; press send in WhatsApp and it reaches the business line at 01222462332. Nothing is sent until you press send there.',
  'ok_btn': 'Send it on WhatsApp',
  'copy_btn': 'Copy the text instead',
  'copied': 'Copied.',
  'deliver_note': 'Delivery: the request is handed to WhatsApp with your details written in, because the studio has no email inbox on this site yet.',
  'staging_note': 'This is the staging copy: the red test badge blocks the WhatsApp button, so no message leaves this copy. On the live site the same button opens WhatsApp with your text ready to send.',
  'services': ['AI-powered video production', 'Social media management', 'Website or app', 'Design and branding', 'AI automation', 'Digital marketing'],
  'budgets': ['Under $500', '$500 - $1,500', '$1,500 - $5,000', '$5,000 - $15,000', 'Over $15,000', 'Not sure yet'],
  'budget_label': 'Budget range (USD)'},
 'ar': {'title': 'اطلب عرض سعر | حسن لبيب للخدمات الرقمية',
  'meta': 'قولنا محتاج إيه وخد خطة وسعر للشغل ده. الاسم والإيميل والخدمة والميزانية والتفاصيل.',
  'canonical': 'ar/quote/index.html', 'h1': 'اطلب عرض سعر',
  'lead': 'قولنا محتاج إيه. بتاخد خطة ونطاق وسعر واحد للشغل ده، مكتوب، قبل ما نبدأ.',
  'name': 'اسمك', 'email': 'الإيميل', 'phone': 'تليفون أو واتساب', 'svc': 'الخدمة', 'budget': 'الميزانية', 'details': 'تفاصيل المشروع', 'when': 'محتاجه امتى؟',
  'submit': 'ابعت الطلب', 'note': 'بنرد كل يوم من ١٠ الصبح لـ ٧ بالليل بتوقيت القاهرة. وعرض السعر مجاني.',
  'ok_title': 'طلبك جاهز يتبعت',
  'ok_body': 'دوس على زرار واتساب تحت. الرسالة مكتوبة بكل اللي كتبته؛ دوس إرسال جوه واتساب وتوصل لخط الأعمال ٠١٢٢٢٤٦٢٣٣٢. مفيش حاجة بتتبعت غير لما تدوس إرسال هناك.',
  'ok_btn': 'ابعتها على واتساب',
  'copy_btn': 'انسخ النص بدل كده',
  'copied': 'اتنسخ.',
  'deliver_note': 'التوصيل: الطلب بيتسلم لواتساب وفيه كل بياناتك، لأن مفيش إيميل للاستوديو على الموقع لحد دلوقتي.',
  'staging_note': 'دي النسخة التجريبية: شريط الاختبار الأحمر بيمنع زرار واتساب، فمفيش رسالة بتخرج منها. على الموقع الرسمي نفس الزرار بيفتح واتساب والنص جاهز للإرسال.',
  'services': ['إنتاج فيديو بالذكاء الاصطناعي', 'إدارة سوشيال ميديا', 'موقع أو تطبيق', 'تصميم وهوية', 'أتمتة بالذكاء الاصطناعي', 'تسويق رقمي'],
  'budgets': ['أقل من ٥٠٠ دولار', '٥٠٠ - ١٥٠٠ دولار', '١٥٠٠ - ٥٠٠٠ دولار', '٥٠٠٠ - ١٥٠٠٠ دولار', 'أكتر من ١٥٠٠٠ دولار', 'لسه مش محدد'],
  'budget_label': 'الميزانية (بالدولار)'},
}

def render_quote(lang):
    c = QUOTE[lang]
    depth = 1 if lang == 'en' else 2
    u = up(depth)
    other = ('../ar/quote/index.html' if lang == 'en' else '../../quote/index.html')
    opts = ''.join(f'<option>{s}</option>' for s in c['services'])
    bopts = ''.join(f'<option>{b}</option>' for b in c['budgets'])
    out = [head(lang, depth, c['title'], c['meta'], c['canonical'], other_override=other)]
    out.append(f"""
<section class="page-head"><div class="wrap"><h1>{c['h1']}</h1><p class="lead">{c['lead']}</p></div></section>
<section class="section"><div class="wrap split">
  <div>
  <form class="form" id="quoteForm" novalidate>
    <div class="form__row">
      <div class="field"><label for="q-name">{c['name']}</label><input id="q-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="q-email">{c['email']}</label><input id="q-email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="form__row">
      <div class="field"><label for="q-phone">{c['phone']}</label><input id="q-phone" name="phone" type="tel" required autocomplete="tel"></div>
      <div class="field"><label for="q-when">{c['when']}</label><input id="q-when" name="when" placeholder="e.g. within 2 weeks" autocomplete="off"></div>
    </div>
    <div class="field" style="position:absolute;left:-9999px" aria-hidden="true">
      <label for="q-company">Company</label><input id="q-company" name="company" tabindex="-1" autocomplete="off">
    </div>
    <div class="form__row">
      <div class="field"><label for="q-svc">{c['svc']}</label><select id="q-svc" name="service">{opts}</select></div>
      <div class="field"><label for="q-budget">{c.get('budget_label', c['budget'])}</label><select id="q-budget" name="budget">{bopts}</select></div>
    </div>
    <div class="field"><label for="q-details">{c['details']}</label><textarea id="q-details" name="details" required></textarea></div>
    <button class="btn btn--gold" type="submit">{c['submit']}</button>
    <p class="note">{c['note']}</p>
    <p class="note">{c['deliver_note']}</p>
  </form>
  <div id="quoteDone" class="alert" hidden>
    <strong style="display:block;margin-bottom:6px">{c['ok_title']}</strong>
    <p style="margin-bottom:12px">{c['ok_body']}</p>
    <a class="btn btn--wa btn--block" id="waSend" href="{wa(lang)}" rel="noopener" target="_blank">{c['ok_btn']}</a>
    <button class="btn btn--ghost btn--block" id="copyReq" type="button" style="margin-top:10px">{c['copy_btn']}</button>
    <p class="note" id="copyOk" hidden style="margin-top:8px">{c['copied']}</p>
    <p class="note" style="margin-top:10px;color:#ffcf8b">{c['staging_note']}</p>
  </div>
  </div>
  <aside class="card card--flat" style="padding:clamp(20px,2.4vw,28px)">
    <h3 style="font-size:19px;margin-bottom:10px">{T[lang]['wa']}</h3>
    <p class="muted" style="font-size:14.5px">{c['note']}</p>
    <a class="btn btn--wa btn--block" style="margin-top:14px" href="{wa(lang)}" rel="noopener">{T[lang]['wa']}</a>
    <a class="btn btn--ghost btn--block" style="margin-top:10px" href="{u}index.html#work">{'See the work' if lang=='en' else 'شوف الأعمال'}</a>
  </aside>
</div></section>
<script>
(function(){{
  var f=document.getElementById('quoteForm'), done=document.getElementById('quoteDone');
  var L = {_json.dumps({ 'head': ('Quote request from the website' if lang=='en' else 'طلب عرض سعر من الموقع'),
      'name': ('Name' if lang=='en' else 'الاسم'),
      'email': ('Email' if lang=='en' else 'الإيميل'),
      'phone': ('Phone' if lang=='en' else 'تليفون/واتساب'),
      'svc': ('Service' if lang=='en' else 'الخدمة'),
      'budget': ('Budget' if lang=='en' else 'الميزانية'),
      'when': ('Needed by' if lang=='en' else 'محتاجه امتى'),
      'details': ('Details' if lang=='en' else 'التفاصيل')}, ensure_ascii=False)};
  if(!f) return;
  f.addEventListener('submit', function(e){{
    e.preventDefault();
    var name=document.getElementById('q-name').value.trim();
    var mail=document.getElementById('q-email').value.trim();
    var phone=document.getElementById('q-phone').value.trim();
    var det=document.getElementById('q-details').value.trim();
    var trap=document.getElementById('q-company').value.trim();
    if(trap){{return;}}                                  // honeypot: silently ignored
    if(!name){{document.getElementById('q-name').focus();return;}}
    if(!mail||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(mail)){{document.getElementById('q-email').focus();return;}}
    if(!phone){{document.getElementById('q-phone').focus();return;}}
    if(!det){{document.getElementById('q-details').focus();return;}}
    var svc=document.getElementById('q-svc').value;
    var bud=document.getElementById('q-budget').value;
    var when=document.getElementById('q-when').value.trim();
    var lines=[L.head,'',L.name+': '+name,L.email+': '+mail,L.phone+': '+phone,L.svc+': '+svc,L.budget+': '+bud];
    if(when){{lines.push(L.when+': '+when);}}
    lines.push('',L.details+': '+det);
    var msg=lines.join(String.fromCharCode(10));
    var base=document.getElementById('waSend').getAttribute('href').split('?')[0];
    document.getElementById('waSend').setAttribute('href', base+'?text='+encodeURIComponent(msg));
    f.hidden=true; done.hidden=false;
    var top=done.getBoundingClientRect().top+window.pageYOffset-118;
    window.scrollTo({{top:top<0?0:top,behavior:'smooth'}});
    var copyBtn=document.getElementById('copyReq'), copyOk=document.getElementById('copyOk');
    copyBtn.addEventListener('click', function(){{
      var done2=function(){{copyOk.hidden=false;}};
      if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(msg).then(done2, done2);}}
      else{{var ta=document.createElement('textarea');ta.value=msg;document.body.appendChild(ta);ta.select();try{{document.execCommand('copy');}}catch(err){{}}document.body.removeChild(ta);done2();}}
    }});
  }});
}})();
</script>""")
    out.append(foot(lang, depth))
    return ''.join(out)


import pricing
from pages_data import ABOUT, CONTACT, PRIVACY, TERMS, BOOKS, PAYMENTS, PUBLISHER_NAME
import json as _json

def render_doc(lang, key):
    data = {'about': ABOUT, 'contact': CONTACT, 'privacy': PRIVACY, 'terms': TERMS}[key][lang]
    depth = 1 if lang == 'en' else 2
    u = up(depth)
    other = ('../ar/%s/index.html' % key) if lang == 'en' else ('../../%s/index.html' % key)
    canonical = ('%s/index.html' % key) if lang == 'en' else ('ar/%s/index.html' % key)
    out = [head(lang, depth, '%s | Hassan Labib Digital Services' % data['title'], data['meta'], canonical, other_override=other)]
    hb = []
    if 'lead' in data:
        hb.append(f'<p class="lead" style="max-width:70ch;margin-bottom:8px">{data["lead"]}</p>')
    if 'updated' in data:
        hb.append(f'<p class="note" style="margin-bottom:8px">{data["updated"]}</p>')
    body = []

    if key == 'about':
        facts = ''.join(f'<div class="fact"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in data['facts'])
        body.append('<div class="split" style="margin-top:26px"><div>')
        for h, p in data['sections']:
            body.append(f'<h2 style="font-size:clamp(20px,2.2vw,26px);margin:26px 0 8px">{h}</h2><p class="lead">{p}</p>')
        body.append('</div><div><div class="facts" style="margin-top:0"><h3 style="font-size:18px;margin-bottom:6px">At a glance</h3><dl>%s</dl></div>'
                    '<div class="cta-band" style="margin-top:22px;padding:22px"><p style="font-weight:700;margin-bottom:12px">%s</p>'
                    '<a class="btn btn--gold btn--block" href="%squote/index.html">%s</a></div></div></div>'
                    % (facts, ('Ready when you are' if lang == 'en' else 'مستعدين لما تحب'), u, T[lang]['cta']))
    elif key == 'contact':
        cards = ''.join(f'<article class="card card--flat card--mini" style="margin-bottom:14px"><h3 style="font-size:18px">{h}</h3><p>{p}</p></article>'
                        for h, p in data['blocks'])
        pay = PAYMENTS[lang]
        conf = ''.join(f'<li><strong>{n}</strong> <span class="muted">— {d}</span></li>' for n, d in pay['confirmed'])
        req = ''.join(f'<li><strong>{n}</strong> <span class="muted">— {d}</span></li>' for n, d in pay['onrequest'])
        body.append(f'''<div class="split" style="margin-top:26px">
  <div>{cards}
    <div class="cta-band" style="padding:24px">
      <p style="font-weight:700;margin-bottom:12px">{'Start with a quote' if lang=='en' else 'ابدأ بعرض سعر'}</p>
      <a class="btn btn--gold btn--block" href="{u}quote/index.html">{T[lang]['cta']}</a>
      <a class="btn btn--wa btn--block" style="margin-top:10px" href="{wa(lang)}" rel="noopener">{T[lang]['wa']}</a>
    </div>
  </div>
  <div>
    <div class="facts" style="margin-top:0"><h3 style="font-size:18px;margin-bottom:6px">{pay['title']}</h3>
      <p class="note" style="margin-bottom:10px">{pay['lead']}</p>
      <dl><div class="fact"><dt>{'Methods we can discuss' if lang=='en' else 'طرق ممكن نتكلم فيها'}</dt><dd><ul class="card__list" style="gap:8px">{conf}</ul></dd></div>
      <div class="fact"><dt>{'By arrangement' if lang=='en' else 'بالتنسيق'}</dt><dd><ul class="card__list card__list--x" style="gap:8px">{req}</ul></dd></div>
      </dl>
      <p class="note" style="margin-top:12px">{pay['note']}</p>
    </div>
  </div></div>''')
    else:
        secs = ''.join(f'<h2 style="font-size:clamp(19px,2vw,24px);margin:24px 0 8px">{h}</h2><p class="lead">{p}</p>' for h, p in data['sections'])
        body.append(f'<div style="max-width:80ch;margin-top:20px">{secs}</div>')
    out.append(f'<section class="page-head"><div class="wrap"><h1>{data["title"]}</h1>{"".join(hb)}</div></section>'
               f'<section class="section"><div class="wrap">{"".join(body)}</div></section>')
    out.append(foot(lang, depth))
    return ''.join(out)

CAT_MAP = {'color': 'coloring', 'tota-color': 'coloring', 'stories': 'stories', 'tota-story': 'series', 'work': 'educational'}

COVER_DIR = os.path.join(ROOT, 'books', 'covers')
COVER_EXTS = ('.webp', '.jpg', '.jpeg', '.png')


def payhip_id(url):
    return (url or '').rstrip('/').split('/')[-1]


def cover_file(url):
    """Cover is found by Payhip id, one file per book, never by category."""
    pid = payhip_id(url)
    for ext in COVER_EXTS:
        if pid and os.path.isfile(os.path.join(COVER_DIR, pid + ext)):
            return pid + ext
    return None


def validate_covers(items):
    """Fail the build rather than render a broken or mismatched cover."""
    if not os.path.isdir(COVER_DIR):
        return 0
    ids = {payhip_id(i.get('url', '')) for i in items}
    problems = []
    found = 0
    for name in sorted(os.listdir(COVER_DIR)):
        path = os.path.join(COVER_DIR, name)
        if os.path.isdir(path) or name.startswith('.'):
            continue
        stem, ext = os.path.splitext(name)
        if ext.lower() not in COVER_EXTS:
            problems.append('%s: extension not allowed (%s)' % (name, ', '.join(COVER_EXTS)))
        elif os.path.getsize(path) == 0:
            problems.append('%s: empty file' % name)
        elif stem not in ids:
            problems.append('%s: no catalogue entry with Payhip id %s' % (name, stem))
        else:
            found += 1
    # Covers are all-or-nothing: once any cover exists, every book in the
    # catalogue must have one. A missing file means it did not arrive, not that
    # the page should quietly fall back to text.
    missing = [payhip_id(i.get('url', '')) for i in items if not cover_file(i.get('url', ''))]
    if missing:
        problems.append('no cover file for: ' + ', '.join(missing))
    if problems:
        raise SystemExit('cover check failed:\n  ' + '\n  '.join(problems))
    return found


def book_card(b, u, lang):
    cover = cover_file(b.get('url', ''))
    img = ''
    if cover:
        img = ('<img src="%sbooks/covers/%s" alt="" loading="lazy" width="720" height="1018" '
               'style="display:block;width:100%%;height:auto;aspect-ratio:720/1018;object-fit:contain;'
               'border-radius:10px;margin-bottom:10px">' % (u, cover))
    foot = 'Buy' if lang == 'en' else 'اشتري'
    return ('<a class="card card--flat card--mini book" href="%s" rel="noopener" target="_blank">%s'
            '<h4 style="font-size:17px;margin-bottom:4px">%s</h4>'
            '<p class="muted" style="font-size:14px">%s</p>'
            '<span class="card__foot">%s \u2192</span></a>'
            % (b["url"], img, b["title"], b.get("subtitle", ""), foot))



def render_books(lang):
    data = BOOKS[lang]
    depth = 1 if lang == 'en' else 2
    u = up(depth)
    other = ('../ar/books/index.html') if lang == 'en' else ('../../books/index.html')
    canonical = 'books/index.html' if lang == 'en' else 'ar/books/index.html'
    try:
        items = _json.load(open(os.path.join(ROOT, 'books', 'catalog.json'), encoding='utf-8'))
    except Exception:
        items = []
    by_cat = {}
    for it in items:
        c = CAT_MAP.get(it.get('category', ''), 'educational')
        by_cat.setdefault(c, []).append(it)
    out = [head(lang, depth, '%s | Hassan Labib Digital Services' % data['title'], data['meta'], canonical, other_override=other)]
    pub_label = PUBLISHER_NAME or ('Our publishing' if lang == 'en' else 'النشر')
    secs = []
    for slug, title, desc in data['categories']:
        books = by_cat.get(slug, [])
        if books:
            cards = ''.join(book_card(b, u, lang) for b in books)
            grid = f'<div class="grid grid--3" style="margin-top:14px">{cards}</div>'
        else:
            grid = f'<p class="note" style="margin-top:10px">{data["empty"]}</p>'
        secs.append(f'<section class="section section--tight" id="{slug}"><div class="wrap">'
                    f'<h2 style="font-size:clamp(20px,2.2vw,26px)">{title}</h2>'
                    f'<p class="lead" style="max-width:70ch">{desc}</p>{grid}</div></section>')
    cta_h = 'Need something custom?' if lang == 'en' else 'محتاج حاجة مخصوصة؟'
    cta_p = ('We write and publish custom children stories and activity books for schools, nurseries and brands.'
             if lang == 'en' else 'بنكتب وننشر قصص أطفال وكتب أنشطة مخصوصة للمدارس والحضانات والبراندات.')
    out.append(f'''<section class="page-head"><div class="wrap">
  <p class="eyebrow">{pub_label}</p>
  <h1>{data['title']}</h1>
  <p class="lead">{data['lead']}</p>
  <p class="note" style="margin-top:14px">{data['note']}</p>
</div></section>{"".join(secs)}
<section class="section section--tight"><div class="wrap"><div class="cta-band">
  <h2>{cta_h}</h2>
  <p>{cta_p}</p>
  <div class="cta-band__actions"><a class="btn btn--gold" href="{u}quote/index.html">{T[lang]['cta']}</a>
  <a class="btn btn--wa" href="{wa(lang)}" rel="noopener">{T[lang]['wa']}</a></div>
</div></div></section>''')
    out.append(foot(lang, depth))
    return ''.join(out)


SUPPORT = {
 'en': {
  'title': 'Order tracking & support',
  'meta': 'How to follow up on a project in progress: what you should have from us in writing, how to reach the studio, and where the tracking screen stands.',
  'h1': 'Order tracking & support',
  'lead': 'If you have a project running with us, this page tells you how to check on it and what you should already have in writing.',
  'cards': [
    ('Follow up on WhatsApp',
     'Message the business line on 01222462332 with your name and the project name. We answer with the current status, what is waiting on our side and the next date.'),
    ('What you should have from us',
     'A written scope and one price for the job, the delivery date, and at handover the files or the links. If any of those is missing, ask for it before work continues.'),
    ('Order tracking screen',
     'We built a tracking screen for the shop. It is a demonstration of the interface only: it does not look up real orders, and it will be connected when the order system goes live. Until then, WhatsApp is the way to check on an order.'),
    ('Payments',
     'A 20% deposit starts the work and the rest is due at delivery. The full terms for your project are agreed in writing before anything starts.'),
  ],
  'wa_label': 'Message the studio on WhatsApp',
  'wa_text': 'Hello, I would like an update on my project.',
 },
 'ar': {
  'title': 'متابعة الطلب والدعم',
  'meta': 'إزاي تتابع شغل شغال معانا: إيه اللي المفروض يكون معاك مكتوب، وإزاي توصلنا، والوضع الحالي لشاشة تتبع الطلبات.',
  'h1': 'متابعة الطلب والدعم',
  'lead': 'لو فيه شغل شغال معانا، الصفحة دي بتقولك تتابعه إزاي وإيه اللي المفروض يكون معاك مكتوب.',
  'cards': [
    ('المتابعة على واتساب',
     'ابعت على خط الأعمال ٠١٢٢٢٤٦٢٣٣٢ باسمك واسم المشروع. بنرد عليك بالوضع الحالي وإيه اللي مستني عندنا والمعاد الجاي.'),
    ('المفروض يكون معاك إيه',
     'نطاق مكتوب وسعر واحد للشغل، ومعاد التسليم، وعند التسليم الملفات أو اللينكات. لو أي حاجة منهم ناقصة، اطلبها قبل ما الشغل يكمل.'),
    ('شاشة تتبع الطلبات',
     'عملنا شاشة تتبع للمتجر. دي عرض للواجهة بس: مش بتجيب طلبات حقيقية، وهتتوصل لما نظام الطلبات يشتغل. لحد ساعتها واتساب هو طريقة متابعة الطلب.'),
    ('الدفع',
     '٢٠٪ مقدم بتبدأ الشغل والباقي عند التسليم. والشروط الكاملة لمشروعك بتتفق عليها مكتوبة قبل ما نبدأ.'),
  ],
  'wa_label': 'ابعت للاستوديو على واتساب',
  'wa_text': 'السلام عليكم، عايز أعرف آخر تطورات المشروع.',
 },
}

def render_support(lang):
    c = SUPPORT[lang]
    depth = 1 if lang == 'en' else 2
    u = up(depth)
    other = '../ar/support/index.html' if lang == 'en' else '../../support/index.html'
    canonical = 'support/index.html' if lang == 'en' else 'ar/support/index.html'
    import urllib.parse as _up
    walink = 'https://wa.me/201222462332?text=' + _up.quote(c['wa_text'])
    cards = ''.join(f'<article class="card card--flat" style="margin-bottom:14px"><h2 style="font-size:19px;margin-bottom:8px">{h}</h2>'
                    f'<p class="muted" style="font-size:15px">{p}</p></article>' for h, p in c['cards'])
    out = [head(lang, depth, '%s | Hassan Labib Digital Services' % c['title'], c['meta'], canonical, other_override=other)]
    out.append(f'''<section class="page-head"><div class="wrap"><h1>{c['h1']}</h1>
  <p class="lead" style="max-width:70ch">{c['lead']}</p></div></section>
<section class="section"><div class="wrap split">
  <div>{cards}</div>
  <aside class="card card--flat" style="padding:clamp(20px,2.4vw,28px);align-self:start">
    <h3 style="font-size:18px;margin-bottom:10px">{T[lang]['wa']}</h3>
    <p class="muted" style="font-size:14.5px">{T[lang]['brand']} · 01222462332</p>
    <a class="btn btn--wa btn--block" style="margin-top:14px" href="{walink}" rel="noopener">{c['wa_label']}</a>
    <a class="btn btn--ghost btn--block" style="margin-top:10px" href="{u}contact/index.html">{'Contact page' if lang == 'en' else 'صفحة التواصل'}</a>
  </aside></div></section>''')
    out.append(foot(lang, depth))
    return ''.join(out)


GALLERY = {
 'en': {'title': 'Design samples', 'meta': 'Covers, series art and social pieces made in Arabic and English. Samples that show a style, not client work.',
        'h1': 'Design samples',
        'lead': 'Covers, series art and social pieces made in Arabic and English. Everything on this page is a sample made to show a style. None of it was commissioned by a client.',
        'items': [('English sample sheet', 'design-en.svg', 'Covers, thumbnails and social posts laid out in English.'),
                  ('Arabic sample sheet', 'design-ar.svg', 'The same kinds of piece in Arabic, with the layout mirrored for right-to-left reading.')],
        'note': 'Samples, not client work. Brand marks on them are placeholders made for the sample.',
        'back': 'What we do in design and branding'},
 'ar': {'title': 'عينات التصميم', 'meta': 'أغلفة وفنون مسلسلات وشغل سوشيال بالعربي والإنجليزي. عينات بتوضّح الأسلوب، مش شغل عملاء.',
        'h1': 'عينات التصميم',
        'lead': 'أغلفة وفنون مسلسلات وشغل سوشيال بالعربي والإنجليزي. كل حاجة في الصفحة دي عينة معمولة عشان توضّح الأسلوب. مفيش حاجة منها مطلوبة من عميل.',
        'items': [('ورقة عينات إنجليزي', 'design-en.svg', 'أغلفة وصور مصغّرة وبوستات سوشيال بتخطيط إنجليزي.'),
                  ('ورقة عينات عربي', 'design-ar.svg', 'نفس أنواع الشغل بالعربي، والتخطيط مقلوب للقراءة من اليمين للشمال.')],
        'note': 'عينات مش شغل عملاء. العلامات اللي عليها بدائل معمولة للعينة.',
        'back': 'بنعمل إيه في التصميم والهوية'},
}

def render_gallery(lang):
    c = GALLERY[lang]
    depth = 1 if lang == 'en' else 2
    u = up(depth)
    other = '../ar/gallery/index.html' if lang == 'en' else '../../gallery/index.html'
    canonical = 'gallery/index.html' if lang == 'en' else 'ar/gallery/index.html'
    figs = ''.join(f'<figure style="margin:0 0 26px"><img src="{u}{src}" alt="{t}" style="width:100%;height:auto;border-radius:16px;border:1px solid rgba(255,255,255,.08);background:#0b1120">'
                   f'<figcaption style="margin-top:10px;font-size:14px"><strong>{t}</strong> <span class="muted">— {d}</span></figcaption></figure>'
                   for t, src, d in c['items'])
    out = [head(lang, depth, '%s | Hassan Labib Digital Services' % c['title'], c['meta'], canonical, other_override=other)]
    out.append(f'''<section class="page-head"><div class="wrap"><h1>{c['h1']}</h1>
  <p class="lead" style="max-width:70ch">{c['lead']}</p></div></section>
<section class="section"><div class="wrap split">
  <div>{figs}</div>
  <aside class="card card--flat" style="padding:clamp(20px,2.4vw,28px);align-self:start">
    <p class="note" style="margin-bottom:14px">{c['note']}</p>
    <a class="btn btn--ghost btn--block" href="{u}services/design-branding/index.html">{c['back']}</a>
    <a class="btn btn--gold btn--block" style="margin-top:10px" href="{u}quote/index.html">{T[lang]['cta']}</a>
    <a class="btn btn--wa btn--block" style="margin-top:10px" href="{wa(lang)}" rel="noopener">{T[lang]['wa']}</a>
  </aside></div></section>''')
    out.append(foot(lang, depth))
    return ''.join(out)


PROD = 'https://hassanlabibdigital.xyz/'

def render_sitemap():
    pairs = [('', 'ar/')] + [('%s/' % k, 'ar/%s/' % k) for k in ('about','contact','privacy','terms','books','gallery','support','work','quote')] \
            + [('services/%s/' % sl, 'ar/services/%s/' % sl) for sl in SLUGS]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for en, ar in pairs:
        for u, alt in ((en, ar), (ar, en)):
            out.append('  <url>')
            out.append('    <loc>%s%s</loc>' % (PROD, u))
            out.append('    <xhtml:link rel="alternate" hreflang="en" href="%s%s"/>' % (PROD, en))
            out.append('    <xhtml:link rel="alternate" hreflang="ar" href="%s%s"/>' % (PROD, ar))
            out.append('  </url>')
    out.append('</urlset>')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    # Pre-flight: refuse to write anything if a cover file is missing, empty,
    # of the wrong type, or named for a book that is not in the catalogue.
    validate_covers(_json.load(open(os.path.join(ROOT, 'books', 'catalog.json'), encoding='utf-8')))
    write('index.html', render_home('en'))
    write('ar/index.html', render_home('ar'))
    render_all_services()
    write('work/index.html', render_work('en'))
    write('ar/work/index.html', render_work('ar'))
    write('quote/index.html', render_quote('en'))
    write('ar/quote/index.html', render_quote('ar'))
    for key in ('about', 'contact', 'privacy', 'terms'):
        write('%s/index.html' % key, render_doc('en', key))
        write('ar/%s/index.html' % key, render_doc('ar', key))
    write('gallery/index.html', render_gallery('en'))
    write('ar/gallery/index.html', render_gallery('ar'))
    write('support/index.html', render_support('en'))
    write('ar/support/index.html', render_support('ar'))
    write('sitemap.xml', render_sitemap())
    write('books/index.html', render_books('en'))
    write('ar/books/index.html', render_books('ar'))

# ---------------------------------------------------------------- secondary pages
