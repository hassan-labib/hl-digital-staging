# Central place for anything commercial: turnarounds, the deposit rule, and the
# package proposals that are NOT published on the site.
# The site reads TURNAROUND and DEPOSIT_PCT. PACKAGES is for Hassan's review only.

DEPOSIT_PCT = 20          # kept as-is; awaiting Hassan's confirmation
CURRENCY = 'USD'

# Turnarounds shown on the service pages. Keyed by service slug.
TURNAROUND = {
 'ai-video': {
   'en': 'A single short video is delivered the same day. A monthly batch is scheduled in advance. The exact date is agreed in writing before we start.',
   'ar': 'الفيديو القصير الواحد بيتسلّم في نفس اليوم. دفعة الشهر بتتخطط مقدمًا، والميعاد النهائي بنتفق عليه مكتوب قبل ما نبدأ.'},
 'social-media': {
   'en': 'The first month plan is live within five working days of the brief. Each following month is planned before it starts.',
   'ar': 'خطة الشهر الأول بتشتغل خلال ٥ أيام عمل من استلام البريف، وكل شهر بيتخطط قبل ما يبدأ.'},
 'website-development': {
   'en': 'A five-page site usually takes 4 to 7 days from approved structure. Landing pages are faster. The date is agreed in writing first.',
   'ar': 'موقع ٥ صفحات بياخد عادة من ٤ لـ ٧ أيام من اعتماد الهيكل، وصفحات الهبوط أسرع. والميعاد بنتفق عليه مكتوب الأول.'},
 'mobile-app-development': {
   'en': 'A first usable version usually takes 5 to 10 days depending on the number of screens and the data behind it. The date is agreed in writing first.',
   'ar': 'أول نسخة تنفع للاستخدام بتاخد عادة من ٥ لـ ١٠ أيام على حسب عدد الشاشات والبيانات اللي وراها. والميعاد بنتفق عليه مكتوب الأول.'},
 'design-branding': {
   'en': 'A logo usually takes five to seven working days. A full identity with templates takes two to three weeks.',
   'ar': 'اللوجو بياخد عادة من ٥ لـ ٧ أيام عمل. والهوية الكاملة بالقوالب من أسبوعين لتلاتة.'},
 'marketing-automation': {
   'en': 'An audit and the first campaign usually take five to ten working days. A single automation takes one to three weeks.',
   'ar': 'المراجعة والحملة الأولى بتاخد عادة من ٥ لـ ١٠ أيام عمل. والأتمتة الواحدة من أسبوع لتلاتة.'},
}

# NOT FOR PUBLICATION. Proposal for Hassan to review, with the reasoning.
# Each entry: service, tier name, what is included, proposed price, and the
# delivery cost behind it so he can judge the margin.
PACKAGES = {
 'ai-video': [
  {'tier': 'Starter', 'price': 120, 'includes': '3 short videos a month, script and edit, one language, one round of changes',
   'cost': 'roughly 2.5 hours of generation, edit and subtitles per video; about 8 hours a month', 'note': 'same-day delivery per video'},
  {'tier': 'Professional', 'price': 320, 'includes': '10 short videos a month, two languages, captions, thumbnail set, two rounds of changes',
   'cost': 'about 20 hours a month', 'note': 'batch planned at the start of the month'},
  {'tier': 'Business', 'price': 700, 'includes': '20 short videos plus one longer piece, both languages, voice, sound, thumbnails, three rounds',
   'cost': 'about 42 hours a month', 'note': 'needs a monthly brief call'},
 ],
 'social-media': [
  {'tier': 'Starter', 'price': 150, 'includes': 'one platform, 8 posts a month, captions in one language, monthly plan',
   'cost': 'about 10 hours a month', 'note': 'client supplies photos'},
  {'tier': 'Professional', 'price': 350, 'includes': 'two platforms, 16 posts a month, Arabic and English, comment replies within a day, monthly report',
   'cost': 'about 22 hours a month', 'note': 'report is a one-page summary, not a dashboard'},
  {'tier': 'Business', 'price': 650, 'includes': 'three platforms, 24 posts, short video cutdowns, community replies, monthly report and a planning call',
   'cost': 'about 40 hours a month', 'note': 'paid ad spend is separate'},
 ],
 'website-development': [
  {'tier': 'Starter', 'price': 250, 'includes': 'one page, Arabic or English, form, WhatsApp button, mobile layout',
   'cost': 'about 12 hours', 'note': '4 to 7 days'},
  {'tier': 'Professional', 'price': 600, 'includes': 'up to 5 pages, both languages, quote form, basic SEO tags, handover with the source',
   'cost': 'about 30 hours', 'note': 'the package that matches most briefs'},
  {'tier': 'Business', 'price': 1200, 'includes': 'up to 10 pages, both languages, blog or catalogue, analytics setup, two months of small changes',
   'cost': 'about 60 hours', 'note': 'hosting and domain are paid by the client'},
 ],
 'mobile-app-development': [
  {'tier': 'Starter', 'price': 700, 'includes': 'installable web app, 3 screens, one language, offline shell',
   'cost': 'about 35 hours', 'note': 'no store listing'},
  {'tier': 'Professional', 'price': 1500, 'includes': 'Android app, up to 8 screens, both languages, store listing prepared',
   'cost': 'about 75 hours', 'note': 'first usable version in 5 to 10 days'},
  {'tier': 'Business', 'price': 3000, 'includes': 'Android app with accounts, data sync and an admin screen, store listing and review support',
   'cost': 'about 150 hours', 'note': 'needs a written spec first'},
 ],
 'design-branding': [
  {'tier': 'Starter', 'price': 90, 'includes': 'logo, two concepts, two rounds, files in PNG, SVG and PDF',
   'cost': 'about 5 hours', 'note': '5 to 7 working days'},
  {'tier': 'Professional', 'price': 260, 'includes': 'logo, colour and type system, social templates, one page brand sheet',
   'cost': 'about 14 hours', 'note': 'Arabic and English lockups'},
  {'tier': 'Business', 'price': 550, 'includes': 'full identity, templates for social and print, stationery, a short usage guide',
   'cost': 'about 30 hours', 'note': 'two to three weeks'},
 ],
 'marketing-automation': [
  {'tier': 'Starter', 'price': 120, 'includes': 'campaign audit, one page of findings, a written plan',
   'cost': 'about 6 hours', 'note': '5 to 10 working days'},
  {'tier': 'Professional', 'price': 350, 'includes': 'audit, ad creative set, targeting setup, one automation for replies or order updates',
   'cost': 'about 18 hours', 'note': 'ad spend is separate and paid by the client'},
  {'tier': 'Business', 'price': 800, 'includes': 'audit, two campaigns, three automations, a monthly report',
   'cost': 'about 40 hours', 'note': 'needs access to the ad account'},
 ],
}
