#!/usr/bin/env python3
"""Build ar.html (Arabic, right to left) from index.html.

Run after any change to index.html:  python3 tools/build-ar.py
Every English string is replaced by an exact match. If a string in index.html
changes, the script stops and names the pair that no longer matches, so the
Arabic page never silently keeps English text.
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / 'index.html').read_text(encoding='utf-8')
s = src

def rep(old, new, count=1):
    """Replace old with new; old must occur exactly `count` times (0 = at least once)."""
    global s
    n = s.count(old)
    if (count and n != count) or n == 0:
        sys.exit(f'build-ar: expected {count or ">=1"} of {old[:80]!r}, found {n}')
    s = s.replace(old, new)

def block(start, end, new):
    """Replace the text from `start` up to and including `end` (first match)."""
    global s
    i = s.find(start)
    j = s.find(end, i)
    if i < 0 or j < 0:
        sys.exit(f'build-ar: block not found {start[:60]!r}')
    s = s[:i] + new + s[j + len(end):]

# ---------------------------------------------------------------- head
rep('<html lang="en" dir="ltr">', '<html lang="ar" dir="rtl">')
rep('<title>Chicco Libya | Official Chicco website for Libya (concept)</title>',
    '<title>شيكو ليبيا | الموقع الرسمي لشيكو في ليبيا (نسخة تجريبية)</title>')
rep('content="Concept homepage for Chicco in Libya: genuine baby products, WhatsApp reservations and branches in Tripoli and Benghazi."',
    'content="نسخة تجريبية من موقع شيكو في ليبيا: منتجات أطفال أصلية، حجز عبر واتساب، وفروع في طرابلس وبنغازي."')
rep('<link href="https://fonts.googleapis.com/css2?family=Almarai:wght@700&display=swap&text=%D9%84%D9%8A%D8%A8%D9%8A%D8%A7%D8%B9%D8%B1%D8%A8%D9%8A" rel="stylesheet">',
    '<link href="https://fonts.googleapis.com/css2?family=Almarai:wght@400;700;800&display=swap" rel="stylesheet">')
for t in ['Seety 2 Trio', 'Next2Me<sup>®</sup> Magic Evo', 'Seat105 i-Size']:
    rep(f'<h2>{t}</h2>', f'<h2 lang="en">{t}</h2>')

# ---------------------------------------------------------------- header
rep('<div class="concept">Concept preview for Chicco Libya. Not yet live.</div>',
    '<div class="concept">نسخة تجريبية من موقع شيكو ليبيا، لم يُطلق بعد.</div>')
rep('alt="Chicco Libya home"', 'alt="شيكو ليبيا، الصفحة الرئيسية"')
rep('<span class="loc" aria-hidden="true"><span>Libya</span><span lang="ar">ليبيا</span></span>',
    '<span class="loc" aria-hidden="true"><span>ليبيا</span><span lang="en">Libya</span></span>')
rep('aria-label="Main"', 'aria-label="القائمة الرئيسية"')
rep('<a href="#categories">Shop<svg', '<a href="#categories">تسوّق<svg')
rep('<a href="#ages">Shop by age<svg', '<a href="#ages">حسب العمر<svg')
rep('<a href="#help-carseat">Car seat fitting<svg', '<a href="#help-carseat">تركيب مقعد السيارة<svg')
rep('<a href="#support">Warranty &amp; parts<svg', '<a href="#support">الضمان وقطع الغيار<svg')
rep('<a href="#branches">Branches<svg', '<a href="#branches">الفروع<svg')
rep('<label class="sr" for="q2">Search products</label>', '<label class="sr" for="q2">ابحث عن منتج</label>')
rep('placeholder="Search products"', 'placeholder="ابحث عن منتج"')
rep('<button type="submit" aria-label="Search">', '<button type="submit" aria-label="بحث">', 2)
rep('aria-label="Search products" aria-expanded="false"', 'aria-label="ابحث عن منتج" aria-expanded="false"')
rep('aria-label="Find a branch"', 'aria-label="ابحث عن فرع"')
rep('<a class="lang" href="ar.html" lang="ar" hreflang="ar">عربي</a>',
    '<a class="lang" href="index.html" lang="en" hreflang="en">English</a>')
rep('aria-label="Open menu" aria-expanded="false"', 'aria-label="فتح القائمة" aria-expanded="false"')
rep('<label class="sr" for="q">Search products</label>', '<label class="sr" for="q">ابحث عن منتج</label>')
rep('placeholder="Search strollers, car seats…"', 'placeholder="ابحث: عربات، مقاعد سيارة…"')

# ---------------------------------------------------------------- hero
rep('aria-label="Highlights"', 'aria-label="أبرز المنتجات"')
for k in range(1, 5):
    rep(f'aria-label="{k} of 4"', f'aria-label="{k} من 4"')
rep('alt="Parents out for a walk with the Chicco Seety 2 stroller"', 'alt="أب وأم في نزهة مع عربة شيكو Seety 2"')
rep('<span class="label">Travel system</span>', '<span class="label">نظام تنقّل متكامل</span>')
rep('<p>Stroller, carrycot and car seat in one system, from the first ride home.</p>',
    '<p>عربة وسرير محمول ومقعد سيارة في نظام واحد، منذ رحلته الأولى إلى البيت.</p>')
rep('>Discover</button>', '>اكتشف</button>', 3)
rep("data-wa=\"Hello, I'd like to reserve the Chicco Seety 2 Trio. Which branch has it?\">Reserve on WhatsApp</a>",
    'data-wa="السلام عليكم، أودّ حجز Seety 2 Trio من شيكو. في أي فرع يتوفر؟">احجز عبر واتساب</a>')
rep('Official distributor · Pay when you collect</p>', 'الموزّع الرسمي · الدفع عند الاستلام</p>', 3)
rep('alt="Father resting beside his baby in a Chicco Next2Me crib"', 'alt="أب يستريح بجانب طفله في سرير شيكو Next2Me"')
rep('<span class="label">Bedside crib</span>', '<span class="label">سرير جانبي</span>')
rep('<p>The bedside crib that attaches to your bed, so night feeds are easier.</p>',
    '<p>سرير يُثبَّت بجانب سريرك، لتصبح رضعات الليل أسهل.</p>')
rep("data-wa=\"Hello, I'd like to reserve the Chicco Next2Me Magic Evo. Which branch has it?\">Reserve on WhatsApp</a>",
    'data-wa="السلام عليكم، أودّ حجز Next2Me Magic Evo من شيكو. في أي فرع يتوفر؟">احجز عبر واتساب</a>')
rep('alt="Parent settling a baby into a Chicco car seat"', 'alt="أحد الوالدين يضع طفلًا في مقعد سيارة شيكو"')
rep('<span class="label">Car seat</span>', '<span class="label">مقعد سيارة</span>')
rep("<p>One seat from 40 to 105 cm. Bring your car and we'll fit it with you.</p>",
    '<p>مقعد واحد لطول طفلك من 40 إلى 105 سم. أحضر سيارتك ونركّبه معك.</p>')
rep("data-wa=\"Hello, I'd like help choosing and fitting a car seat.\">Book a fitting</a>",
    'data-wa="السلام عليكم، أحتاج مساعدة في اختيار وتركيب مقعد سيارة.">احجز موعد تركيب</a>')
rep('Official distributor · Fitting help in every branch</p>', 'الموزّع الرسمي · نساعدك في التركيب بكل فروعنا</p>')
rep('alt="A family playing with Chicco toys at the table"', 'alt="عائلة تلعب بألعاب شيكو على الطاولة"')
rep('<span class="label">Toys</span>', '<span class="label">ألعاب</span>')
rep('<h2>Play that grows with them</h2>', '<h2>ألعاب تكبر مع طفلك</h2>')
rep('<p>Chicco toys designed with educators for every stage, from the first months.</p>',
    '<p>ألعاب شيكو صُمّمت بالتعاون مع مختصين تربويين، لكل مرحلة منذ الأشهر الأولى.</p>')
rep('data-go-cat="Toys">See the toys</button>', 'data-go-cat="Toys">تصفّح الألعاب</button>')
rep("data-wa=\"Hello, I'm looking for a Chicco toy. Can you suggest one for my child's age?\">Ask our team</a>",
    'data-wa="السلام عليكم، أبحث عن لعبة من شيكو. هل يمكنكم اقتراح لعبة تناسب عمر طفلي؟">اسأل فريقنا</a>')
rep('aria-label="Previous slide"', 'aria-label="الشريحة السابقة"')
rep('aria-label="Next slide"', 'aria-label="الشريحة التالية"')
rep('aria-label="Pause slideshow"><svg', 'aria-label="إيقاف العرض"><svg')

# ---------------------------------------------------------------- sections
rep('<h2>Shop by <em>category</em></h2>', '<h2>تسوّق حسب <em>الفئة</em></h2>')
rep('<a class="link head-link" href="#products">See featured products</a>', '<a class="link head-link" href="#products">تصفّح المنتجات المميزة</a>')
rep('<h2>Featured <em>products</em></h2>', '<h2>منتجات <em>مميزة</em></h2>')
rep('<p>Tap a product for details. We confirm price and stock on WhatsApp, and you pay when you collect.</p>',
    '<p>اضغط على أي منتج لتعرف تفاصيله. نؤكد لك السعر والتوفر عبر واتساب، وتدفع عند الاستلام.</p>')
rep('aria-label="Product groups"', 'aria-label="مجموعات المنتجات"')
rep('id="filterClear">Show all</button>', 'id="filterClear">عرض الكل</button>')
rep('<span class="label">Italian baby care since 1958</span>', '<span class="label">خبرة إيطالية في عالم الطفل منذ 1958</span>')
rep('<h1 class="display">The official home of <em>Chicco</em> in Libya</h1>', '<h1 class="display">وجهة <em>شيكو</em> الرسمية في ليبيا</h1>')
rep("<p class=\"lead\">Every product in our branches comes from the official distributor. There's no checkout and no card online. Here's how reserving works.</p>",
    '<p class="lead">كل منتج في فروعنا مصدره الموزّع الرسمي. لا دفع ولا بطاقة عبر الإنترنت، وإليك طريقة الحجز.</p>')
rep("data-wa=\"Hello, I'd like to reserve a Chicco product. Can you help me?\"><svg class=\"i\"><use href=\"#i-wa\"/></svg>Start on WhatsApp</a>",
    'data-wa="السلام عليكم، أود حجز منتج من شيكو. هل يمكنكم مساعدتي؟"><svg class="i"><use href="#i-wa"/></svg>ابدأ عبر واتساب</a>')
rep('aria-label="How reserving works"', 'aria-label="طريقة الحجز"')
rep('<b>Choose</b><span>Browse the range here, or see it in a branch in Benghazi or Tripoli.</span>',
    '<b>اختر</b><span>تصفّح المنتجات هنا، أو شاهدها في أحد فروعنا في بنغازي أو طرابلس.</span>')
rep('<b>Reserve on WhatsApp</b><span>Tell us your branch. Our team confirms the price and stock with you.</span>',
    '<b>احجز عبر واتساب</b><span>أخبرنا بالفرع الذي يناسبك، ويؤكد لك فريقنا السعر والتوفر.</span>')
rep('<b>Pay and collect</b><span>Pay in the branch when you collect. We help you fit car seats.</span>',
    '<b>ادفع واستلم</b><span>ادفع في الفرع عند الاستلام، ونساعدك في تركيب مقعد السيارة.</span>')
rep('<h2>Shop by <em>age</em></h2>', '<h2>تسوّق حسب <em>العمر</em></h2>')
rep("<p>Pick your child's age to see where to start.</p>", '<p>اختر عمر طفلك لتعرف من أين تبدأ.</p>')
rep('<h2 class="sr" id="adviceTitle">Help choosing</h2>', '<h2 class="sr" id="adviceTitle">مساعدة في الاختيار</h2>')
rep('alt="Mother beside her baby asleep in a Chicco car seat"', 'alt="أم بجانب طفلها النائم في مقعد سيارة شيكو"')
rep('<span class="label">Car seat fitting</span>', '<span class="label">تركيب مقعد السيارة</span>')
rep("<h3>Bring your car. We'll fit the seat with you.</h3>", '<h3>أحضر سيارتك، ونركّب المقعد معك.</h3>')
rep("<p>A car seat only protects your child when it is fitted correctly in your car. Tell us your child's age and your car, and we'll suggest seats that fit. Then come to any branch and we'll fit it together, so you can do it yourself next time.</p>",
    '<p>مقعد السيارة لا يحمي طفلك إلا إذا رُكّب بشكل صحيح في سيارتك. أخبرنا بعمر طفلك ونوع سيارتك، ونقترح لك المقاعد المناسبة. ثم زُرنا في أي فرع لنركّبه معًا، فتتعلّم تركيبه بنفسك في المرة القادمة.</p>')
rep("data-wa=\"Hello, I'd like help choosing and fitting a car seat.\"><svg class=\"i\"><use href=\"#i-wa\"/></svg>Book a fitting</a>",
    'data-wa="السلام عليكم، أحتاج مساعدة في اختيار وتركيب مقعد سيارة."><svg class="i"><use href="#i-wa"/></svg>احجز موعد تركيب</a>')
rep('data-open-guide="0">Car seat guide<svg', 'data-open-guide="0">نصائح مقاعد السيارة<svg')
rep('<h2>Visit a <em>branch</em></h2>', '<h2>زورونا في <em>فروعنا</em></h2>')
rep('<p>Try the range in person and get advice from our team.</p>', '<p>جرّب المنتجات بنفسك واحصل على نصيحة فريقنا.</p>')
rep('<h2>Parent <em>guides</em></h2>', '<h2>نصائح <em>للأهل</em></h2>')
rep('<p>Short, practical advice from our in-store team.</p>', '<p>خلاصة خبرة فريقنا في الفروع، بكلمات قصيرة وعملية.</p>')
rep('<h2>Warranty, parts <em>&amp; repairs</em></h2>', '<h2>الضمان وقطع الغيار <em>والصيانة</em></h2>')
rep('<p>Official Chicco support in Libya, handled on WhatsApp.</p>', '<p>خدمة شيكو الرسمية في ليبيا، كلها عبر واتساب.</p>')
rep("data-wa=\"Hello, I'd like to register my product for warranty. Here is a photo of my receipt.\"",
    'data-wa="السلام عليكم، أودّ تسجيل منتجي في الضمان، وأرفقت صورة الفاتورة."')
rep('<b>Warranty registration</b><span>Send a photo of your receipt</span>', '<b>تسجيل الضمان</b><span>أرسل صورة فاتورتك</span>')
rep('data-wa="Hello, I need a spare part or manual for my Chicco product."', 'data-wa="السلام عليكم، أحتاج قطعة غيار أو كتيّب استخدام لمنتج شيكو."')
rep('<b>Parts &amp; manuals</b><span>Tell us the product name</span>', '<b>قطع الغيار وكتيّبات الاستخدام</b><span>أخبرنا باسم المنتج</span>')
rep('data-soon="How-to videos will be added with the official Chicco content."', 'data-soon="ستُضاف فيديوهات الشرح مع محتوى شيكو الرسمي."')
rep('<b>How-to videos</b><span>Folding, fitting and cleaning</span>', '<b>فيديوهات الشرح</b><span>الطيّ والتركيب والتنظيف</span>')
rep('data-wa="Hello, I have a problem with my Chicco product and would like help."', 'data-wa="السلام عليكم، لديّ مشكلة في منتج شيكو وأحتاج مساعدة."')
rep("<b>Complaints &amp; repairs</b><span>Tell us what happened and we'll reply</span>", '<b>الشكاوى والصيانة</b><span>أخبرنا بما حدث وسنردّ عليك</span>')
rep('<span class="label">WhatsApp offers list</span>', '<span class="label">قائمة عروض واتساب</span>')
rep('<h2 class="h2">Offers straight to your WhatsApp</h2>', '<h2 class="h2">عروضنا تصلك على واتساب</h2>')
rep('<p class="lead">New arrivals, Ramadan, Eid and back-to-school offers. Once a week at most.</p>',
    '<p class="lead">المنتجات الجديدة وعروض رمضان والعيد والعودة إلى المدارس. رسالة واحدة أسبوعيًا على الأكثر.</p>')
rep('data-wa="Hello, please add me to the Chicco Libya offers list."><svg class="i"><use href="#i-wa"/></svg>Join on WhatsApp</a>',
    'data-wa="السلام عليكم، أرجو إضافتي إلى قائمة عروض شيكو ليبيا."><svg class="i"><use href="#i-wa"/></svg>انضم عبر واتساب</a>')
rep('<p class="join-note">Send the message to join. Reply STOP anytime.</p>', '<p class="join-note">أرسل الرسالة لتنضم، ولإلغاء الاشتراك أرسل «إيقاف» في أي وقت.</p>')
rep('<span class="tag-soon">Coming soon</span>A Chicco assistant on WhatsApp that answers in Arabic or English, day and night, and passes you to our team.',
    '<span class="tag-soon">قريبًا</span>مساعد شيكو على واتساب يجيبك بالعربية أو الإنجليزية ليلًا ونهارًا، ويحوّلك إلى فريقنا.')

# ---------------------------------------------------------------- footer, floating, sheet
rep('<p>Official distributor of Chicco (Italy) in Libya, with branches in Benghazi and Tripoli.</p>',
    '<p>الموزّع الرسمي لشيكو (إيطاليا) في ليبيا، ولنا فروع في بنغازي وطرابلس.</p>')
rep('<h4>Shop</h4><a class="fl" href="#categories">Categories</a><a class="fl" href="#products">Featured products</a><a class="fl" href="#ages">Shop by age</a><a class="fl" href="#how">How reserving works</a>',
    '<h4>تسوّق</h4><a class="fl" href="#categories">الفئات</a><a class="fl" href="#products">منتجات مميزة</a><a class="fl" href="#ages">حسب العمر</a><a class="fl" href="#how">طريقة الحجز</a>')
rep("<h4>Help</h4><a class=\"fl\" href=\"#guides\">Parent guides</a><a class=\"fl\" href=\"#\" data-wa=\"Hello, I'd like to register my product warranty.\">Warranty</a><a class=\"fl\" href=\"#\" data-wa=\"Hello, I need a spare part.\">Spare parts</a><a class=\"fl\" href=\"#\" data-wa=\"Hello, I'd like to make a complaint.\">Complaints</a>",
    '<h4>المساعدة</h4><a class="fl" href="#guides">نصائح للأهل</a><a class="fl" href="#" data-wa="السلام عليكم، أود تسجيل ضمان منتجي.">الضمان</a><a class="fl" href="#" data-wa="السلام عليكم، أحتاج قطعة غيار.">قطع الغيار</a><a class="fl" href="#" data-wa="السلام عليكم، أود تقديم شكوى.">الشكاوى</a>')
rep('<h4>Chicco World</h4>', '<h4>عالم شيكو</h4>')
rep('rel="noopener">Chicco international</a>', 'rel="noopener">شيكو العالمية</a>')
rep('rel="noopener">Product safety alerts</a>', 'rel="noopener">تنبيهات سلامة المنتجات</a>')
rep('rel="noopener">Declarations of conformity</a>', 'rel="noopener">إعلانات المطابقة</a>')
rep('rel="noopener">Artsana Group</a>', 'rel="noopener">مجموعة Artsana</a>')
rep('<h4>Visit</h4><a class="fl" href="#branches">Venice Street, Benghazi</a><a class="fl" href="#branches">Jaraba Street, Tripoli</a><a class="fl" href="#branches">Hay Al-Andalus, Tripoli</a><a class="fl" href="tel:+218910700042">Benghazi <span class="num">091-0700042</span></a><a class="fl" href="tel:+218914776992">Tripoli <span class="num">091-4776992</span></a>',
    '<h4>زورونا</h4><a class="fl" href="#branches">شارع فينيسيا، بنغازي</a><a class="fl" href="#branches">شارع جرابة، طرابلس</a><a class="fl" href="#branches">حي الأندلس، طرابلس</a><a class="fl" href="tel:+218910700042">بنغازي <span class="num">091-0700042</span></a><a class="fl" href="tel:+218914776992">طرابلس <span class="num">091-4776992</span></a>')
rep('<span>Concept preview prepared for Chicco Libya.</span><span>Chicco is a trademark of Artsana S.p.A.</span>',
    '<span>نسخة تجريبية أُعدّت لشيكو ليبيا.</span><span>شيكو علامة تجارية لشركة <bdi lang="it">Artsana S.p.A.</bdi></span>')
rep('data-wa="Hello Chicco Libya, I have a question." aria-label="Chat with us on WhatsApp"><svg class="i"><use href="#i-wa"/></svg><span>Chat with us</span>',
    'data-wa="السلام عليكم، لديّ استفسار." aria-label="راسلنا على واتساب"><svg class="i"><use href="#i-wa"/></svg><span>راسلنا</span>')
rep('aria-label="Back to top"', 'aria-label="العودة إلى الأعلى"')
rep('aria-label="Close" data-close', 'aria-label="إغلاق" data-close')
rep('<legend>Choose your branch</legend>', '<legend>اختر الفرع</legend>')
rep('Genuine Chicco from the official distributor</li>', 'منتج شيكو أصلي من الموزّع الرسمي</li>')
rep('Reserve now, pay when you collect</li>', 'احجز الآن وادفع عند الاستلام</li>')
rep('Try it in store before you decide</li>', 'جرّبه في الفرع قبل أن تقرّر</li>')
rep('data-wa=""><svg class="i"><use href="#i-wa"/></svg>Reserve on WhatsApp</a>', 'data-wa=""><svg class="i"><use href="#i-wa"/></svg>احجز عبر واتساب</a>')
rep('<p class="sheet-note">Price and availability are confirmed on WhatsApp.</p>', '<p class="sheet-note">نؤكد لك السعر والتوفر عبر واتساب.</p>')

# ---------------------------------------------------------------- script: data
block("var branches = [", "];\nvar groups", """var branches = [
  {city:'بنغازي', name:'شارع فينيسيا', q:'Chicco Venice Street Benghazi Libya', tel:'091-0700042', intl:'+218910700042'},
  {city:'طرابلس', name:'شارع جرابة', q:'Chicco Jaraba Street Tripoli Libya', tel:'091-4776992', intl:'+218914776992'},
  {city:'طرابلس', name:'حي الأندلس', q:'Chicco Hay Al Andalus Tripoli Libya', tel:'091-4776992', intl:'+218914776992'}
];
var groups""")
rep("var groups = ['Featured','Travel & safety','Feeding','Sleep & play'];",
    "var groups = ['الأبرز','التنقل والأمان','التغذية','النوم واللعب'];")
block("var products = [", "];\nfunction product", """var products = [
  {id:'next2me', n:'Next2Me Magic Evo', c:'النوم', g:[0,3], d:'سرير يُثبَّت بجانب سريرك، لتصبح رضعات الليل أسهل.'},
  {id:'polly', n:'Polly Armonia', c:'كراسي الطعام', g:[0,2], d:'كرسي طعام يكبر مع طفلك من الولادة حتى سن المشي.'},
  {id:'trio', n:'Seety 2 Trio', c:'أنظمة التنقل', g:[0,1], d:'عربة وسرير محمول ومقعد سيارة في نظام واحد.'},
  {id:'bottle', n:'NaturalFeeling Bottle', c:'التغذية', g:[0,2], d:'رضّاعة بحلمة تمنح طفلك إحساسًا طبيعيًا.'},
  {id:'seat105', n:'Seat105 i-Size', c:'مقاعد السيارة', g:[0,1], d:'مقعد سيارة يكبر مع طفلك من 40 إلى 105 سم.'},
  {id:'goody', n:'Goody XPlus', c:'العربات', g:[0,1], d:'عربة خفيفة تُطوى في ثوانٍ.'},
  {id:'kory', n:'Kory Essential i-Size', c:'مقاعد السيارة', g:[0,1], d:'مقعد سيارة للرضّع لرحلاتهم الأولى.'},
  {id:'soother', n:'PhysioForma Air Soother', c:'اللهّايات', g:[0,2,3], d:'لهّاية تقويمية مصمّمة لنموّ سليم.'},
  {id:'sterilizer', n:'Steam Sterilizer', c:'التغذية', g:[2], d:'يعقّم الرضّاعات والملحقات في دقائق.'},
  {id:'playbar', n:'Meraviglia Play Bar', c:'الألعاب', g:[3], d:'قوس ألعاب ونشاطات منذ الأشهر الأولى.'},
  {id:'bath', n:'Soft Bubble Armonia', c:'الاستحمام', g:[3], d:'حوض استحمام يجعل وقت الحمّام أسهل.'}
];
function product""")
block("var ages = [", "];\nvar ageGrid", """var ages = [
  {t:'\u20660–6\u2069 أشهر', n:'0–6', u:'أشهر', k:'حديث الولادة', bg:'var(--pink)', ink:'#C92835', s:'newborn', recs:[['عربات لحديثي الولادة','trio'],['مقاعد سيارة للرضّع','kory'],['أسرّة جانبية','next2me'],['رضّاعات ولهّايات','bottle']]},
  {t:'\u20666–12\u2069 شهرًا', n:'6–12', u:'شهرًا', k:'رضيع', bg:'var(--mint)', ink:'#146A3E', s:'feeding', recs:[['كراسي الطعام','polly'],['الفطام والتغذية','sterilizer'],['ألعاب الأنشطة','playbar'],['مقاعد سيارة قابلة للتحويل','seat105']]},
  {t:'\u20661–3\u2069 سنوات', n:'1–3', u:'سنوات', k:'طفل صغير', bg:'var(--peach)', ink:'#9A4512', s:'toys', recs:[['عربات خفيفة','goody'],['ألعاب تعليمية','playbar'],['الاستحمام والعناية','bath'],['مقاعد سيارة للأطفال','seat105']]},
  {t:'3 سنوات فأكثر', n:'3', u:'سنوات فأكثر', k:'طفل', bg:'var(--lilac)', ink:'#5B3FB0', s:'travel', recs:[['مقاعد سيارة حتى 105 سم','seat105'],['ألعاب تعليمية','playbar'],['عربات للاستخدام اليومي','goody'],['الاستحمام والعناية','bath']]}
];
var ageGrid""")
block("var cats = [", "];\nvar catGrid", """var cats = [
  ['العربات','goody','العربات'],['مقاعد السيارة','seat105','مقاعد السيارة'],['أنظمة التنقل','trio','أنظمة التنقل'],
  ['كراسي الطعام','polly','كراسي الطعام'],['الرضّاعات والتغذية','bottle','التغذية'],['اللهّايات','soother','اللهّايات'],
  ['النوم والأسرّة','next2me','النوم'],['الألعاب','playbar','الألعاب'],['الاستحمام والعناية','bath','الاستحمام']
];
var catGrid""")
block("var guides = [", "];\nvar guideGrid", """var guides = [
  {tag:'مقاعد السيارة', t:'كيف تختار مقعد السيارة المناسب', s:'car', p:'من أهم ما ستشتريه لطفلك، وهذه نقطة البداية.',
   pts:['اختر حسب طول طفلك ووزنه، لا حسب عمره فقط','اجعل مقعد الرضيع باتجاه الخلف لأطول مدة يسمح بها المقعد','أحضر سيارتك إلى الفرع وسنساعدك في التركيب']},
  {tag:'العربات', t:'عربة تناسب شوارع ليبيا', s:'walk', p:'الأرصفة والحرّ وصندوق السيارة، كلها تُحدث فرقًا.',
   pts:['المولود يحتاج عربة بظهر يُفرد بالكامل أو بسرير محمول','العجلات الكبيرة أنسب للأرصفة غير المستوية','ابحث عن مظلة واسعة وتهوية جيدة']},
  {tag:'الصيف', t:'كيف تحمي طفلك من حرّ الصيف', s:'bath', p:'عادات بسيطة لصيف ليبيا الطويل والحار.',
   pts:['اختر مقاعد وعربات بأقمشة تسمح بمرور الهواء','لا تغطِّ العربة ببطانية أبدًا، فهي تحبس الحرارة','أكثِر من الرضعات في الأيام شديدة الحرارة']},
  {tag:'للأهل الجدد', t:'قائمة تجهيزات المولود', s:'sleep', p:'ما تحتاجه فعلًا قبل قدوم المولود.',
   pts:['مقعد سيارة للرضّع لرحلة العودة إلى البيت','مكان آمن للنوم، مثل سرير جانبي','رضّاعات ولهّايات وبعض الألعاب الناعمة']}
];
var guideGrid""")

# ---------------------------------------------------------------- script: UI strings
rep("  var where = sel ? ' at the ' + branches[+sel.value].name + ' branch (' + branches[+sel.value].city + ')' : '';\n  sheetGo.setAttribute('data-wa', 'Hello, I\\'d like to reserve the Chicco ' + current.n + where + '. What is the price and is it available?');",
    "  var where = sel ? ' في فرع ' + branches[+sel.value].name + ' (' + branches[+sel.value].city + ')' : '';\n  sheetGo.setAttribute('data-wa', 'السلام عليكم، أودّ حجز ' + current.n + ' من شيكو' + where + '. كم سعره، وهل هو متوفر؟');")
rep("d.setAttribute('aria-label', 'Go to slide ' + (i + 1));", "d.setAttribute('aria-label', 'انتقل إلى الشريحة ' + (i + 1));")
rep("pauseBtn.setAttribute('aria-label', paused ? 'Play slideshow' : 'Pause slideshow');",
    "pauseBtn.setAttribute('aria-label', paused ? 'تشغيل العرض' : 'إيقاف العرض');")
rep("b.setAttribute('aria-label', g.t + ', ' + g.k.toLowerCase() + ': see what fits');",
    "b.setAttribute('aria-label', g.t + '، ' + g.k + ': شاهد ما يناسبه');")
rep("<span class=\"n num\">'+esc(g.n)+' <small>", "<span class=\"n\"><bdi class=\"num\">'+esc(g.n)+'</bdi> <small>")
rep("</svg></span>Perfect for '+esc(ages[i].t)+'</div>", "</svg></span>يناسب عمر '+esc(ages[i].t)+'</div>")
rep("<span class=\"price\">Ask for price</span>", "<span class=\"price\">اسأل عن السعر</span>")
rep("'<a class=\"reserve\" href=\"#\" data-wa=\"Hello, I\\'d like to reserve the Chicco '+esc(p.n)+'. What is the price and is it available?\" aria-label=\"Reserve the '+esc(p.n)+' on WhatsApp\">'+icon('wa')+'Reserve</a></article>';",
    "'<a class=\"reserve\" href=\"#\" data-wa=\"السلام عليكم، أودّ حجز '+esc(p.n)+' من شيكو. كم سعره، وهل هو متوفر؟\" aria-label=\"احجز '+esc(p.n)+' عبر واتساب\">'+icon('wa')+'احجز</a></article>';")
rep("showFiltered('Showing <b>'+esc(c[0].toLowerCase())+'</b>', hits);", "showFiltered('عرض: <b>'+esc(c[0])+'</b>', hits);")
rep("var i = cats.findIndex(function(c){ return c[0] === g.getAttribute('data-go-cat'); });",
    "var i = cats.findIndex(function(c){ return c[0] === ({Toys:'الألعاب'}[g.getAttribute('data-go-cat')] || g.getAttribute('data-go-cat')); });")
rep("showToast('No match for \"' + raw + '\". Ask us on WhatsApp and we\\'ll check.');",
    "showToast('لا توجد نتائج لـ «' + raw + '». اسألنا عبر واتساب وسنتحقق لك.');")
rep("showFiltered('Results for <b>“'+esc(raw)+'”</b>', hits);", "showFiltered('نتائج البحث عن <b>«'+esc(raw)+'»</b>', hits);")
rep("<span>Read guide</span>'+icon('chev')", "<span>اقرأ النصائح</span>'+icon('chev')")
rep("b.querySelector('span').textContent = open ? 'Show less' : 'Read guide';",
    "b.querySelector('span').textContent = open ? 'عرض أقل' : 'اقرأ النصائح';")
rep("<span class=\"tbc\">Opening hours to be added</span>", "<span class=\"tbc\">ستُضاف مواعيد العمل</span>")
rep("data-wa=\"Hello, I have a question for the '+esc(b.name)+' branch.\">'+icon('wa')+'WhatsApp</a>'",
    "data-wa=\"السلام عليكم، لديّ استفسار لفرع '+esc(b.name)+'.\">'+icon('wa')+'واتساب</a>'")
rep("icon('dirs')+'Directions</a>", "icon('dirs')+'الاتجاهات</a>")
rep("menuBtn.setAttribute('aria-label','Open menu');", "menuBtn.setAttribute('aria-label','فتح القائمة');")
rep("menuBtn.setAttribute('aria-label','Close menu');", "menuBtn.setAttribute('aria-label','إغلاق القائمة');")
rep("showToast('Preview: this will open WhatsApp once the branch number is added.');",
    "showToast('معاينة: سيفتح واتساب بعد إضافة رقم الفرع.');")

# ---------------------------------------------------------------- Arabic typography and right-to-left layer
AR_CSS = r'''
/* =====================================================================
   Arabic layer (ar.html only, written by tools/build-ar.py)
   Almarai for Arabic (Mohamed's choice after the font test), Montserrat kept for Latin product names.
   ===================================================================== */
:root{--ar:'Almarai';--font:var(--ar),'Montserrat',Tahoma,sans-serif}
html[lang=ar] body{line-height:1.75}
/* No capitals or letter-spacing in Arabic: they break the joined script */
html[lang=ar] *,html[lang=ar] *::before,html[lang=ar] *::after{letter-spacing:0!important}
html[lang=ar] .label,html[lang=ar] .btn,html[lang=ar] .link,html[lang=ar] .tab,html[lang=ar] h2,html[lang=ar] h3,html[lang=ar] h4{text-transform:none}
html[lang=ar] .hero h2[lang=en]{text-transform:uppercase}
html[lang=ar] h1,html[lang=ar] h2,html[lang=ar] h3,html[lang=ar] h4{line-height:1.35;font-weight:800}
html[lang=ar] .sec-head h2,html[lang=ar] .h2,html[lang=ar] .display{line-height:1.3}
html[lang=ar] .sec-head p,html[lang=ar] .lead,html[lang=ar] p{line-height:1.8}
/* Hero: Arabic titles need taller lines than the Latin uppercase titles */
html[lang=ar] .hero .slide .slide-text h2{line-height:1.25;letter-spacing:0;max-width:14ch}
html[lang=ar] .hero .slide .slide-text .label{font-size:16px;font-weight:700}
@media (min-width:1024px){html[lang=ar] .hero .slide .slide-text .label{font-size:18px}}
html[lang=ar] .hero .slide .slide-text p{line-height:1.7}
/* Latin product names keep Montserrat and read left to right inside Arabic */
html[lang=ar] .prod h3,html[lang=ar] .rec small,html[lang=ar] #sheetTitle{font-family:'Montserrat',Tahoma,sans-serif}
html[lang=ar] [lang=en],html[lang=ar] [lang=it]{font-family:'Montserrat',Tahoma,sans-serif}
html[lang=ar] .num{font-family:'Montserrat',Tahoma,sans-serif}
/* Buttons and small labels: Arabic reads best a touch larger and bolder */
html[lang=ar] .btn,html[lang=ar] .reserve,html[lang=ar] .hero-link{font-size:15px;font-weight:700}
html[lang=ar] .link,html[lang=ar] .head-link{font-size:15px}
html[lang=ar] .cat-l,html[lang=ar] .city,html[lang=ar] .sheet-cat,html[lang=ar] .label{font-size:14px;font-weight:700}
/* Arabic script needs a higher small-text floor than Latin: nothing under 14px except tags */
html[lang=ar] .join-note,html[lang=ar] .pick label small,html[lang=ar] .pick legend,html[lang=ar] .rec-head,html[lang=ar] .cat span,html[lang=ar] .age-card .t::after,html[lang=ar] .tbc,html[lang=ar] .hero-note,html[lang=ar] .btn-sm,html[lang=ar] .prod .reserve{font-size:14px}
html[lang=ar] .tag-soon,html[lang=ar] .concept{font-size:13px}
html[lang=ar] .nav a{font-size:16px}
@media (min-width:1024px) and (max-width:1279px){html[lang=ar] .nav a{font-size:15px}}
html[lang=ar] .tab{font-size:16px}
html[lang=ar] .concept{font-size:13px}
/* Lockup: Arabic name first, Latin under it */
html[lang=ar] .logo .loc [lang=en]{font:700 12px/1.2 'Montserrat',sans-serif}
@media (min-width:1024px){html[lang=ar] .logo .loc [lang=en]{font-size:14px}}
html[lang=ar] .logo .loc{font-family:var(--ar),sans-serif;font-weight:800;font-size:15px;line-height:1.1}
@media (min-width:1024px){html[lang=ar] .logo .loc{font-size:18px}}
html[lang=ar] .lang{font-family:'Montserrat',sans-serif;font-size:14px;font-weight:600}
/* Age cards: Arabic cue text, arrows pointing the reading way */
html[lang=ar] .age-card .t::after{content:"شاهد ما يناسبه \2190"}
html[lang=ar] .age-card[aria-pressed="true"] .t::after{content:"معروض بالأسفل \2193"}
html[lang=ar] .age-card .n small{font-family:var(--ar),sans-serif;font-size:.5em}
html[lang=ar] .age-card .n{font-family:'Montserrat',sans-serif}
/* Phone numbers and digits stay left to right */
html[lang=ar] .num{direction:ltr;unicode-bidi:isolate;display:inline-block}
'''
i = s.rfind('</style>')
s = s[:i] + AR_CSS + s[i:]

# ---------------------------------------------------------------- safety net: no English left in visible strings
leftovers = []
body = s[s.find('<body>'):]
for m in re.finditer(r'>([^<>]*[A-Za-z]{3,}[^<>]*)<', body[:body.find('<script>')]):
    t = m.group(1).strip()
    if t and not re.fullmatch(r'[\s\S]*(Chicco|Seety|Next2Me|Seat105|i-Size|Magic Evo|Libya|English|Artsana|S\.p\.A\.|Trio)[\s\S]*', t):
        leftovers.append(t)
if leftovers:
    sys.exit('build-ar: English left in the page: ' + ' | '.join(leftovers[:20]))

(ROOT / 'ar.html').write_text(s, encoding='utf-8')
print('ar.html written,', len(s), 'chars')

# ---------------------------------------------------------------- font test page: ar-fonts.html is the same page plus a font switcher bar
import json
FONTS = [
    ('Tajawal', 'Tajawal:wght@400;500;700;800'),
    ('Almarai', 'Almarai:wght@400;700;800'),
    ('IBM Plex Sans Arabic', 'IBM+Plex+Sans+Arabic:wght@400;500;700'),
    ('Readex Pro', 'Readex+Pro:wght@400;500;700'),
    ('Rubik', 'Rubik:wght@400;500;700;800'),
    ('Alexandria', 'Alexandria:wght@400;500;700;800'),
    ('Baloo Bhaijaan 2', 'Baloo+Bhaijaan+2:wght@400;500;700;800'),
]
FT_UI = (ROOT / 'tools' / 'font-test.html').read_text(encoding='utf-8').replace('__FONTS__', json.dumps(FONTS))
t = s.replace('<title>', '<title>Font test: ', 1)
i = t.rfind('</body>')
t = t[:i] + FT_UI + t[i:]
(ROOT / 'ar-fonts.html').write_text(t, encoding='utf-8')
print('ar-fonts.html written')
