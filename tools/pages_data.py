# -*- coding: utf-8 -*-
"""Content for the secondary pages (about, contact, privacy, terms, books)."""

PUBLISHER_NAME = ''   # left empty until Hassan approves a name; the page falls back to a neutral label

PAYMENTS = {
 'en': {
  'title': 'Payment methods',
  'lead': 'These are the methods we can discuss for a project. None of them is confirmed here as an active receiving account: the exact method and the account details are agreed with you in writing once the scope and the price are settled.',
  'confirmed': [('PayPal', 'Card or PayPal balance'), ('Vodafone Cash', 'Egypt, EGP'),
                ('InstaPay', 'Egypt, EGP'), ('Local bank transfer', 'Egypt, EGP')],
  'onrequest': [('International transfer', 'SWIFT, fees apply'), ('Western Union', 'Cash pickup, subject to country')],
  'note': 'Availability of each method depends on your country and on the provider\'s current terms. We confirm the exact method and the deposit with you before work starts.',
 },
 'ar': {
  'title': 'وسائل الدفع',
  'lead': 'دي الطرق اللي ممكن نتكلم فيها لمشروع. ومفيش طريقة منها مؤكدة هنا كحساب مفعّل لاستقبال فلوس: الوسيلة والحساب بنتفق عليهم مكتوب بعد ما نحدد الشغل والسعر.',
  'confirmed': [('باي بال', 'كارت أو رصيد باي بال'), ('فودافون كاش', 'مصر، بالجنيه'),
                ('إنستا باي', 'مصر، بالجنيه'), ('تحويل بنكي محلي', 'مصر، بالجنيه')],
  'onrequest': [('تحويل دولي', 'SWIFT، عليه رسوم'), ('ويسترن يونيون', 'استلام كاش، حسب البلد')],
  'note': 'توفّر كل وسيلة بيتوقف على بلدك وشروط المزوّد في وقتها. وبنأكد الوسيلة والمقدم معاك قبل ما الشغل يبدأ.',
 },
}

ABOUT = {
 'en': {'title': 'About the studio', 'meta': 'A small digital studio in Cairo producing video, design, websites and marketing for brands that want to be taken seriously.',
  'sections': [
   ['Who we are', 'Hassan Labib Digital Services is a small digital studio based in Cairo, working with clients in Egypt, the Gulf, Europe and the US. We combine AI-assisted production with hands-on craft: the tools make the first version fast, and a person decides what is actually good enough to ship.'],
   ['What we do', 'Six services, in the order we usually get asked for them: video and visual content, graphic design and branding, social media management, websites, mobile apps, and digital marketing with automation. Video and social media are the two we do most.'],
   ['How we work', 'Every project starts with a written scope: what is included, what is not, how many revision rounds, the price, and the delivery date. Work begins after a 20% deposit, and the rest is due before handover. You talk to the person doing the work, not to an account manager.'],
   ['What we do not do', 'We do not publish invented case studies, client logos we have no permission to use, or numbers we cannot show you. Our portfolio labels each item as our own project, sample work or a demo build.'],
   ['Where we are', 'Cairo, Egypt. Everything is delivered remotely, in English and Arabic. Working hours are 10:00 to 19:00 Cairo time, every day.'],
  ],
  'facts': [['Based in', 'Cairo, Egypt'], ['Working languages', 'English and Arabic'], ['Delivery', 'Remote, worldwide'], ['Hours', '10:00-19:00 Cairo time, daily']],
 },
 'ar': {'title': 'عن الاستوديو', 'meta': 'استوديو رقمي صغير في القاهرة بيعمل فيديو وتصميم ومواقع وتسويق لعلامات عايزة تبان جدية.',
  'sections': [
   ['احنا مين', 'حسن لبيب للخدمات الرقمية استوديو رقمي صغير في القاهرة، بنشتغل مع عملاء في مصر والخليج وأوروبا وأمريكا. بنجمع بين الإنتاج بالذكاء الاصطناعي والصنعة بالإيد: الأدوات بتعمل النسخة الأولى بسرعة، والقرار في إيه اللي يستاهل يتسلّم قرار بني آدم.'],
   ['بنعمل إيه', 'ست خدمات، بالترتيب اللي بيتطلب مننا أكتر: إنتاج الفيديو والمحتوى المرئي، التصميم الجرافيكي والهوية، إدارة السوشيال ميديا، المواقع، تطبيقات الموبايل، والتسويق الرقمي مع الأتمتة. والفيديو والسوشيال هما الأكتر شغل عندنا.'],
   ['بنشتغل إزاي', 'كل مشروع بيبدأ بنطاق مكتوب: إيه اللي شامل، وإيه اللي مش شامل، وكام جولة تعديل، والسعر، وميعاد التسليم. والشغل بيبدأ بعد ٢٠٪ مقدم، والباقي قبل التسليم. وبتتكلم مع اللي بيعمل الشغل نفسه، مش مع وسيط.'],
   ['اللي مش بنعمله', 'مش بننشر قصص نجاح مخترعة، ولا لوجوهات عملاء مش من حقنا، ولا أرقام مش قادرين نوريهالك. وكل عنصر في معرض أعمالنا مكتوب جنبه: مشروعنا، ولا عينة، ولا نموذج تجريبي.'],
   ['احنا فين', 'القاهرة، مصر. وكل الشغل بيتسلّم عن بُعد، بالعربي والإنجليزي. ومواعيد العمل من ١٠ الصبح لـ ٧ بالليل بتوقيت القاهرة، كل يوم.'],
  ],
  'facts': [['المقر', 'القاهرة، مصر'], ['لغات العمل', 'العربي والإنجليزي'], ['التسليم', 'عن بُعد لكل العالم'], ['المواعيد', '١٠ص - ٧م بتوقيت القاهرة، يوميًا']],
 },
}

CONTACT = {
 'en': {'title': 'Contact us', 'meta': 'Message the studio on WhatsApp, send the quote form, or check the working hours. Payment methods listed.',
  'lead': 'Tell us what you need. The fastest route is WhatsApp; the quote form is better if the brief is long.',
  'blocks': [
   ['WhatsApp', 'The business line is 01222462332 (international: +20 122 246 2332). The button opens the chat with a first message already written, in the language of this page. The greeting you get back is set up in WhatsApp Business.'],
   ['Quote form', 'Send the service, your budget and the deadline. You get a written plan and a price for that job, not a rate card.'],
   ['Hours', 'Every day, 10:00 to 19:00 Cairo time (GMT+2). Messages that arrive later are answered the next morning.'],
   ['Social', 'The channels linked in the footer are the studio\'s own accounts. They are the only social accounts we run under this name.'],
  ]},
 'ar': {'title': 'تواصل معنا', 'meta': 'كلمنا على واتساب أو ابعت فورم عرض السعر، وشوف مواعيد العمل ووسائل الدفع.',
  'lead': 'قولنا محتاج إيه. أسرع طريق واتساب، والفورم أحسن لو البريف طويل.',
  'blocks': [
   ['واتساب', 'رقم الأعمال ٠١٢٢٢٤٦٢٣٣٢ (الدولي: +20 122 246 2332). الزر بيفتح المحادثة برسالة أولى مكتوبة، بلغة الصفحة دي. والرد الترحيبي اللي بتاخده متظبط جوه واتساب بزنس.'],
   ['فورم عرض السعر', 'ابعت الخدمة وميزانيتك والميعاد. وبتاخد خطة مكتوبة وسعر للشغل ده، مش لستة أسعار.'],
   ['المواعيد', 'كل يوم من ١٠ الصبح لـ ٧ بالليل بتوقيت القاهرة (GMT+2). وأي رسالة بتيجي بعد كده بنرد عليها الصبح.'],
   ['السوشيال', 'الحسابات اللي في آخر الصفحة هي حسابات الاستوديو نفسه، وهي الحسابات الوحيدة اللي بنشغّلها بالاسم ده.'],
  ]},
}

PRIVACY = {
 'en': {'title': 'Privacy policy', 'meta': 'What this website collects, why, and what it does not do.',
  'updated': 'Last updated: 19 December 2026',
  'sections': [
   ['What we collect', 'Only what you type into the quote form: your name, email, phone number, the service you want, your budget range, the date you need it and your description of the project. We do not use tracking pixels, advertising cookies or third-party analytics on this site.'],
   ['Why we hold it', 'To answer your request, quote the work and, if you become a client, to deliver the project. We do not sell or rent it to anyone.'],
   ['How long', 'Enquiries that do not become projects are deleted within 12 months. Project records are kept as long as the tax and accounting rules require.'],
   ['Where it lives', 'The site is a static site hosted on GitHub Pages, which keeps standard server logs including IP addresses. Form submissions are delivered to the studio\'s own mailbox. WhatsApp messages go through WhatsApp under its own privacy terms.'],
   ['Cookies and local storage', 'No cookies are set by this site. The browser stores your language choice locally so the site opens in the same language next time.'],
   ['Your rights', 'Write to us and ask what we hold about you, or ask us to delete it. We answer within 30 days.'],
   ['Children', 'This site is not directed at children and we do not knowingly collect their data.'],
  ]},
 'ar': {'title': 'سياسة الخصوصية', 'meta': 'الموقع بيجمع إيه، وليه، وإيه اللي مش بيعمله.',
  'updated': 'آخر تحديث: ١٩ ديسمبر ٢٠٢٦',
  'sections': [
   ['بنجمع إيه', 'بس اللي بتكتبه في فورم عرض السعر: اسمك وإيميلك ورقمك والخدمة اللي عايزها وميزانيتك والميعاد ووصف المشروع. مفيش بيكسلات تتبع ولا كوكيز إعلانات ولا تحليلات من طرف تالت على الموقع ده.'],
   ['بنجمعه ليه', 'عشان نرد على طلبك ونسعّر الشغل، ولو بقيت عميل، عشان نسلّم المشروع. ومش بنبيع بياناتك ولا بنأجّرها لحد.'],
   ['بنحفظه قد إيه', 'الاستفسارات اللي ما بتبقاش مشاريع بتتمسح خلال ١٢ شهر. وسجلات المشاريع بتتحفظ بالمدة اللي بتطلبها قواعد الضرايب والمحاسبة.'],
   ['بيتحفظ فين', 'الموقع موقع ثابت مستضاف على GitHub Pages، وده بيحتفظ بسجلات سيرفر عادية فيها عناوين IP. وطلبات الفورم بتوصل لبريد الاستوديو نفسه. ورسايل واتساب بتمر على واتساب بشروطه الخاصة.'],
   ['الكوكيز والتخزين المحلي', 'الموقع مش بيحط كوكيز. المتصفح بيحفظ اختيار اللغة عندك محليًا عشان الموقع يفتح بنفس اللغة المرة الجاية.'],
   ['حقوقك', 'ابعتلنا واطلب تعرف إيه اللي محفوظ عنك، أو اطلب مسحه. وبنرد خلال ٣٠ يوم.'],
   ['الأطفال', 'الموقع مش موجّه للأطفال ومش بنجمع بياناتهم عن قصد.'],
  ]},
}

TERMS = {
 'en': {'title': 'Terms of service', 'meta': 'How we quote, invoice, revise and deliver work.',
  'updated': 'Last updated: 19 December 2026',
  'sections': [
   ['Quotes', 'Every quote is written and tied to a scope: what is included, what is not, the number of revision rounds and the delivery date. A quote is valid for the period stated in it.'],
   ['Payment', '20% deposit to start; the balance before handover. Payment methods are listed on the contact page, and the exact method is confirmed in writing before work starts.'],
   ['Revisions', 'Video, design and cartoon work includes two rounds. Websites and apps include three. Anything beyond the agreed rounds is quoted and approved before it is done.'],
   ['Delivery', 'We agree the date in writing before work starts. Delivery is by download link or on your own hosting, depending on the service. Source files are handed over with the final files.'],
   ['Ownership', 'You own the delivered work once the final payment clears. We keep the right to show the work in our portfolio unless you ask us in writing not to.'],
   ['Cancellation and refunds', 'If you cancel before work starts, the deposit is returned minus any work already done and any third-party costs already paid. After work starts, cancellation and refunds are agreed in writing per project.'],
   ['What we need from you', 'The content, the approvals and the feedback in reasonable time. A project can slip if approvals are late, and we will say so rather than absorb it silently.'],
   ['What we do not promise', 'We do not guarantee sales, follower counts, ad results or search rankings. We do commit to the work, the reporting and a stop rule for spend that is not performing.'],
   ['Law', 'These terms are governed by the law of the Arab Republic of Egypt.'],
  ]},
 'ar': {'title': 'الشروط والأحكام', 'meta': 'بنحسب السعر وبنفوتر ونعدّل ونسلّم إزاي.',
  'updated': 'آخر تحديث: ١٩ ديسمبر ٢٠٢٦',
  'sections': [
   ['عروض السعر', 'كل عرض سعر مكتوب ومرتبط بنطاق: إيه اللي شامل وإيه اللي مش شامل وعدد جولات التعديل وميعاد التسليم. والعرض ساري للمدة المكتوبة فيه.'],
   ['الدفع', '٢٠٪ مقدم للبدء، والباقي قبل التسليم. ووسائل الدفع موجودة في صفحة التواصل، والوسيلة النهائية بتتأكد مكتوبة قبل ما الشغل يبدأ.'],
   ['التعديلات', 'الفيديو والتصميم والكرتون: جولتين. المواقع والتطبيقات: ٣ جولات. وأي زيادة عن المتفق بنسعّرها وبتتوافق عليها قبل التنفيذ.'],
   ['التسليم', 'بنحدد الميعاد مكتوب قبل ما الشغل يبدأ. والتسليم بلينك تحميل أو على استضافتك، على حسب الخدمة. وملفات المصدر بتتسلّم مع الملفات النهائية.'],
   ['الملكية', 'الشغل بيبقى ملكك بعد ما آخر دفعة تتسدد. وبنحتفظ بحق إننا نعرض الشغل في معرض أعمالنا إلا لو طلبت مننا مكتوب إننا ما نعرضهوش.'],
   ['الإلغاء والاسترداد', 'لو ألغيت قبل بدء الشغل، المقدم بيرجع بعد خصم أي شغل اتعمل وأي تكاليف طرف تالت اتدفعت. وبعد بدء الشغل، الإلغاء والاسترداد بيتفقوا مكتوب لكل مشروع.'],
   ['اللي محتاجينه منك', 'المحتوى والموافقات والملاحظات في وقت معقول. والمشروع ممكن يتأخر لو الموافقات اتأخرت، وهنقولك كده بدل ما نستحملها في السكوت.'],
   ['اللي مش بنضمنه', 'مش بنضمن مبيعات ولا عدد متابعين ولا نتائج إعلانات ولا ترتيب في البحث. بنلتزم بالشغل والتقارير وقاعدة إيقاف الصرف اللي مش بينجح.'],
   ['القانون', 'الشروط دي محكومة بقانون جمهورية مصر العربية.'],
  ]},
}

BOOKS = {
 'en': {'title': 'Digital publishing', 'meta': 'Colouring books, children\'s stories, activity books and educational titles published in Arabic and English.',
  'lead': 'We publish our own digital books: colouring books, children\'s stories, activity and educational titles. Each one is sold through a digital store, and the store link is the purchase link.',
  'categories': [
    ['coloring', 'Colouring books', 'Big, clear drawings for young children, printed or on a tablet.'],
    ['stories', 'Children\'s stories', 'Short stories with a value at the centre, in clear Arabic.'],
    ['activity', 'Activity books', 'Puzzles, tracing and practice pages.'],
    ['educational', 'Educational and practical guides', 'Short, practical guides on work, study and productivity.'],
    ['islamic', 'Islamic titles', 'Adhkar and values, kept simple for young readers.'],
    ['series', 'Character series and original stories', 'Recurring characters and original story worlds.'],
  ],
  'empty': 'No release yet. New titles are added here as they publish.',
  'soon': 'The store link is added the moment a title is published, so this page never points at a book that is not there.',
  'note': 'All titles are sold through digital publishing platforms. No account or card details are collected on this site.'},
 'ar': {'title': 'النشر الرقمي', 'meta': 'كتب تلوين وقصص أطفال وكتب أنشطة وكتب تعليمية بالعربي والإنجليزي.',
  'lead': 'بننشر كتبنا الرقمية: كتب تلوين وقصص أطفال وكتب أنشطة وكتب تعليمية. كل كتاب بيتباع من خلال متجر رقمي، ولينك المتجر هو لينك الشراء.',
  'categories': [
    ['coloring', 'كتب التلوين', 'رسومات كبيرة وواضحة للأطفال الصغار، للطبع أو على التابلت.'],
    ['stories', 'قصص الأطفال', 'قصص قصيرة محورها قيمة، بعربي واضح.'],
    ['activity', 'كتب الأنشطة', 'ألعاب وتدريبات وتتبع خطوط.'],
    ['educational', 'كتب تعليمية وعملية', 'أدلة قصيرة وعملية عن الشغل والمذاكرة والإنتاجية.'],
    ['islamic', 'إصدارات إسلامية', 'أذكار وقيم بشكل مبسّط للصغار.'],
    ['series', 'سلاسل الشخصيات والقصص الأصلية', 'شخصيات متكررة وعوالم قصص أصلية.'],
  ],
  'empty': 'مفيش إصدار لسه. الكتب الجديدة بتتضاف هنا أول ما تنشر.',
  'soon': 'لينك المتجر بيتضاف لحظة نشر الكتاب، فالصفحة دي ما بتشاورش على كتاب مش موجود.',
  'note': 'كل الإصدارات بتتباع من خلال منصات نشر رقمي. والموقع ده مش بيجمع حسابات ولا بيانات كروت.'},
}
