# -*- coding: utf-8 -*-
"""Drawn infographics for the patient question pages (learn/<slug>.html).

Each entry in FIGS is the HTML of one figure, shown under the "In short" box.
Every figure only repeats facts already written on its page in content/learn.py:
when a page's facts change, change its figure too. Text is bilingual
(data-lang spans); shapes are inline SVG or CSS, styled in style.css under
"Patient page infographics". No inline styles: the site's security policy
forbids them.
"""

ICONS = {
    "person": '<circle cx="12" cy="6.5" r="3.5"/><path d="M5 21c0-4.5 3.2-7.5 7-7.5s7 3 7 7.5z"/>',
    "weight": '<path d="M6.5 8h11l2.5 12H4z"/><path d="M9.5 8a2.5 2.5 0 0 1 5 0"/>',
    "drop": '<path d="M12 3s-6 7-6 11a6 6 0 0 0 12 0c0-4-6-11-6-11z"/>',
    "pulse": '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    "fat": '<circle cx="12" cy="12" r="7.5"/><path d="M8.5 12h7"/>',
    "cup": '<path d="M7 5h10l-1.5 15h-7z"/><path d="M12 5l2.5-3"/><path d="M7.5 10h9"/>',
    "couch": '<path d="M4 11v6h16v-6"/><path d="M6 11V8h12v3"/><path d="M4 17v2M20 17v2"/>',
    "dna": '<path d="M8 3c0 6 8 6 8 12s-8 3-8 6"/><path d="M16 3c0 6-8 6-8 12s8 3 8 6"/><path d="M9.5 7h5M9.5 17h5"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
    "alert": '<path d="M12 3.5l9.5 17h-19z"/><path d="M12 10v5M12 18v.01"/>',
    "cross": '<path d="M6 6l12 12M18 6L6 18"/>',
    "flask": '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/><path d="M7.5 15h9"/>',
    "scan": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M6 12c1.5-3 3-3 4.5 0s3 3 4.5 0 3-3 3-3"/>',
    "needle": '<path d="M14 4l6 6"/><path d="M17 7l-9 9-3 1 1-3 9-9"/><path d="M4 20l2-2"/>',
    "pill": '<rect x="3" y="9" width="18" height="6" rx="3"/><path d="M12 9v6"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.2-6.1C9.5 14.4 12 13 13 12"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "nosmoke": '<path d="M3 14h13v3H3zM18.5 14v3"/><path d="M4 4l16 16"/>',
    "walk": '<circle cx="13" cy="4" r="2"/><path d="M9 22l2-7 3 3v4M7 12l3-4 4 1 3 3M10 8l-1 6"/>',
    "liver": '<path d="M2.5 9.5C2.5 6 6 4 11 4c5.5 0 10.5 1 10.5 4.2 0 3-3.4 5-7.2 6.8C11.5 16.3 9.6 19 7 19c-3 0-4.5-4.3-4.5-9.5z"/><path d="M12 4.5c-.6 2.6-.4 5.3 1 7.6"/>',
    "herb": '<path d="M12 21V9"/><path d="M12 13c-4 0-6-3-6-6 4 0 6 2 6 6zM12 11c0-4 2-7 6-7 0 4-2 7-6 7z"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/>',
    "bread": '<path d="M5 10a4 4 0 0 1 2-7h10a4 4 0 0 1 2 7v10H5z"/>',
    "tea": '<path d="M5 8h11v6a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5z"/><path d="M16 10h2a2 2 0 0 1 0 4h-2"/><path d="M9 3v2M12 3v2"/>',
    "bowl": '<path d="M3 11h18a9 9 0 0 1-18 0z"/><path d="M8 21h8"/>',
    "falafel": '<circle cx="8" cy="12" r="3"/><circle cx="16" cy="12" r="3"/><circle cx="12" cy="7" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "screen": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "ball": '<circle cx="12" cy="12" r="9"/><path d="M12 3v18M3 12h18"/>',
    "scale": '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M8 9a5 5 0 0 1 8 0"/><path d="M12 9l1.5-2"/>',
    "cake": '<path d="M4 21h16v-8H4z"/><path d="M4 16c2 1.5 4 1.5 6 0s4-1.5 6 0 4 1.5 4 0"/><path d="M12 13V9M12 6v.01"/>',
    "box": '<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


def ico(name, cls=""):
    return ('<svg class="lf-ico%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (" " + cls if cls else "", ICONS[name]))


import re as _re

# In Arabic (right-to-left) text, comparison signs next to numbers can display
# mirrored (">=" looks like "<="). Keep each sign with its number in a
# left-to-right island so it reads exactly as in English.
_CMP = _re.compile(r"(?:&lt;|&gt;|&le;|&ge;|≤|≥)\s?[−-]?\d(?:[\d.,]*\d)?(?:\s?[–−-]\s?\d(?:[\d.,]*\d)?)?")


def ltr_cmp(text):
    return _CMP.sub(lambda m: '<bdi dir="ltr">%s</bdi>' % m.group(0), text)


def b(en, ar):
    return '<span data-lang="en">%s</span><span data-lang="ar">%s</span>' % (en, ltr_cmp(ar))


def fig(title_en, title_ar, inner, label_en, cls=""):
    """One figure. label_en describes it for screen readers (English pages)."""
    return ('<figure class="lf%s" role="img" aria-label="%s"><figcaption class="lf-title">%s</figcaption>%s</figure>'
            % (" " + cls if cls else "", label_en, b(title_en, title_ar), inner))


def people(n_on, en, ar, tone=""):
    dots = "".join('<svg class="lf-p%s" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3a3.5 3.5 0 1 1 0 7 3.5 3.5 0 0 1 0-7zM5 21c0-4.5 3.2-7.5 7-7.5s7 3 7 7.5z"/></svg>'
                   % (" on" if i < n_on else "") for i in range(10))
    return '<div class="lf-prow%s"><div class="lf-dots">%s</div><p>%s</p></div>' % (" " + tone if tone else "", dots, b(en, ar))


def tiles(items, cls=""):
    return '<ul class="lf-tiles%s">%s</ul>' % (" " + cls if cls else "", "".join(
        '<li>%s<span>%s</span></li>' % (ico(i), b(en, ar)) for i, en, ar in items))


def cols(columns):
    """Traffic-light columns: (tone, icon, head_en, head_ar, [(en, ar), ...])."""
    out = []
    for tone, icon, hen, har, rows in columns:
        out.append('<div class="lf-col %s"><p class="lf-colh">%s%s</p><ul>%s</ul></div>' % (
            tone, ico(icon), b(hen, har), "".join("<li>%s</li>" % b(en, ar) for en, ar in rows)))
    return '<div class="lf-cols n%d">%s</div>' % (len(columns), "".join(out))


def flow(steps):
    """Steps joined by arrows: (icon, head_en, head_ar, sub_en, sub_ar, tone)."""
    out = []
    for k, (icon, hen, har, sen, sar, tone) in enumerate(steps):
        if k:
            out.append('<li class="lf-arr" aria-hidden="true">%s</li>' % ico("arrow"))
        out.append('<li class="lf-step %s">%s<strong>%s</strong><small>%s</small></li>' % (tone, ico(icon), b(hen, har), b(sen, sar)))
    return '<ol class="lf-flow">%s</ol>' % "".join(out)


FIGS = {}

FIGS["how-common"] = fig(
    "How many people have fatty liver?", "كم عدد المصابين بالكبد الدهني؟",
    people(3, "<strong>About 1 in 3</strong> adults worldwide", "<strong>نحو 1 من كل 3</strong> بالغين حول العالم")
    + people(4, "<strong>About 4 in 10</strong> people in the Middle East and North Africa", "<strong>نحو 4 من كل 10</strong> في الشرق الأوسط وشمال أفريقيا", "mid")
    + people(7, "<strong>About 7 in 10</strong> people with type 2 diabetes", "<strong>نحو 7 من كل 10</strong> من مرضى السكري من النوع الثاني", "high"),
    "About 1 in 3 adults worldwide, about 4 in 10 in the Middle East and North Africa, and about 7 in 10 people with type 2 diabetes have fatty liver.")

FIGS["what-causes-it"] = fig(
    "What raises the risk", "ما الذي يرفع الخطر",
    '<p class="lf-centre">%s%s</p>' % (ico("liver", "big"), b("Insulin resistance: the liver stores the extra sugar and fat as fat", "مقاومة الإنسولين: يخزّن الكبد السكر والدهون الزائدة على شكل دهون"))
    + tiles([("weight", "Extra weight, especially around the waist", "الوزن الزائد، خاصة حول الخصر"),
             ("drop", "Type 2 diabetes or prediabetes", "السكري من النوع الثاني أو مقدّمات السكري"),
             ("pulse", "High blood pressure", "ارتفاع ضغط الدم"),
             ("fat", "High triglycerides or low HDL cholesterol", "ارتفاع الدهون الثلاثية أو انخفاض الكوليسترول النافع"),
             ("cup", "Sugary drinks and processed foods", "المشروبات السكرية والأطعمة المصنّعة"),
             ("couch", "Little physical activity", "قلة النشاط البدني"),
             ("dna", "Genes: it can run in families", "الجينات: قد يتكرر في العائلة")]),
    "Insulin resistance is the main cause. Risk factors: extra weight around the waist, type 2 diabetes or prediabetes, high blood pressure, high triglycerides or low HDL cholesterol, sugary drinks and processed foods, little physical activity, and genes.")

FIGS["symptoms"] = fig(
    "Symptoms: usually none", "الأعراض: غالبًا لا توجد",
    cols([("ok", "check", "Most people", "معظم الناس",
           [("Feel completely well, even when there is scarring", "يشعرون بأنهم بخير تمامًا، حتى مع وجود تليّف"),
            ("Some notice tiredness or a dull ache under the right ribs", "يلاحظ بعضهم تعبًا أو ألمًا خفيفًا تحت الأضلاع اليمنى"),
            ("So people at risk should be checked, not wait for symptoms", "لذلك يجب فحص المعرّضين للخطر، لا انتظار الأعراض")]),
          ("stop", "alert", "Get urgent care for", "اطلب الرعاية العاجلة عند",
           [("Vomiting blood or black stools", "تقيؤ الدم أو البراز الأسود"),
            ("Yellow eyes", "اصفرار العينين"),
            ("Confusion", "الارتباك"),
            ("A fast-swelling belly", "انتفاخ البطن السريع")])]),
    "Most people with fatty liver have no symptoms, even with scarring. Get urgent care for vomiting blood, black stools, yellow eyes, confusion or a fast-swelling belly.")

FIGS["what-is-fib4"] = fig(
    "How FIB-4 works", "كيف يعمل مؤشر FIB-4",
    flow([("flask", "Age + 3 blood results", "العمر + 3 نتائج دم", "AST, ALT and platelets", "AST وALT والصفائح", ""),
          ("pulse", "FIB-4 score", "مؤشر FIB-4", "Free, no extra test", "مجاني، دون فحص إضافي", "")])
    + cols([("ok", "check", "Low score", "نتيجة منخفضة",
             [("Below 1.3 (below 2.0 if you are 65 or older)", "أقل من 1.3 (أو أقل من 2.0 لمن عمره 65 أو أكثر)"),
              ("Advanced scarring is unlikely", "التليّف المتقدّم غير مرجّح")]),
            ("mid", "scan", "Higher score", "نتيجة أعلى",
             [("Next step: a liver stiffness scan such as FibroScan", "الخطوة التالية: فحص صلابة الكبد مثل الفيبروسكان")])])
    + '<p class="lf-note">%s</p>' % b("Not reliable under age 35. A guide for your doctor, not a diagnosis.", "غير موثوق تحت سن 35. هو دليل لطبيبك وليس تشخيصًا."),
    "FIB-4 uses age, AST, ALT and platelets. Below 1.3, or below 2.0 at 65 or older, advanced scarring is unlikely. A higher score leads to a liver stiffness scan such as FibroScan.")

FIGS["biopsy"] = fig(
    "How the liver is usually checked", "كيف يُفحص الكبد عادة",
    flow([("flask", "Blood-test score", "مؤشر من تحليل الدم", "Such as FIB-4", "مثل FIB-4", "ok"),
          ("scan", "Liver scan", "فحص الكبد بالأشعة", "Such as FibroScan", "مثل الفيبروسكان", "ok"),
          ("needle", "Biopsy", "الخزعة", "Only for unclear cases", "فقط في الحالات غير الواضحة", "mid")]),
    "Most people are assessed with a blood-test score such as FIB-4, then a liver scan such as FibroScan. A biopsy is kept for unclear cases.")

FIGS["drinks"] = fig(
    "Drinks and your liver", "المشروبات وكبدك",
    cols([("ok", "check", "Good", "جيد",
           [("Water", "الماء"), ("Plain coffee", "القهوة السادة"), ("Tea without sugar", "الشاي بلا سكر"), ("Laban", "اللبن")]),
          ("mid", "alert", "Limit", "قلّل",
           [("Fresh juice: eat the whole fruit instead", "العصير الطازج: كُل الفاكهة كاملة بدلًا منه")]),
          ("stop", "cross", "Avoid", "تجنّب",
           [("Soft drinks and energy drinks", "المشروبات الغازية ومشروبات الطاقة"), ("Sweetened juices", "العصائر المحلّاة"),
            ("Sweet tea and coffee drinks", "الشاي والقهوة المحلّاة"), ("Alcohol: the less the better", "الكحول: كلما قلّ كان أفضل")])]),
    "Good: water, plain coffee, tea without sugar, laban. Limit: fresh juice. Avoid: soft drinks, energy drinks, sweetened juices, sweet tea and coffee drinks. Alcohol: the less the better.")


def tsp_row(en, ar, n, tone=""):
    return ('<li class="%s"><span class="lf-bl">%s</span><span class="lf-track"><b class="lf-w%d"></b></span><span class="lf-bv">%s</span></li>'
            % (tone, b(en, ar), round(n / 12 * 20) * 5, (b("%d tsp" % n, "%d ملاعق" % n if n <= 10 else "%d ملعقة" % n) if n else b("None", "لا شيء"))))


FIGS["sugar-in-drinks-and-sweets"] = fig(
    "Teaspoons of sugar in common drinks", "ملاعق السكر في مشروبات شائعة",
    '<ul class="lf-bars">%s</ul>' % "".join([
        tsp_row("Soft drink, 1 can (330 ml)", "مشروب غازي، علبة (330 مل)", 9, "hi"),
        tsp_row("Tea or coffee, 2 sugars, 4 cups a day", "شاي أو قهوة بملعقتين، 4 أكواب يوميًا", 8, "hi"),
        tsp_row("Energy drink (250 ml)", "مشروب طاقة (250 مل)", 7, "hi"),
        tsp_row("Packaged juice, 1 glass (250 ml)", "عصير معلّب، كوب (250 مل)", 6, "hi"),
        tsp_row("Water, laban, tea without sugar", "ماء، لبن، شاي بلا سكر", 0, "ok")])
    + '<div class="lf-limits"><span class="l6">%s</span><span class="l12">%s</span></div>' % (
        b("Ideal: about 6 tsp a day", "المثالي: نحو 6 ملاعق يوميًا"), b("WHO limit: under 12 tsp a day", "حد منظمة الصحة العالمية: أقل من 12 ملعقة يوميًا"))
    + '<p class="lf-note">%s</p>' % b("Typical values. On a label, 4 g of sugar is about 1 teaspoon.", "قيم تقريبية. على الملصق، كل 4 غرامات سكر تعادل ملعقة صغيرة تقريبًا."),
    "Teaspoons of sugar: soft drink can about 9, tea or coffee with 2 sugars 4 cups a day about 8, energy drink about 7, packaged juice about 6. The World Health Organization advises under 12 teaspoons of added sugar a day, ideally about 6.")


def swap(icon, from_en, from_ar, to_en, to_ar):
    return ('<li>%s<span class="lf-from">%s</span>%s<span class="lf-to">%s</span></li>'
            % (ico(icon), b(from_en, from_ar), ico("arrow", "lf-sw"), b(to_en, to_ar)))


FIGS["egyptian-food"] = fig(
    "Easy swaps, same taste", "بدائل سهلة بالطعم نفسه",
    '<ul class="lf-swaps">%s</ul>' % "".join([
        swap("bowl", "A big plate of koshari", "طبق كشري كبير", "A small plate with a big salad", "طبق صغير مع سلطة كبيرة"),
        swap("falafel", "A taameya sandwich", "سندوتش طعمية", "2 to 3 baked or air-fried pieces", "2 إلى 3 قطع مخبوزة أو بالقلاية الهوائية"),
        swap("bread", "Several loaves of white bread", "عدة أرغفة من الخبز الأبيض", "One baladi (whole-wheat) loaf", "رغيف بلدي واحد"),
        swap("leaf", "Ful with a pour of oil", "فول مع سكب الزيت", "One spoon of olive oil, plus salad", "ملعقة زيت زيتون واحدة مع سلطة"),
        swap("tea", "Tea with sugar", "شاي بالسكر", "Half a spoon less each week", "نصف ملعقة أقل كل أسبوع")]),
    "Swaps: a small plate of koshari with a big salad; 2 to 3 baked taameya pieces instead of a sandwich; one baladi loaf instead of several white loaves; one spoon of olive oil on ful; half a spoon less sugar in tea each week.")

FIGS["ramadan-when-not-to-fast"] = fig(
    "Can I fast? Ask your doctor before Ramadan", "هل أستطيع الصيام؟ اسأل طبيبك قبل رمضان",
    cols([("ok", "check", "Usually yes, after a check", "غالبًا نعم، بعد المراجعة",
           [("Simple fatty liver, without serious scarring", "الكبد الدهني البسيط دون تليّف شديد")]),
          ("mid", "alert", "Maybe, with close follow-up", "ربما، مع متابعة دقيقة",
           [("Early, stable cirrhosis, after a careful check", "التشمّع المبكر المستقر، بعد فحص دقيق")]),
          ("stop", "cross", "Your doctor may advise not to fast", "قد ينصحك طبيبك بعدم الصيام",
           [("Cirrhosis with fluid, confusion, yellow eyes or past bleeding", "تشمّع مع تجمّع سوائل أو ارتباك أو اصفرار أو نزيف سابق"),
            ("Liver cancer being treated", "سرطان كبد تحت العلاج"),
            ("Recent transplant, or one with problems", "زراعة حديثة أو بها مشكلات"),
            ("Unstable diabetes or several insulin injections a day", "سكري غير مستقر أو عدة حقن إنسولين يوميًا"),
            ("Advanced kidney disease, or a high-risk pregnancy", "مرض كلوي متقدّم أو حمل عالي الخطورة")])]),
    "Simple fatty liver: most people can fast after a check. Early stable cirrhosis: maybe, with close follow-up. Your doctor may advise not to fast with complicated cirrhosis, liver cancer under treatment, a recent or troubled transplant, unstable diabetes, advanced kidney disease or a high-risk pregnancy.")

FIGS["medicines-to-be-careful-with"] = fig(
    "Medicines and supplements: a quick guide", "الأدوية والمكمّلات: دليل سريع",
    cols([("ok", "check", "Usually safe", "آمنة عادة",
           [("Most normal medicines", "معظم الأدوية المعتادة"), ("Statins", "الستاتينات"),
            ("Paracetamol at usual doses", "الباراسيتامول بالجرعات المعتادة")]),
          ("mid", "alert", "If you have cirrhosis: ask first", "إن كان لديك تشمّع: اسأل أولًا",
           [("Your daily paracetamol limit", "حدّك اليومي من الباراسيتامول"),
            ("Ibuprofen, diclofenac and similar: avoid", "إيبوبروفين وديكلوفيناك وما يشبهها: تجنّبها"),
            ("Sleeping pills and strong painkillers", "الحبوب المنوّمة والمسكّنات القوية")]),
          ("stop", "cross", "Avoid", "تجنّب",
           [("Herbal mixtures and \"liver cleanse\" products", "الخلطات العشبية ومنتجات \"تنظيف الكبد\""),
            ("Body-building and weight-loss supplements", "مكمّلات كمال الأجسام وإنقاص الوزن"),
            ("High-dose vitamin A, some green tea extracts", "فيتامين A بجرعات عالية وبعض خلاصات الشاي الأخضر")])])
    + '<p class="lf-note">%s</p>' % b("Bring a list of everything you take, including herbs, to each visit.", "احمل قائمة بكل ما تتناوله، بما فيها الأعشاب، في كل زيارة."),
    "Usually safe: most medicines, statins, paracetamol at usual doses. With cirrhosis, ask first about paracetamol limits, avoid ibuprofen-type painkillers, and use sleeping pills and strong painkillers only with advice. Avoid herbal mixtures, liver cleanse products, body-building and weight-loss supplements, high-dose vitamin A and some green tea extracts.")

FIGS["name-change-nafld-masld"] = fig(
    "The new names (2023)", "الأسماء الجديدة (2023)",
    '<div class="lf-tree"><p class="lf-root">%s</p><ul>'
    '<li class="ok"><strong>MASLD</strong><small>%s</small></li>'
    '<li class="mid"><strong>MetALD</strong><small>%s</small></li>'
    '<li class="stop"><strong>ALD</strong><small>%s</small></li></ul></div>' % (
        b("Steatotic liver disease (SLD)", "مرض الكبد الدهني (SLD)"),
        b("Metabolic. Almost everyone who had NAFLD", "استقلابي. تقريبًا كل من كان لديه NAFLD"),
        b("Metabolic plus moderate alcohol", "استقلابي مع كحول معتدل"),
        b("Alcohol-related", "مرتبط بالكحول"))
    + '<p class="lf-note">%s</p>' % b("Old name NAFLD &rarr; now MASLD. Research done under the old name still applies.", "الاسم القديم NAFLD &larr; أصبح MASLD. والأبحاث القديمة ما زالت صالحة."),
    "Steatotic liver disease (SLD) is the umbrella name. Under it: MASLD (metabolic, which includes almost everyone who had NAFLD), MetALD (metabolic plus moderate alcohol) and ALD (alcohol-related).")

FIGS["resmetirom"] = fig(
    "Your first year on resmetirom", "سنتك الأولى مع الريسميتيروم",
    flow([("pill", "Start", "البداية", "One tablet a day", "قرص واحد يوميًا", ""),
          ("flask", "3 months", "3 أشهر", "Liver tests", "تحاليل الكبد", ""),
          ("flask", "6 months", "6 أشهر", "Liver tests", "تحاليل الكبد", ""),
          ("calendar", "12 months", "12 شهرًا", "Is it helping?", "هل يفيد؟", "ok")])
    + '<p class="lf-note">%s</p>' % b("For adults with MASH and F2 to F3 scarring, not cirrhosis. It works alongside healthy eating, activity and weight goals.", "للبالغين المصابين بـ MASH وتليّف F2 إلى F3، وليس للتشمّع. ويعمل مع الأكل الصحي والنشاط وأهداف الوزن."),
    "Resmetirom: one tablet a day, liver tests at about 3, 6 and 12 months, and a decision at one year about whether it is helping. For adults with MASH and F2 to F3 fibrosis, not cirrhosis.")

FIGS["why-heart-matters"] = fig(
    "Protect your heart to protect your liver", "احمِ قلبك تحمِ كبدك",
    '<div class="lf-pair"><span>%s%s</span><b aria-hidden="true">&harr;</b><span>%s%s</span></div><p class="lf-centre-note">%s</p>' % (
        ico("liver", "big"), b("Fatty liver", "الكبد الدهني"), ico("heart", "big heart"), b("Heart disease", "أمراض القلب"),
        b("Same roots. Heart disease is the most common cause of death in fatty liver.", "الجذور نفسها. أمراض القلب هي السبب الأكثر شيوعًا للوفاة لدى مرضى الكبد الدهني."))
    + tiles([("pulse", "Know your blood pressure, HbA1c and cholesterol", "اعرف ضغطك والسكر التراكمي والكوليسترول"),
             ("pill", "Take your heart and diabetes medicines", "تناول أدوية القلب والسكري"),
             ("nosmoke", "Stop smoking", "أقلع عن التدخين"),
             ("walk", "Move more every day", "تحرّك أكثر كل يوم")], "four"),
    "Fatty liver and heart disease share the same roots, and heart disease is the most common cause of death in fatty liver. Know your numbers, take your medicines, stop smoking and move more.")

FIGS["statins"] = fig(
    "Statins and fatty liver", "الستاتينات والكبد الدهني",
    cols([("stop", "cross", "Myth", "خرافة",
           [("\"Stop your statin because you have fatty liver\"", "\"أوقف الستاتين لأن لديك كبدًا دهنيًا\"")]),
          ("ok", "check", "Fact", "حقيقة",
           [("Statins are safe in fatty liver, even with compensated cirrhosis", "الستاتينات آمنة في الكبد الدهني، حتى مع التشمّع المعاوَض"),
            ("They protect the heart, the main danger in fatty liver", "تحمي القلب، وهو الخطر الأكبر في الكبد الدهني"),
            ("Do not stop them for mildly raised enzymes", "لا توقفها بسبب ارتفاع بسيط في الإنزيمات")])]),
    "Myth: stop your statin because of fatty liver. Fact: statins are safe in fatty liver, even with compensated cirrhosis, and protect the heart. Do not stop them for mildly raised enzymes.")


FIGS["eating-out-and-gatherings"] = fig(
    "Your plan for gatherings and eating out", "خطتك للعزائم والأكل خارج البيت",
    tiles([("leaf", "Start with salad, soup or vegetables", "ابدأ بالسلطة أو الشوربة أو الخضار"),
           ("bowl", "One plate: half vegetables, a quarter protein, a quarter rice or bread", "طبق واحد: نصفه خضار، وربعه بروتين، وربعه أرز أو خبز"),
           ("heart", "Grilled chicken, fish or kebab, not fried", "دجاج أو سمك أو كباب مشوي، لا مقلي"),
           ("clock", "Eat slowly and stop when comfortably full", "كُل ببطء وتوقف عند الشبع المريح"),
           ("drop", "Water, not soft drinks or juice", "الماء بدل المشروبات الغازية والعصير"),
           ("cake", "One sweet, a small piece, enjoyed", "حلوى واحدة، قطعة صغيرة، واستمتع بها")], "three")
    + '<p class="lf-centre">%s%s</p>' % (ico("box", "big"), b("Delivery: grilled meal, sauce on the side, no fries or soft drink, and share a large portion.", "التوصيل: وجبة مشوية، والصلصة جانبًا، دون بطاطس مقلية أو مشروب غازي، وشارك الطبق الكبير.")),
    "Start with salad, take one plate with half vegetables, choose grilled food, eat slowly, drink water and have one small sweet. For delivery, choose grilled, sauce on the side, no fries or soft drink, and share large portions.")

FIGS["after-ramadan-eid"] = fig(
    "From Ramadan to Eid and after", "من رمضان إلى العيد وما بعده",
    flow([("moon", "Ramadan", "رمضان", "New habits start", "تبدأ عادات جديدة", ""),
          ("cake", "Eid", "العيد", "Enjoy, in moderation", "استمتع باعتدال", "mid"),
          ("calendar", "After Eid", "بعد العيد", "Back to your normal plate", "عد إلى طبقك المعتاد", "ok")])
    + '<div class="lf-flow-gap"></div>'
    + tiles([("walk", "Keep the evening walk", "حافظ على مشي المساء"),
             ("cup", "Keep sugary drinks out of the house", "أبعد المشروبات السكرية عن البيت"),
             ("pill", "Ask your doctor to return medicines to usual times and doses", "اطلب من طبيبك إعادة الأدوية لأوقاتها وجرعاتها المعتادة"),
             ("flask", "Book your next check-up and blood tests", "احجز موعد المراجعة والتحاليل القادم")], "four"),
    "Ramadan starts new habits, enjoy Eid in moderation, then go back to your normal plate. Keep the evening walk, keep sugary drinks out of the house, return medicines to usual times and doses with your doctor, and book your next check-up.")

FIGS["alcohol-and-fatty-liver"] = fig(
    "Alcohol and fatty liver", "الكحول والكبد الدهني",
    '<div class="lf-pair"><span>%s%s</span><b aria-hidden="true">+</b><span>%s%s</span><b aria-hidden="true">=</b><span class="lf-res">%s%s</span></div>' % (
        ico("weight", "big"), b("Metabolic risk", "عوامل استقلابية"),
        ico("cup", "big"), b("Alcohol", "الكحول"),
        ico("alert", "big"), b("MetALD: damage can be faster", "MetALD: قد يكون الضرر أسرع"))
    + cols([("mid", "alert", "Fatty liver", "الكبد الدهني",
             [("No amount is proven safe", "لا توجد كمية ثبت أنها آمنة"), ("Less is better", "الأقل أفضل")]),
            ("stop", "cross", "Advanced scarring or cirrhosis", "تليّف متقدّم أو تشمّع",
             [("Stop alcohol completely", "توقف عن الكحول تمامًا")])])
    + '<p class="lf-note">%s</p>' % b("Be open with your doctor about how much you drink.", "كن صريحًا مع طبيبك بشأن الكمية التي تشربها."),
    "Metabolic risk plus alcohol is called MetALD, and damage can be faster. With fatty liver no amount of alcohol is proven safe and less is better. With advanced scarring or cirrhosis, stop completely.")

FIGS["vitamin-e"] = fig(
    "Vitamin E: who is it for?", "فيتامين E: لمن هو؟",
    cols([("ok", "check", "Safe for everyone", "آمن للجميع",
           [("Vitamin E in food: nuts, seeds, olive oil", "فيتامين E في الطعام: المكسرات والبذور وزيت الزيتون")]),
          ("mid", "alert", "Only if your liver doctor advises", "فقط إذا نصح به طبيب الكبد",
           [("High-dose tablets for some adults with proven MASH, without diabetes", "أقراص بجرعة عالية لبعض البالغين المصابين بـ MASH المؤكد، دون سكري"),
            ("Tell your doctor if you take blood thinners", "أخبر طبيبك إن كنت تتناول مميّعات الدم")]),
          ("stop", "cross", "Not used for", "لا يُستخدم في",
           [("Simple fatty liver", "الكبد الدهني البسيط"), ("Children, unless a specialist advises", "الأطفال، إلا بنصيحة الأخصائي"),
            ("Buying high doses on your own", "شراء جرعات عالية من نفسك")])]),
    "Vitamin E in food is safe for everyone. High-dose tablets only if your liver doctor advises, for some adults with proven MASH without diabetes. Not used for simple fatty liver, for children unless a specialist advises, or bought on your own.")

FIGS["weight-loss-surgery"] = fig(
    "Weight-loss surgery and the liver", "جراحة السمنة والكبد",
    flow([("scan", "Check the liver first", "افحص الكبد أولًا", "Before any surgery", "قبل أي جراحة", ""),
          ("plus", "Surgery", "الجراحة", "For people with obesity who qualify", "لمن يعانون السمنة وتنطبق عليهم الشروط", ""),
          ("liver", "Liver benefit", "فائدة للكبد", "Can clear MASH and improve scarring", "قد تزيل MASH وتحسّن التليّف", "ok")])
    + cols([("mid", "alert", "If there is cirrhosis", "إن وُجد تشمّع",
             [("Surgery is riskier: a specialist centre only", "الجراحة أخطر: في مركز متخصص فقط")]),
            ("ok", "check", "Endoscopic options", "الخيارات بالمنظار",
             [("Balloon or endoscopic sleeve: less invasive, liver benefit less proven", "البالون أو التكميم بالمنظار: أقل تدخلًا، وفائدته للكبد أقل إثباتًا")])]),
    "Check the liver before surgery. For people with obesity who qualify, surgery can clear MASH and improve scarring. With cirrhosis, surgery is riskier and needs a specialist centre. Endoscopic options are less invasive but less proven for the liver.")

FIGS["not-overweight"] = fig(
    "Normal weight, fatty liver", "وزن طبيعي وكبد دهني",
    '<div class="lf-pair"><span>%s%s</span><b aria-hidden="true">&ne;</b><span class="lf-res">%s%s</span></div><p class="lf-centre-note">%s</p>' % (
        ico("scale", "big"), b("A normal weight on the scale", "وزن طبيعي على الميزان"),
        ico("liver", "big"), b("Can hide fat around the organs", "قد يخفي دهونًا حول الأعضاء"),
        b("Lean MASLD is linked to belly fat, insulin resistance and genes, and needs the same checks.", "يرتبط الكبد الدهني لدى النحفاء بدهون البطن ومقاومة الإنسولين والجينات، ويحتاج الفحوص نفسها."))
    + tiles([("weight", "Lose 3–5% of your weight", "أنقص 3–5% من وزنك"),
             ("walk", "Move more", "تحرّك أكثر"),
             ("cup", "Cut sugar and sugary drinks", "قلّل السكر والمشروبات السكرية"),
             ("flask", "Have the same liver checks", "أجرِ فحوص الكبد نفسها")], "four"),
    "A normal weight can hide fat around the organs. Lean MASLD is linked to belly fat, insulin resistance and genes, and needs the same checks. A 3 to 5 percent weight loss, more activity and less sugar help.")

FIGS["children"] = fig(
    "Fatty liver in children", "الكبد الدهني عند الأطفال",
    flow([("person", "From about age 10", "من عمر 10 سنوات تقريبًا", "With obesity, or overweight plus other risks", "مع السمنة، أو زيادة الوزن مع عوامل خطر أخرى", ""),
          ("flask", "ALT blood test", "تحليل ALT", "Adult scores like FIB-4 are not used", "لا تُستخدم مؤشرات البالغين مثل FIB-4", ""),
          ("heart", "Paediatric specialist", "أخصائي أطفال", "With the whole family's help", "بمساعدة العائلة كلها", "ok")])
    + '<div class="lf-flow-gap"></div>'
    + tiles([("cup", "Fewer sugary drinks at home", "مشروبات سكرية أقل في البيت"),
             ("ball", "More active play", "لعب أكثر حركة"),
             ("screen", "Less screen time", "وقت أقل أمام الشاشات"),
             ("bowl", "Regular family meals", "وجبات عائلية منتظمة")], "four"),
    "From about age 10, children with obesity, or overweight plus other risks, can have an ALT blood test. Adult scores like FIB-4 are not used. Care is with a paediatric specialist and the whole family: fewer sugary drinks, more active play, less screen time and regular family meals.")

FIGS["pregnancy"] = fig(
    "Planning a pregnancy with fatty liver", "التخطيط للحمل مع الكبد الدهني",
    flow([("calendar", "Before pregnancy", "قبل الحمل", "Plan with your doctor; losing weight helps", "خطّطي مع طبيبك؛ إنقاص الوزن مفيد", "ok"),
          ("heart", "During pregnancy", "أثناء الحمل", "Healthy eating and safe activity, not weight loss", "أكل صحي ونشاط آمن، لا إنقاص للوزن", "")])
    + cols([("mid", "alert", "Fatty liver raises the risk of", "يرفع الكبد الدهني خطر",
             [("Diabetes in pregnancy", "سكري الحمل"), ("High blood pressure in pregnancy", "ارتفاع ضغط الدم في الحمل")]),
            ("stop", "cross", "Not used in pregnancy", "لا تُستخدم في الحمل",
             [("The new MASH medicines: tell your doctor if you are pregnant or planning to be", "أدوية MASH الجديدة: أخبري طبيبك إن كنتِ حاملًا أو تخططين للحمل")])]),
    "Before pregnancy, plan with your doctor; losing weight helps. During pregnancy, aim for healthy eating and safe activity, not weight loss. Fatty liver raises the risk of diabetes and high blood pressure in pregnancy. The new MASH medicines are not used in pregnancy.")



# ---------- Doctors' reference pages (ref/<slug>.html): REF_FIGS, shown after "Key points" ----------

def scale(label_en, label_ar, segs, unit=""):
    """A cut-off scale: segs = [(tone, range_text, meaning_en, meaning_ar), ...] left to right."""
    cells = "".join('<li class="%s"><b dir="ltr">%s</b><span>%s</span></li>' % (t, r, b(en, ar)) for t, r, en, ar in segs)
    return ('<div class="lf-scale"><p class="lf-scale-h">%s%s</p><ol class="n%d">%s</ol></div>'
            % (b(label_en, label_ar), (" <small>%s</small>" % b("(%s)" % unit, "(كيلوباسكال)")) if unit else "", len(segs), cells))


def pct_row(en, ar, n, tone="ok"):
    return ('<li class="%s"><span class="lf-bl">%s</span><span class="lf-track"><b class="lf-w%d"></b></span><span class="lf-bv">%s%%</span></li>'
            % (tone, b(en, ar), round(n), n))


REF_FIGS = {}

REF_FIGS["fibrosis-pathway"] = fig(
    "The two-step pathway at a glance", "المسار ذو الخطوتين في لمحة",
    scale("Step 1: FIB-4", "الخطوة 1: FIB-4", [
        ("ok", "&lt;1.3", "Low risk: primary care, repeat in 1–3 years", "خطر منخفض: رعاية أولية، وإعادة بعد 1–3 سنوات"),
        ("mid", "1.3–2.67", "Indeterminate: second test", "غير حاسم: فحص ثانٍ"),
        ("stop", "&ge;2.67", "High risk: second test, usually refer", "خطر مرتفع: فحص ثانٍ، وغالبًا الإحالة")])
    + '<p class="lf-down" aria-hidden="true">%s</p>' % ico("arrow")
    + scale("Step 2: liver stiffness (VCTE)", "الخطوة 2: صلابة الكبد (VCTE)", [
        ("ok", "&lt;8", "Low risk: primary care", "خطر منخفض: رعاية أولية"),
        ("mid", "8–12", "Indeterminate: specialist, or add ELF / MRE", "غير حاسم: مختص، أو إضافة ELF / MRE"),
        ("stop", "&ge;12", "Advanced fibrosis likely: refer", "تليّف متقدّم مرجّح: أحِل"),
        ("dark", "&ge;15", "cACLD likely: assess portal hypertension", "مرض متقدّم معاوَض مرجّح: قيّم ضغط الوريد البابي")], "kPa")
    + '<p class="lf-note">%s</p>' % b("Use &lt;2.0 as the low FIB-4 cut-off from age 65. FIB-4 is not validated under 35. Or use ELF: &lt;7.7 low, &ge;9.8 high.", "استخدم الحد &lt;2.0 لـ FIB-4 من عمر 65. ولا يُعتمد FIB-4 تحت 35. أو استخدم ELF: &lt;7.7 منخفض، و&ge;9.8 مرتفع."),
    "Step 1 FIB-4: below 1.3 low risk, 1.3 to 2.67 indeterminate, 2.67 or more high risk. Step 2 liver stiffness: below 8 kPa low, 8 to 12 indeterminate, 12 or more advanced fibrosis likely, 15 or more compensated advanced chronic liver disease likely.")

REF_FIGS["nit-reference"] = fig(
    "Cut-offs on one page", "الحدود في صفحة واحدة",
    scale("FIB-4", "FIB-4", [("ok", "&lt;1.3", "Rule out (&lt;2.0 if &ge;65)", "نفي (&lt;2.0 لمن &ge;65)"), ("mid", "1.3–2.67", "Grey zone", "منطقة رمادية"), ("stop", "&ge;2.67", "Rule in", "إثبات")])
    + scale("NFS", "NFS", [("ok", "&lt;−1.455", "Rule out (&lt;0.12 if &ge;65)", "نفي (&lt;0.12 لمن &ge;65)"), ("mid", "−1.455–0.676", "Grey zone", "منطقة رمادية"), ("stop", "&gt;0.676", "Rule in", "إثبات")])
    + scale("ELF", "ELF", [("ok", "&lt;7.7", "Low risk", "خطر منخفض"), ("mid", "7.7–9.8", "Grey zone", "منطقة رمادية"), ("stop", "&ge;9.8", "High risk", "خطر مرتفع")])
    + scale("VCTE liver stiffness", "صلابة الكبد VCTE", [("ok", "&lt;8", "Low", "منخفض"), ("mid", "8–12", "Grey zone", "منطقة رمادية"), ("stop", "&ge;12", "High", "مرتفع"), ("dark", "&ge;15", "cACLD likely", "مرض متقدّم مرجّح")], "kPa")
    + '<p class="lf-note">%s</p>' % b("Fast 3 hours before VCTE. A recent meal, high ALT, heart failure, biliary obstruction or heavy recent alcohol can falsely raise stiffness.", "صيام 3 ساعات قبل VCTE. الوجبة الحديثة وارتفاع ALT وقصور القلب وانسداد القنوات المرارية والكحول الكثير مؤخرًا قد ترفع الصلابة كذبًا."),
    "FIB-4 rule out below 1.3, rule in 2.67 or more. NFS rule out below minus 1.455, rule in above 0.676. ELF low below 7.7, high 9.8 or more. VCTE below 8 kPa low, 8 to 12 grey zone, 12 or more high, 15 or more cACLD likely.")

REF_FIGS["case-finding"] = fig(
    "Who to test with FIB-4", "من يُفحص بـ FIB-4",
    tiles([("drop", "Type 2 diabetes or prediabetes", "السكري من النوع الثاني أو مقدماته"),
           ("weight", "Abdominal obesity plus one more metabolic risk factor", "السمنة البطنية مع عامل خطر أيضي آخر"),
           ("flask", "Persistently raised ALT or AST", "ارتفاع مستمر في ALT أو AST"),
           ("scan", "Steatosis found by chance on imaging", "تشحّم يُكتشف صدفة في التصوير"),
           ("dna", "First-degree relative with MASLD cirrhosis", "قريب من الدرجة الأولى لديه تشمّع من MASLD"),
           ("cup", "Moderate alcohol on top of metabolic risk", "كحول متوسط مع خطر أيضي")], "three")
    + '<p class="lf-centre">%s%s</p>' % (ico("pulse", "big"), b("Target fibrosis, not fat: fibrosis stage predicts liver events and death. Build FIB-4 into lab reports to raise testing rates.", "الهدف هو التليّف لا الدهون: مرحلة التليّف تتنبأ بالمضاعفات والوفاة. وأدرج FIB-4 في تقارير المختبر لزيادة الفحص.")),
    "Test with FIB-4: type 2 diabetes or prediabetes, abdominal obesity with another metabolic risk, raised ALT or AST, incidental steatosis, a first-degree relative with MASLD cirrhosis, moderate alcohol with metabolic risk. Fibrosis, not fat, predicts outcomes.")

REF_FIGS["lifestyle"] = fig(
    "Weight loss and liver histology", "خسارة الوزن ونسيج الكبد",
    '<ul class="lf-bars pct">%s</ul>' % "".join([
        pct_row("5% weight loss: NASH resolution", "خسارة 5%: زوال NASH", 58),
        pct_row("&ge;10% weight loss: NASH resolution", "خسارة &ge;10%: زوال NASH", 90),
        pct_row("&ge;10% weight loss: fibrosis regression", "خسارة &ge;10%: تراجع التليّف", 45)])
    + '<p class="lf-note">%s</p>' % b("Prospective study of 293 patients with biopsy-proven NASH. Exercise lowers liver fat even without weight loss.", "دراسة استباقية على 293 مريضًا مصابًا بـ NASH مؤكدًا بالخزعة. والرياضة تقلل دهون الكبد حتى دون خسارة الوزن."),
    "In 293 patients with biopsy-proven NASH: 5 percent weight loss gave NASH resolution in 58 percent; 10 percent or more gave NASH resolution in 90 percent and fibrosis regression in 45 percent.")

REF_FIGS["cardiometabolic"] = fig(
    "Treat the whole patient", "عالج المريض كاملًا",
    tiles([("pulse", "Blood pressure", "ضغط الدم"), ("fat", "Lipid profile", "دهون الدم"),
           ("drop", "HbA1c or fasting glucose", "HbA1c أو سكر الصيام"), ("flask", "Kidney function and urine albumin in diabetes", "وظائف الكلى وألبومين البول في السكري"),
           ("nosmoke", "Smoking and sleep apnoea symptoms", "التدخين وأعراض انقطاع النفس النومي"), ("heart", "10-year cardiovascular risk score", "مؤشر الخطر القلبي لعشر سنوات")], "three")
    + cols([("ok", "check", "Statins", "الستاتينات", [("Safe with raised enzymes and in compensated cirrhosis", "آمنة مع ارتفاع الإنزيمات وفي التشمّع المعاوَض"), ("Care in decompensated cirrhosis", "حذر في التشمّع غير المعاوَض")]),
            ("ok", "pill", "Diabetes drugs", "أدوية السكري", [("GLP-1 RA and pioglitazone: improve histology", "منبّهات GLP-1 والبيوغليتازون: تحسّن النسيج"), ("SGLT2i: heart and kidney", "مثبطات SGLT2: القلب والكلى"), ("Metformin: safe, not a liver treatment", "الميتفورمين: آمن، لا يعالج الكبد")])]),
    "Check blood pressure, lipids, HbA1c, kidney function and urine albumin, smoking, sleep apnoea and 10-year cardiovascular risk. Statins are safe with raised enzymes and in compensated cirrhosis. GLP-1 receptor agonists and pioglitazone improve histology; SGLT2 inhibitors protect heart and kidney.")

REF_FIGS["surgery"] = fig(
    "Bariatric surgery: the liver checklist", "جراحة السمنة: قائمة الكبد",
    cols([("mid", "scan", "Before", "قبل",
           [("Stage fibrosis first", "حدّد مرحلة التليّف أولًا"), ("Cirrhosis likely: assess portal hypertension (Baveno VIII)", "تشمّع مرجّح: قيّم ضغط الوريد البابي (Baveno VIII)"),
            ("Compensated cirrhosis: sleeve often preferred", "تشمّع معاوَض: يُفضّل غالبًا التكميم")]),
          ("ok", "calendar", "After", "بعد",
           [("No alcohol", "لا كحول"), ("Very fast weight loss: watch liver function in the first months", "خسارة وزن سريعة جدًا: راقب وظائف الكبد في الأشهر الأولى"),
            ("Keep up fibrosis follow-up", "استمر في متابعة التليّف")])]),
    "Before surgery, stage fibrosis, assess portal hypertension if cirrhosis is likely, and sleeve is often preferred in compensated cirrhosis. After surgery, no alcohol, watch liver function during very fast weight loss, and keep up fibrosis follow-up.")

REF_FIGS["follow-up"] = fig(
    "Where the patient belongs", "أين يُتابَع المريض",
    cols([("ok", "check", "Primary care", "الرعاية الأولية",
           [("Low-risk results", "نتائج منخفضة الخطر"), ("Every visit: weight, waist, BP, diabetes and lipids, alcohol, smoking, new medicines", "كل زيارة: الوزن والخصر والضغط والسكري والدهون والكحول والتدخين والأدوية الجديدة")]),
          ("mid", "arrow", "Refer to hepatology", "الإحالة إلى طبيب الكبد",
           [("LSM &ge;12 kPa or ELF &ge;9.8", "الصلابة &ge;12 أو ELF &ge;9.8"), ("FIB-4 &ge;2.67 with no second test", "FIB-4 &ge;2.67 دون فحص ثانٍ"),
            ("Signs of cirrhosis, doubt about the diagnosis, MASH drug candidate, ALT &gt;3× normal", "علامات تشمّع، أو شك في التشخيص، أو مرشّح لعلاج MASH، أو ALT &gt;3 أضعاف")]),
          ("stop", "alert", "Same-day care", "رعاية في اليوم نفسه",
           [("Jaundice", "اليرقان"), ("Confusion", "التشوّش"), ("Vomiting blood or black stools", "تقيؤ الدم أو البراز الأسود"), ("Rapid abdominal swelling", "انتفاخ البطن السريع")])]),
    "Primary care for low-risk results with checks every visit. Refer to hepatology for LSM 12 kPa or more, ELF 9.8 or more, FIB-4 2.67 or more without a second test, signs of cirrhosis, diagnostic doubt, MASH drug candidates or ALT over 3 times normal. Same-day care for jaundice, confusion, GI bleeding or rapid abdominal swelling.")


def crit(icon, en, ar, th_en, th_ar):
    return '<li>%s<strong>%s</strong><small>%s</small></li>' % (ico(icon), b(en, ar), b(th_en, th_ar))


REF_FIGS["definitions"] = fig(
    "MASLD in one line", "MASLD في سطر واحد",
    '<div class="lf-eq"><span class="lf-eqb">%s</span><b aria-hidden="true">+</b><span class="lf-eqb">%s</span><b aria-hidden="true">+</b><span class="lf-eqb">%s</span><span class="lf-eqend"><b aria-hidden="true">=</b><span class="lf-eqb res">MASLD</span></span></div>' % (
        b("Steatosis on imaging, biopsy or CAP", "تشحّم بالتصوير أو الخزعة أو CAP"),
        b("&ge;1 of 5 cardiometabolic criteria", "&ge;1 من 5 معايير قلبية أيضية"),
        b("No other cause", "لا سبب آخر"))
    + '<ul class="lf-crit">%s</ul>' % "".join([
        crit("weight", "Weight", "الوزن", "BMI &ge;25 (&ge;23 Asian) or a large waist", "مؤشر الكتلة &ge;25 (&ge;23 للآسيويين) أو خصر كبير"),
        crit("drop", "Glucose", "السكر", "Fasting &ge;5.6 mmol/L, HbA1c &ge;5.7%, or type 2 diabetes", "صيام &ge;5.6 ملمول/ل، أو HbA1c &ge;5.7%، أو سكري النوع الثاني"),
        crit("pulse", "Blood pressure", "ضغط الدم", "&ge;130/85 mmHg", "&ge;130/85 ملم زئبق"),
        crit("fat", "Triglycerides", "الدهون الثلاثية", "&ge;1.70 mmol/L (150 mg/dL)", "&ge;1.70 ملمول/ل (150 ملغ/دل)"),
        crit("heart", "HDL cholesterol", "الكوليسترول النافع", "&le;1.0 men / &le;1.3 women mmol/L", "&le;1.0 للرجال / &le;1.3 للنساء ملمول/ل")])
    + '<p class="lf-note">%s</p>' % b("Each criterion also counts if the patient is on treatment for it. Add moderate alcohol (140–350 g/week women, 210–420 g/week men) and it becomes MetALD.", "يُحتسب كل معيار أيضًا إذا كان المريض يتعالج منه. ومع الكحول المتوسط (140–350 غ/أسبوع للنساء، و210–420 للرجال) يصبح MetALD."),
    "MASLD equals steatosis plus at least one of five cardiometabolic criteria plus no other cause. Criteria: BMI 25 or more or large waist; fasting glucose 5.6 mmol/L or more, HbA1c 5.7 percent or more, or type 2 diabetes; blood pressure 130/85 or more; triglycerides 1.70 mmol/L or more; HDL 1.0 or less in men, 1.3 or less in women.")

REF_FIGS["cirrhosis"] = fig(
    "Baveno VIII rule of five, and the cirrhosis checklist", "قاعدة الخمسات في Baveno VIII، وقائمة التشمّع",
    scale("Liver stiffness (VCTE)", "صلابة الكبد (VCTE)", [
        ("ok", "&lt;10", "cACLD unlikely", "مرض متقدّم غير مرجّح"),
        ("mid", "10–15", "Suggestive of cACLD", "يوحي بمرض متقدّم"),
        ("stop", "&gt;15", "Highly suggestive of cACLD", "يوحي بقوة بمرض متقدّم"),
        ("dark", "&ge;25", "Rules in CSPH*", "يثبت ارتفاع ضغط بابي هام*")], "kPa")
    + '<p class="lf-note lf-tight">%s</p>' % b("*In viral or alcohol-related disease, and in MASLD with BMI &lt;30. &le;15 kPa with platelets &ge;150 rules out CSPH.", "*في الأمراض الفيروسية والكحولية، وفي MASLD مع مؤشر كتلة &lt;30. و&le;15 مع صفائح &ge;150 ينفي ارتفاع الضغط البابي الهام.")
    + tiles([("scan", "HCC surveillance: ultrasound &plusmn; AFP every 6 months", "مراقبة سرطان الكبد: أشعة صوتية &plusmn; AFP كل 6 أشهر"),
             ("pill", "CSPH: non-selective beta-blocker, carvedilol preferred", "ارتفاع ضغط بابي هام: حاصر بيتا غير انتقائي، ويُفضّل الكارفيديلول"),
             ("needle", "Vaccinate against hepatitis A and B", "التطعيم ضد التهاب الكبد A وB"),
             ("bowl", "Sarcopenia: avoid long fasts, enough protein", "ضمور العضلات: تجنّب الصيام الطويل، وبروتين كافٍ"),
             ("heart", "Keep statins, diabetes care and weight management", "استمر في الستاتينات وعلاج السكري وإدارة الوزن"),
             ("arrow", "First decompensation: transplant assessment", "أول فقدان للمعاوضة: تقييم للزراعة")], "three"),
    "Baveno VIII liver stiffness: below 10 kPa cACLD unlikely, 10 to 15 suggestive, above 15 highly suggestive, 25 or more rules in CSPH in viral, alcohol-related and MASLD with BMI below 30. Checklist: 6-monthly HCC surveillance, carvedilol for CSPH, hepatitis A and B vaccines, protein and no long fasts, continue statins and diabetes care, transplant assessment after first decompensation.")

REF_FIGS["ramadan-clinic"] = fig(
    "Who may fast, and when to break the fast", "من يمكنه الصيام، ومتى يُفطر",
    cols([("ok", "check", "Can usually fast", "يمكنه الصيام عادة",
           [("MASLD without advanced fibrosis", "MASLD دون تليّف متقدّم"), ("Stable liver transplant, after assessment", "زراعة كبد مستقرة، بعد التقييم")]),
          ("mid", "alert", "After assessment, close follow-up", "بعد التقييم ومع متابعة دقيقة",
           [("Advanced fibrosis", "تليّف متقدّم"), ("Compensated (Child–Pugh A) cirrhosis", "تشمّع معاوَض (Child–Pugh A)")]),
          ("stop", "cross", "Advise against / often not", "يُنصح بعدم الصيام / غالبًا لا",
           [("Decompensated (Child–Pugh B/C) cirrhosis", "تشمّع غير معاوَض (Child–Pugh B/C)"), ("HCC on treatment; recent or complicated transplant", "سرطان كبد تحت العلاج؛ زراعة حديثة أو معقّدة")])])
    + '<p class="lf-centre">%s%s</p>' % (ico("alert", "big"), b("Break the fast: glucose &lt;70 or &gt;300 mg/dL (&lt;3.9 or &gt;16.6 mmol/L), or confusion, fainting, GI bleeding or rapid abdominal swelling.", "أفطر فورًا: سكر &lt;70 أو &gt;300 ملغ/دل (&lt;3.9 أو &gt;16.6 ملمول/ل)، أو تشوّش أو إغماء أو نزيف هضمي أو انتفاخ سريع في البطن.")),
    "Can usually fast: MASLD without advanced fibrosis, stable transplant after assessment. After assessment with close follow-up: advanced fibrosis, Child-Pugh A cirrhosis. Advise against: Child-Pugh B or C cirrhosis; often not for HCC on treatment or recent or complicated transplant. Break the fast for glucose below 70 or above 300 mg/dL, confusion, fainting, bleeding or rapid abdominal swelling.")

REF_FIGS["special-groups"] = fig(
    "Special groups at a glance", "الفئات الخاصة في لمحة",
    '<ul class="lf-crit four">%s</ul>' % "".join([
        crit("person", "Children", "الأطفال", "ALT from age 10 with obesity, or overweight plus risk. Abnormal: &gt;22 U/L girls, &gt;26 boys. No FIB-4.", "ALT من عمر 10 مع السمنة، أو زيادة الوزن مع عوامل خطر. غير طبيعي: &gt;22 للبنات و&gt;26 للأولاد. لا FIB-4."),
        crit("scale", "Lean MASLD", "MASLD لدى النحفاء", "BMI &lt;25 (&lt;23 Asian). Same pathway; 3–5% weight loss helps.", "مؤشر كتلة &lt;25 (&lt;23 للآسيويين). المسار نفسه؛ وخسارة 3–5% تفيد."),
        crit("calendar", "Under 35 / 65 and over", "تحت 35 / 65 فأكثر", "Under 35: use elastography. 65+: FIB-4 2.0, NFS 0.12.", "تحت 35: استخدم قياس الصلابة. 65+: FIB-4 عند 2.0 وNFS عند 0.12."),
        crit("cup", "MetALD", "MetALD", "Grams per week and AUDIT-C. Treat alcohol and metabolic risk.", "غرامات أسبوعيًا وAUDIT-C. عالج الكحول والخطر الأيضي معًا.")]),
    "Children: ALT from age 10, abnormal above 22 U/L in girls and 26 in boys, FIB-4 not valid. Lean MASLD: same pathway, 3 to 5 percent weight loss helps. Under 35 use elastography; 65 and over use FIB-4 2.0 and NFS 0.12. MetALD: measure grams per week and treat both causes.")

REF_FIGS["middle-east"] = fig(
    "MASLD in our region", "MASLD في منطقتنا",
    people(4, "<strong>39%</strong> of the general population in MENA", "<strong>39%</strong> من عامة السكان في الشرق الأوسط وشمال أفريقيا", "mid")
    + people(7, "<strong>69%</strong> of people with type 2 diabetes in MENA", "<strong>69%</strong> من مرضى السكري من النوع الثاني في المنطقة", "high")
    + '<ul class="lf-bars pct trend">%s</ul>' % "".join([
        pct_row("MENA, 2008–16", "المنطقة، 2008–16", 35, "mid"), pct_row("MENA, 2017–20", "المنطقة، 2017–20", 46, "hi"),
        pct_row("Saudi adults, 2012", "البالغون في السعودية، 2012", 41, "mid"), pct_row("Saudi adults, 2019", "البالغون في السعودية، 2019", 44, "hi")])
    + '<p class="lf-note">%s</p>' % b("Pooled and modelled estimates (Younossi 2024; Alqahtani 2024). The region produced only about 3% of world MASLD research in 2014–2023.", "تقديرات مجمّعة ونمذجية (Younossi 2024؛ Alqahtani 2024). ولم تنتج المنطقة سوى نحو 3% من أبحاث MASLD عالميًا في 2014–2023."),
    "MASLD affects about 39 percent of the general population and 69 percent of people with type 2 diabetes in the Middle East and North Africa. It rose from 35 percent in 2008 to 2016 to 46 percent in 2017 to 2020. In Saudi adults it rose from 41 percent in 2012 to 44 percent in 2019.")

REF_FIGS["fib4-method"] = fig(
    "FIB-4 at a glance", "FIB-4 في لمحة",
    '<div class="lf-eq"><span class="lf-eqb">%s</span><b aria-hidden="true">÷</b><span class="lf-eqb">%s</span><span class="lf-eqend"><b aria-hidden="true">=</b><span class="lf-eqb res">FIB-4</span></span></div>' % (
        b("Age × AST", "العمر × AST"), b("Platelets × √ALT", "الصفائح × √ALT"))
    + scale("How results are labelled", "كيف تُصنّف النتائج", [
        ("ok", "&lt;1.3", "Low risk (&lt;2.0 if aged 65+)", "خطر منخفض (&lt;2.0 لمن 65 سنة فأكثر)"),
        ("mid", "1.3–2.67", "Indeterminate: second test", "غير حاسم: فحص ثانٍ"),
        ("stop", "&ge;2.67", "High risk", "خطر مرتفع")])
    + '<p class="lf-scale-h">%s</p>' % b("Do not rely on FIB-4 alone when", "لا تعتمد على FIB-4 وحده عند")
    + tiles([("calendar", "Age under 35", "العمر أقل من 35"),
             ("flask", "AST or ALT very high, or acute liver injury", "ارتفاع شديد في AST أو ALT، أو إصابة كبدية حادة"),
             ("drop", "Low platelets for another reason", "نقص الصفائح لسبب آخر"),
             ("scan", "Signs of cirrhosis: a low score does not exclude it", "علامات التشمّع: النتيجة المنخفضة لا تنفيه"),
             ("liver", "Another liver disease", "مرض كبدي آخر"),
             ("person", "Children and pregnancy", "الأطفال والحمل")], "three")
    + '<p class="lf-note">%s</p>' % b("Worked example: age 55, AST 40, ALT 35, platelets 200 → 1.86 → indeterminate.", "مثال: العمر 55، وAST ‏40، وALT ‏35، والصفائح 200 ← 1.86 ← غير حاسم."),
    "FIB-4 equals age times AST, divided by platelets times the square root of ALT. Below 1.3 low risk, or below 2.0 from age 65; 1.3 to 2.67 indeterminate; 2.67 or more high risk. Do not rely on it alone under 35, with very high AST or ALT, low platelets from another cause, signs of cirrhosis, another liver disease, in children or in pregnancy.")

REF_FIGS["nfs-method"] = fig(
    "NFS at a glance", "NFS في لمحة",
    scale("How results are labelled", "كيف تُصنّف النتائج", [
        ("ok", "&lt;−1.455", "Low risk (&lt;0.12 if aged 65+)", "خطر منخفض (&lt;0.12 لمن 65 سنة فأكثر)"),
        ("mid", "−1.455–0.676", "Indeterminate", "غير حاسم"),
        ("stop", "&gt;0.676", "High risk", "خطر مرتفع")])
    + cols([("mid", "plus", "Push the score up", "ترفع النتيجة",
             [("Older age", "العمر الأكبر"), ("Higher BMI", "مؤشر كتلة أعلى"), ("Impaired fasting glucose or diabetes", "اضطراب سكر الصيام أو السكري"), ("Higher AST/ALT ratio", "نسبة AST/ALT أعلى")]),
            ("ok", "check", "Pull the score down", "تخفض النتيجة",
             [("Higher platelets", "صفائح أعلى"), ("Higher albumin", "ألبومين أعلى")])])
    + '<p class="lf-centre">%s%s</p>' % (ico("alert", "big"), b("BMI 35 or more, or diabetes: the score runs high. Confirm with a second-line test.", "مؤشر الكتلة 35 فأكثر أو السكري: ترتفع النتيجة، فأكّدها بفحص من الخط الثاني."))
    + '<p class="lf-note">%s</p>' % b("Also not for under 35, low albumin or platelets from another cause, acute liver injury, children or pregnancy. Worked example: 0.18 → indeterminate.", "ولا يُعتمد أيضًا تحت 35، أو مع نقص الألبومين أو الصفائح لسبب آخر، أو إصابة كبدية حادة، أو للأطفال والحمل. مثال: 0.18 ← غير حاسم."),
    "NFS below minus 1.455 low risk, or below 0.12 from age 65; minus 1.455 to 0.676 indeterminate; above 0.676 high risk. Age, BMI, impaired fasting glucose or diabetes, and the AST to ALT ratio raise the score; platelets and albumin lower it. With BMI 35 or more or diabetes the score runs high, so confirm with a second-line test.")

REF_FIGS["drugs"] = fig(
    "The two approved drugs, and checking resmetirom at 12 months", "الدواءان المعتمدان، ومراجعة الريسميتيروم بعد 12 شهرًا",
    cols([("ok", "pill", "Resmetirom", "الريسميتيروم",
           [("By mouth daily: 80 mg (&lt;100 kg) or 100 mg (&ge;100 kg)", "بالفم يوميًا: 80 ملغ (&lt;100 كغ) أو 100 ملغ (&ge;100 كغ)"),
            ("Weight neutral", "لا تأثير يُذكر على الوزن"),
            ("Watch: clopidogrel, statin dose caps, thyroid tests on levothyroxine", "انتبه: الكلوبيدوغريل، والحد الأعلى لجرعة الستاتين، وفحوص الغدة مع الليفوثيروكسين")]),
          ("ok", "needle", "Semaglutide 2.4 mg", "السيماغلوتايد 2.4 ملغ",
           [("Weekly injection, built up over about 16 weeks", "حقنة أسبوعية، تُرفع تدريجيًا خلال نحو 16 أسبوعًا"),
            ("Weight −10.5% vs −2.0% placebo", "الوزن −10.5% مقابل −2.0% للدواء الوهمي"),
            ("Watch: gallstones, pancreatitis history, muscle loss; not in pregnancy", "انتبه: حصى المرارة، تاريخ التهاب البنكرياس، فقدان العضلات؛ لا يُستخدم في الحمل")])])
    + '<p class="lf-centre">%s%s</p>' % (ico("check", "big"), b("For adults with non-cirrhotic MASH and F2–F3 fibrosis, alongside lifestyle change. Neither is approved for cirrhosis yet.", "للبالغين المصابين بـ MASH دون تشمّع مع تليّف F2–F3، مع تعديل نمط الحياة. ولم يُعتمد أيٌّ منهما للتشمّع بعد."))
    + '<p class="lf-scale-h">%s</p>' % b("Resmetirom: liver tests at 3, 6 and 12 months; response at 12 months with the same test", "الريسميتيروم: تحاليل الكبد بعد 3 و6 و12 شهرًا؛ والاستجابة بعد 12 شهرًا بالفحص نفسه")
    + cols([("ok", "check", "Continue", "استمر",
             [("Stiffness falls &ge;25% (VCTE) or &ge;20% (MRE), or ALT clearly better", "انخفاض الصلابة &ge;25% (VCTE) أو &ge;20% (MRE)، أو تحسّن ALT بوضوح")]),
            ("mid", "alert", "Uncertain", "غير مؤكد",
             [("Small fall, no clear ALT change: re-optimise lifestyle", "انخفاض بسيط دون تغيّر واضح في ALT: حسّن نمط الحياة")]),
            ("stop", "cross", "Stop", "أوقف",
             [("Tests worsen or ALT keeps rising", "تدهور الفحوص أو استمرار ارتفاع ALT"), ("AST or ALT &gt;5× upper limit: liver injury", "AST أو ALT &gt;5 أضعاف الحد الأعلى: إصابة كبدية")])]),
    "Resmetirom: daily tablet, 80 mg below 100 kg or 100 mg at 100 kg or more, weight neutral; watch clopidogrel, statin dose caps and thyroid tests. Semaglutide 2.4 mg: weekly injection built up over 16 weeks, weight minus 10.5 percent; watch gallstones, pancreatitis and muscle loss, not in pregnancy. Both are for non-cirrhotic MASH with F2 to F3 fibrosis. Resmetirom at 12 months: continue if stiffness falls 25 percent or more, uncertain if small change, stop if tests worsen.")

REF_FIGS["landmark-trials"] = fig(
    "The two phase 3 MASH trials: drug vs placebo", "تجربتا المرحلة الثالثة في MASH: الدواء مقابل الوهمي",
    '<p class="lf-scale-h">%s</p>' % b("MASH resolution", "زوال MASH")
    + '<ul class="lf-bars pct">%s</ul>' % "".join([
        pct_row("MAESTRO-NASH: resmetirom 100 mg", "MAESTRO-NASH: ريسمتيروم 100 ملغ", 29.9),
        pct_row("Placebo", "الدواء الوهمي", 9.7, "pl"),
        pct_row("ESSENCE: semaglutide 2.4 mg", "ESSENCE: سيماجلوتايد 2.4 ملغ", 62.9),
        pct_row("Placebo", "الدواء الوهمي", 34.3, "pl")])
    + '<p class="lf-scale-h lf-gap">%s</p>' % b("Fibrosis better by &ge;1 stage", "تحسّن التليّف مرحلة أو أكثر")
    + '<ul class="lf-bars pct">%s</ul>' % "".join([
        pct_row("MAESTRO-NASH: resmetirom 100 mg", "MAESTRO-NASH: ريسمتيروم 100 ملغ", 25.9),
        pct_row("Placebo", "الدواء الوهمي", 14.2, "pl"),
        pct_row("ESSENCE: semaglutide 2.4 mg", "ESSENCE: سيماجلوتايد 2.4 ملغ", 36.8),
        pct_row("Placebo", "الدواء الوهمي", 22.4, "pl")])
    + '<p class="lf-centre">%s%s</p>' % (ico("alert", "big"), b("No trial has yet shown fewer liver events with a MASH drug. Weight loss, by any route, remains the common thread.", "لم تُثبت أي تجربة بعد أن دواءً لـ MASH يقلّل أحداث الكبد. وتبقى خسارة الوزن، بأي طريقة، العامل المشترك."))
    + '<p class="lf-note">%s</p>' % b("MAESTRO-NASH: 52 weeks. ESSENCE: 72 weeks. Do not compare percentages across trials: the patients, endpoints and lengths differ.", "MAESTRO-NASH: ‏52 أسبوعًا. ESSENCE: ‏72 أسبوعًا. لا تقارن النسب بين التجارب، فالمرضى ونقاط النهاية والمدد مختلفة."),
    "MASH resolution: resmetirom 100 mg 29.9 percent vs 9.7 percent placebo in MAESTRO-NASH; semaglutide 2.4 mg 62.9 percent vs 34.3 percent in ESSENCE. Fibrosis better by one stage or more: resmetirom 25.9 vs 14.2 percent; semaglutide 36.8 vs 22.4 percent. No trial has yet shown fewer liver events. Do not compare percentages across trials.")

REF_FIGS["guidelines-compared"] = fig(
    "Where the guidelines agree, and where they differ", "أين تتفق الإرشادات وأين تختلف",
    cols([("ok", "check", "All agree", "تتفق جميعها",
           [("FIB-4 first (1.3 and 2.67)", "FIB-4 أولًا (1.3 و2.67)"), ("Then elastography", "ثم قياس المرونة"), ("Stiffness &lt;8 kPa is low risk", "الصلابة &lt;8 كيلوباسكال خطر منخفض")]),
          ("mid", "liver", "Names differ", "تختلف الأسماء",
           [("MASLD: EASL–EASD–EASO, AASLD, global consensus, Saudi consensus", "MASLD: ‏EASL–EASD–EASO وAASLD والإجماع العالمي والإجماع السعودي"), ("MAFLD: APASL, Chinese, Egyptian", "MAFLD: ‏APASL والصينية والمصرية"), ("The patients are largely the same", "المرضى متقاربون إلى حد كبير")]),
          ("mid", "pill", "Differ most on drugs", "أكثر ما تختلف فيه الأدوية",
           [("How to select patients for resmetirom", "كيفية اختيار المرضى للريسميتيروم"), ("Whether vitamin E counts as liver treatment", "هل يُعدّ فيتامين E علاجًا للكبد"), ("Whether pioglitazone counts as liver treatment", "هل يُعدّ البيوغليتازون علاجًا للكبد")])])
    + '<p class="lf-note">%s</p>' % b("The Saudi consensus sends 8–12 kPa to a specialist; EASL and AASLD treat it as a grey zone. From age 65 use the FIB-4 rule-out cut-off of 2.0. Always check the full guideline and your local drug approvals.", "يحيل الإجماع السعودي فئة 8–12 كيلوباسكال إلى المختص، بينما تعدّها EASL وAASLD منطقة رمادية. ومن عمر 65 استخدم حد الاستبعاد 2.0 لـ FIB-4. وراجع دائمًا الإرشادات كاملة وموافقات الأدوية المحلية."),
    "All guidelines agree on FIB-4 first at 1.3 and 2.67, then elastography, with stiffness below 8 kPa as low risk. Names differ: MASLD in EASL, AASLD, the global and Saudi consensus; MAFLD in APASL, Chinese and Egyptian guidelines. They differ most on drugs: selecting patients for resmetirom, and whether vitamin E or pioglitazone count as liver treatment.")

REF_FIGS["case-2027-01"] = fig(
    "Mr A at a glance", "السيد أ في لمحة",
    '<ul class="lf-crit">%s</ul>' % "".join([
        crit("person", "Age 48", "العمر 48", "Feels well", "يشعر بأنه بخير"),
        crit("drop", "Type 2 diabetes, 6 years", "سكري النوع الثاني، 6 سنوات", "Metformin 1 g twice daily; gliclazide MR 60 mg in the morning", "ميتفورمين 1 غ مرتين يوميًا؛ جليكلازيد MR ‏60 ملغ صباحًا"),
        crit("weight", "BMI 31", "مؤشر الكتلة 31", "HbA1c 7.6%", "السكر التراكمي 7.6%"),
        crit("scan", "Fatty liver", "كبد دهني", "On ultrasound last year", "بالموجات فوق الصوتية العام الماضي"),
        crit("flask", "Bloods today", "تحاليل اليوم", "AST 45, ALT 40 U/L; platelets 180 × 10⁹/L", "AST ‏45، وALT ‏40 وحدة/ل؛ الصفائح 180 × 10⁹/ل")])
    + '<p class="lf-centre">%s%s</p>' % (ico("moon", "big"), b("Ramadan starts in 8 weeks. He asks: \"Can I fast with fatty liver?\"", "يبدأ رمضان بعد 8 أسابيع. ويسأل: \"هل أستطيع الصيام مع الكبد الدهني؟\"")),
    "Mr A is 48 and feels well. Type 2 diabetes for 6 years on metformin 1 g twice daily and gliclazide MR 60 mg in the morning. BMI 31, HbA1c 7.6 percent. Fatty liver on ultrasound last year. Today AST 45, ALT 40, platelets 180. Ramadan starts in 8 weeks and he asks whether he can fast with fatty liver.")



# ---------- Learning modules: MOD_FIGS[(module slug, section id)], shown under that section's heading ----------

MOD_FIGS = {}

MOD_FIGS[("drug-treatment", "who")] = fig(
    "Who can start a MASH drug: non-invasive bands (AASLD)", "من يمكنه بدء دواء MASH: الحدود غير الجراحية (AASLD)",
    scale("VCTE liver stiffness", "صلابة الكبد VCTE", [
        ("ok", "8–15", "Treat: F2–F3 likely", "عالِج: F2–F3 مرجّح"),
        ("mid", "15–20", "Specialist decision, after cirrhosis is excluded", "قرار المختص بعد استبعاد التشمّع"),
        ("stop", "&gt;20", "Do not start: cirrhosis likely", "لا تبدأ: التشمّع مرجّح")], "kPa")
    + scale("MR elastography", "مرونة الكبد بالرنين", [
        ("ok", "3.1–4.4", "Treat", "عالِج"), ("mid", "4.4–5.0", "Specialist decision", "قرار المختص"), ("stop", "&gt;5.0", "Do not start", "لا تبدأ")], "kPa")
    + scale("ELF", "ELF", [
        ("ok", "9.2–10.5", "Treat", "عالِج"), ("mid", "10.5–11.3", "Specialist decision", "قرار المختص"), ("stop", "&gt;11.3", "Do not start", "لا تبدأ")])
    + '<p class="lf-note">%s</p>' % b("No biopsy needed. Steatosis alone or F0–F1: lifestyle and metabolic care, not a liver drug. FIB-4 alone must not decide treatment.", "لا حاجة للخزعة. التشحّم وحده أو F0–F1: نمط الحياة وعلاج الخطر الأيضي لا دواء للكبد. ولا يقرّر FIB-4 وحده العلاج."),
    "AASLD bands for MASH drug eligibility. VCTE 8 to 15 kPa treat, 15 to 20 specialist decision, above 20 do not start. MRE 3.1 to 4.4 treat, 4.4 to 5.0 specialist, above 5.0 do not start. ELF 9.2 to 10.5 treat, 10.5 to 11.3 specialist, above 11.3 do not start.")

MOD_FIGS[("drug-treatment", "choosing")] = fig(
    "Semaglutide or resmetirom?", "سيماغلوتايد أم ريسميتيروم؟",
    cols([("ok", "needle", "Points to semaglutide 2.4 mg", "يرجّح سيماغلوتايد 2.4 ملغ",
           [("Obesity", "السمنة"), ("Type 2 diabetes", "السكري من النوع الثاني"), ("Established cardiovascular disease (SELECT)", "مرض قلبي وعائي قائم (SELECT)")]),
          ("ok", "pill", "Points to resmetirom", "يرجّح ريسميتيروم",
           [("Not overweight", "لا زيادة في الوزن"), ("Cannot tolerate a GLP-1 drug", "لا يتحمّل أدوية GLP-1"), ("Still F2–F3 despite a GLP-1 drug", "ما زال F2–F3 رغم دواء GLP-1")]),
          ("mid", "alert", "Weighs against resmetirom", "يرجّح عدم استخدام ريسميتيروم",
           [("Needs a high-dose statin or clopidogrel", "يحتاج ستاتين بجرعة عالية أو كلوبيدوغريل"), ("Untreated thyroid disease", "مرض درقي غير معالَج")])])
    + '<p class="lf-note">%s</p>' % b("No head-to-head trial. Starting both together is not advised as first-line treatment (EASL–EASD–EASO 2026).", "لا توجد مقارنة مباشرة. ولا يُنصح ببدء الدواءين معًا كخط أول (EASL–EASD–EASO 2026)."),
    "Obesity, type 2 diabetes or cardiovascular disease point to semaglutide. Not overweight, GLP-1 intolerance or persistent F2 to F3 on a GLP-1 point to resmetirom. High-dose statin, clopidogrel or untreated thyroid disease weigh against resmetirom.")

MOD_FIGS[("lifestyle-prescription", "targets")] = fig(
    "Weight-loss targets (EASL–EASD–EASO 2024)", "أهداف خسارة الوزن (EASL–EASD–EASO 2024)",
    '<ol class="lf-stairs">%s</ol>' % "".join(
        '<li class="s%d"><b dir="ltr">%s</b><span>%s</span></li>' % (i, pct, b(en, ar)) for i, (pct, en, ar) in enumerate([
            ("&ge;5%", "Less liver fat", "دهون أقل في الكبد"),
            ("7–10%", "Less inflammation (MASH)", "التهاب أقل (MASH)"),
            ("&ge;10%", "Fibrosis improves", "تحسّن التليّف")], 1))
    + '<p class="lf-note">%s</p>' % b("Weight regain is the rule: at most 1 in 10 reach effective weight loss at one year.", "استعادة الوزن هي القاعدة: لا يحقق خسارة فعالة بعد سنة سوى 1 من كل 10 على الأكثر."),
    "At least 5 percent weight loss reduces liver fat, 7 to 10 percent reduces inflammation, and at least 10 percent improves fibrosis.")

MOD_FIGS[("lifestyle-prescription", "activity")] = fig(
    "The activity prescription", "وصفة النشاط البدني",
    tiles([("walk", "&gt;150 min a week of moderate activity", "&gt;150 دقيقة أسبوعيًا من النشاط المعتدل"),
           ("pulse", "or 75 min a week of vigorous activity", "أو 75 دقيقة أسبوعيًا من النشاط القوي"),
           ("weight", "Add resistance work: body weight or bands", "أضف تمارين المقاومة: وزن الجسم أو الأحزمة المطاطية"),
           ("couch", "Less sitting time", "وقت جلوس أقل")], "four")
    + '<p class="lf-note">%s</p>' % b("Exercise lowers liver fat even without weight loss. Start from what the patient does now; walk in cool hours or indoors.", "الرياضة تقلل دهون الكبد حتى دون خسارة الوزن. ابدأ مما يفعله المريض الآن، والمشي في الساعات الباردة أو داخل المباني."),
    "More than 150 minutes a week of moderate or 75 minutes of vigorous activity, plus resistance training and less sitting. Exercise lowers liver fat even without weight loss.")

MOD_FIGS[("diabetes-clinic", "drugs")] = fig(
    "Glucose-lowering drugs when MASLD is present (global consensus 2025)", "أدوية خفض السكر مع MASLD (الإجماع العالمي 2025)",
    cols([("ok", "check", "Preferred", "مفضّلة",
           [("GLP-1 receptor agonists", "منبّهات مستقبل GLP-1"), ("Co-agonists such as tirzepatide (EASL)", "المنبّهات المزدوجة مثل تيرزيباتايد (EASL)")]),
          ("mid", "alert", "For diabetes, not as MASH treatment", "للسكري، لا كعلاج لـ MASH",
           [("Pioglitazone", "البيوغليتازون"), ("SGLT2 inhibitors (heart and kidney)", "مثبطات SGLT2 (القلب والكلى)"), ("DPP-4 inhibitors", "مثبطات DPP-4")]),
          ("stop", "cross", "Not preferred", "غير مفضّلة",
           [("Metformin (do not stop it in compensated cirrhosis)", "الميتفورمين (لا توقفه في التشمّع المعاوَض)"), ("Insulin", "الإنسولين"), ("Sulfonylureas", "السلفونيل يوريا")])])
    + '<p class="lf-note">%s</p>' % b("Guidelines disagree on pioglitazone: AASLD and the Saudi consensus support it in selected patients. GLP-1 plus insulin or a sulfonylurea: plan dose reductions.", "تختلف الإرشادات حول البيوغليتازون: تدعمه AASLD والإجماع السعودي لمرضى مختارين. ومع GLP-1 والإنسولين أو السلفونيل يوريا: خطّط لتقليل الجرعات."),
    "Preferred: GLP-1 receptor agonists and co-agonists such as tirzepatide. For diabetes but not as MASH treatment: pioglitazone, SGLT2 inhibitors, DPP-4 inhibitors. Not preferred: metformin, insulin, sulfonylureas.")

MOD_FIGS[("diabetes-clinic", "workflow")] = fig(
    "The diabetes clinic workflow", "مسار عيادة السكري",
    flow([("drop", "Type 2 diabetes or prediabetes", "السكري من النوع الثاني أو مقدماته", "Alcohol &le;20 g/day women, &le;30 men", "كحول &le;20 غ/يوم للنساء، و&le;30 للرجال", ""),
          ("flask", "Yearly AST, ALT, platelets", "AST وALT والصفائح سنويًا", "Automatic FIB-4 from the lab", "FIB-4 آلي من المختبر", ""),
          ("pulse", "Read FIB-4", "اقرأ FIB-4", "Then act on the result", "ثم تصرّف حسب النتيجة", "")])
    + cols([("ok", "check", "&lt;1.3 (&lt;2.0 at 65+)", "&lt;1.3 (&lt;2.0 من 65)", [("Repeat in 1–2 years", "أعد بعد 1–2 سنة")]),
            ("mid", "scan", "Indeterminate", "غير حاسم", [("VCTE or ELF", "VCTE أو ELF")]),
            ("stop", "arrow", "&ge;2.67 or high second test", "&ge;2.67 أو فحص ثانٍ مرتفع", [("Refer to hepatology", "الإحالة إلى طبيب الكبد")])])
    + '<p class="lf-note">%s</p>' % b("For everyone: statin, blood pressure, kidneys and drug choice. A UK pathway found five times more advanced disease and cut unnecessary referrals by 81%.", "للجميع: ستاتين، وضغط الدم، والكلى، واختيار الدواء. ووجد مسار بريطاني المرض المتقدّم بخمسة أضعاف وقلّل الإحالات غير الضرورية بنسبة 81%."),
    "Adults with type 2 diabetes or prediabetes have yearly AST, ALT and platelets with automatic FIB-4. Below 1.3, or 2.0 at 65 and over, repeat in 1 to 2 years. Indeterminate: VCTE or ELF. 2.67 or more, or a high second test: refer to hepatology.")

MOD_FIGS[("cirrhosis-care", "portal")] = fig(
    "Portal hypertension in compensated disease", "ارتفاع ضغط الوريد البابي في المرض المعاوَض",
    cols([("ok", "check", "Rule out CSPH", "نفي الضغط البابي الهام",
           [("Stiffness &le;15 kPa and platelets &ge;150", "صلابة &le;15 وصفائح &ge;150")]),
          ("ok", "scan", "Skip screening endoscopy", "تجاوز تنظير الفحص",
           [("Stiffness &lt;20 kPa and platelets &ge;150", "صلابة &lt;20 وصفائح &ge;150"), ("Repeat TE and platelets every year", "أعد الصلابة والصفائح كل سنة")]),
          ("stop", "alert", "Rule in CSPH", "إثبات الضغط البابي الهام",
           [("Stiffness &ge;25 kPa, only if BMI &lt;30", "صلابة &ge;25، فقط إذا كان مؤشر الكتلة &lt;30")])])
    + '<p class="lf-centre">%s%s</p>' % (ico("pill", "big"), b("CSPH present: a non-selective beta-blocker, carvedilol preferred. If tolerated, no endoscopy is needed first.", "عند وجود ضغط بابي هام: حاصر بيتا غير انتقائي، ويُفضّل الكارفيديلول. وإن تحمّله المريض فلا حاجة للتنظير أولًا.")),
    "Stiffness 15 kPa or less with platelets 150 or more rules out CSPH. Below 20 kPa with platelets 150 or more, skip screening endoscopy and repeat yearly. 25 kPa or more rules in CSPH only if BMI is below 30. With CSPH, start a non-selective beta-blocker, carvedilol preferred.")

MOD_FIGS[("cirrhosis-care", "drugs")] = fig(
    "Metabolic drugs by stage of cirrhosis (EASL–EASD–EASO 2024)", "الأدوية الأيضية حسب مرحلة التشمّع (EASL–EASD–EASO 2024)",
    cols([("ok", "check", "Compensated (Child-Pugh A)", "معاوَض (Child-Pugh A)",
           [("Statin: per cardiovascular risk", "ستاتين: حسب الخطر القلبي"), ("Metformin: yes, if kidneys are fine", "ميتفورمين: نعم إذا كانت الكلى سليمة"),
            ("GLP-1 RA: yes, for its indication", "منبّهات GLP-1: نعم لدواعيها"), ("SGLT2 inhibitor: yes", "مثبطات SGLT2: نعم")]),
          ("stop", "alert", "Child-Pugh B or decompensated", "Child-Pugh B أو غير معاوَض",
           [("Statin: caution, avoid high doses", "ستاتين: حذر، وتجنّب الجرعات العالية"), ("Metformin: no", "ميتفورمين: لا"),
            ("SGLT2 inhibitor: yes in Child-Pugh B", "مثبطات SGLT2: نعم في Child-Pugh B"), ("Sulfonylurea: avoid", "السلفونيل يوريا: تجنّبها"),
            ("Insulin: preferred", "الإنسولين: مفضّل")])]),
    "Compensated cirrhosis: statin per cardiovascular risk, metformin if kidneys are fine, GLP-1 receptor agonists and SGLT2 inhibitors yes. Child-Pugh B or decompensated: statin with caution, no metformin, SGLT2 inhibitors in Child-Pugh B, avoid sulfonylureas, insulin preferred.")

MOD_FIGS[("cirrhosis-care", "pain")] = fig(
    "Painkillers in cirrhosis", "المسكّنات في التشمّع",
    cols([("ok", "check", "First choice", "الخيار الأول",
           [("Paracetamol, 2–3 g a day for long-term use", "الباراسيتامول، 2–3 غ يوميًا للاستخدام الطويل")]),
          ("mid", "alert", "Use with care", "بحذر",
           [("Opioids: low dose, immediate release, always with a laxative", "الأفيونات: جرعة منخفضة، سريعة المفعول، ومع ملين دائمًا"),
            ("Nerve pain: gabapentin or pregabalin", "ألم الأعصاب: غابابنتين أو بريغابالين")]),
          ("stop", "cross", "Avoid", "تجنّب",
           [("NSAIDs: ibuprofen, diclofenac, naproxen", "مضادات الالتهاب: إيبوبروفين، ديكلوفيناك، نابروكسين"), ("Kidney injury, hepatorenal syndrome, GI bleeding", "إصابة الكلى، والمتلازمة الكبدية الكلوية، والنزيف الهضمي")])])
    + '<p class="lf-note">%s</p>' % b("Ask about over-the-counter anti-inflammatory drugs at every visit.", "اسأل عن مضادات الالتهاب التي تُشترى دون وصفة في كل زيارة."),
    "First choice paracetamol, 2 to 3 grams a day long term. Use opioids at low doses with a laxative; gabapentin or pregabalin for nerve pain. Avoid NSAIDs because of kidney injury, hepatorenal syndrome and bleeding.")


# Lipids Module 1 is English-only (the Arabic page shows it in English too), so its figures are English on both.
def _e(x):
    return (x, x)


MOD_FIGS[("lipids-language", "particle")] = fig(
    *_e("From the gut and the liver to the artery wall"),
    flow([("bowl", *_e("Chylomicron"), *_e("Gut, apoB-48. Too large for the artery wall; very high: pancreatitis"), "mid"),
          ("liver", *_e("VLDL"), *_e("Liver, apoB-100. Triglyceride-rich"), ""),
          ("arrow", *_e("IDL"), *_e("apoB-100, apoE"), ""),
          ("alert", *_e("LDL"), *_e("apoB-100. The main driver of atherosclerosis"), "stop")])
    + '<p class="lf-centre">%s%s</p>' % (ico("heart", "big heart"), b(*_e("Particles smaller than about 70 nm (remnants, IDL, LDL, Lp(a)) can cross the endothelium and be trapped. One apoB per particle, so apoB counts them."))),
    "Chylomicrons from the gut carry apoB-48 and are too large for the artery wall but cause pancreatitis when very high. The liver makes VLDL with apoB-100, which becomes IDL and then LDL, the main driver of atherosclerosis. Particles under about 70 nm can be trapped in the artery wall.")

MOD_FIGS[("lipids-language", "report")] = fig(
    *_e("Reading a lipid report: the rules"),
    tiles([("flask", *_e("Cholesterol: mmol/L &times; 38.67 = mg/dL")),
           ("flask", *_e("Triglycerides: mmol/L &times; 88.6 = mg/dL")),
           ("fat", *_e("Non-HDL-C = total cholesterol &minus; HDL-C")),
           ("pulse", *_e("Friedewald LDL-C = TC &minus; HDL-C &minus; TG/5 (mg/dL)")),
           ("alert", *_e("TG &gt;400 mg/dL: use non-HDL-C, apoB or direct LDL-C")),
           ("dna", *_e("Lp(a): measure at least once in adult life"))], "three"),
    "Cholesterol in mmol/L times 38.67 gives mg/dL; triglycerides times 88.6. Non-HDL-C is total cholesterol minus HDL-C. Friedewald LDL-C is total cholesterol minus HDL-C minus triglycerides over 5. Above 400 mg/dL triglycerides use non-HDL-C, apoB or direct LDL-C. Measure Lp(a) at least once.")


# Bowel Health Module 1 is English-only, so its figures are English on both language pages.
MOD_FIGS[("bowel-understanding", "physiology")] = fig(
    *_e("Three patterns of constipation"),
    cols([("ok", "check", *_e("Normal transit"), [_e("Transit and evacuation normal on testing; symptoms are real"), _e("Commonest; often overlaps with IBS-C"), _e("Diet, laxatives, secretagogues")]),
          ("mid", "clock", *_e("Slow transit"), [_e("Fewer propulsive contractions"), _e("Infrequent urge; little response to fibre"), _e("Osmotic and stimulant laxatives, prucalopride")]),
          ("stop", "alert", *_e("Defecation disorder"), [_e("Pelvic floor fails to relax, or contracts, when straining"), _e("Prolonged straining, digital help, abnormal rectal exam"), _e("Biofeedback; laxatives alone often fail")])]),
    "Normal-transit constipation is commonest and responds to diet, laxatives and secretagogues. Slow-transit constipation has few urges and responds to osmotic and stimulant laxatives or prucalopride. Defecation disorders need biofeedback.",
    "lk")

MOD_FIGS[("bowel-understanding", "bristol")] = fig(
    *_e("Bristol Stool Form Scale: what the type means"),
    scale(*_e("Stool type"), [
        ("mid", "1–2", *_e("Hard lumps or lumpy sausage: slow transit")),
        ("ok", "3–4", *_e("Sausage with cracks, or smooth and soft: normal")),
        ("mid", "5", *_e("Soft blobs: tending to fast")),
        ("stop", "6–7", *_e("Mushy or watery: fast transit"))])
    + '<p class="lf-note">%s</p>' % b(*_e("Stool form reflects transit better than frequency. Ask for a one- to two-week diary of type, frequency, straining and laxative use.")),
    "Bristol types 1 and 2 mean slow transit, 3 and 4 normal, 5 tending to fast, and 6 and 7 fast transit.",
    "lk")


# Obesity Medicine Module 1 is English-only, so its figures are English on both language pages.
def _sc(label, segs):
    return scale(label, label, [(t, r, m, m) for t, r, m in segs])


MOD_FIGS[("obesity-disease", "bmi")] = fig(
    *_e("BMI classes in adults (NICE NG246)"),
    _sc("Most adults (kg/m&sup2;)", [
        ("ok", "18.5–24.9", "Healthy weight"), ("mid", "25–29.9", "Overweight"), ("stop", "&ge;30", "Obesity")])
    + _sc("Middle Eastern, South Asian, Chinese, other Asian, Black African or African-Caribbean background (kg/m&sup2;)", [
        ("ok", "18.5–22.9", "Healthy weight"), ("mid", "23–27.4", "Overweight"), ("stop", "&ge;27.5", "Obesity")])
    + '<p class="lf-note">%s</p>' % b(*_e("Obesity classes: 1 is 30–34.9, 2 is 35–39.9, 3 is 40 or more. For surgery referral and weight-management medicines, thresholds are usually 2.5 kg/m&sup2; lower in these groups. BMI is a screen: interpret it with caution with high muscle mass and from age 65.")),
    "For most adults, healthy weight is a BMI of 18.5 to 24.9, overweight 25 to 29.9 and obesity 30 or more. For people of Middle Eastern, South Asian, Chinese, other Asian, Black African or African-Caribbean background: 18.5 to 22.9, 23 to 27.4, and 27.5 or more.",
    "lk")

MOD_FIGS[("obesity-disease", "whtr")] = fig(
    *_e("Waist-to-height ratio"),
    '<p class="lf-centre">%s%s</p>' % (ico("person", "big"), b(*_e("Keep your waist to less than half your height.")))
    + _sc("Waist &divide; height", [
        ("ok", "0.4–0.49", "Healthy central adiposity"),
        ("mid", "0.5–0.59", "Increased central adiposity: increased health risk"),
        ("stop", "&ge;0.6", "High central adiposity: further increased risk")])
    + '<p class="lf-note">%s</p>' % b(*_e("For adults with a BMI below 35, and children from age 5. Measure midway between the lowest rib and the top of the hip bone, after breathing out normally.")),
    "A waist-to-height ratio of 0.4 to 0.49 is healthy, 0.5 to 0.59 means increased health risk, and 0.6 or more further increased risk. Keep your waist to less than half your height.",
    "lk")

MOD_FIGS[("obesity-disease", "staging")] = fig(
    *_e("Edmonton Obesity Staging System"),
    _sc("Stage", [
        ("ok", "0", "No risk factors, symptoms or limitations"),
        ("ok", "1", "Subclinical risk factors or mild symptoms"),
        ("mid", "2", "Established disease: type 2 diabetes, hypertension, sleep apnoea"),
        ("stop", "3", "End-organ damage"),
        ("dark", "4", "Severe, potentially end-stage disability")])
    + '<p class="lf-centre">%s%s</p>' % (ico("scale", "big"), b(*_e("A person at stage 2 with a BMI of 32 may need treatment more urgently than a person at stage 0 with a BMI of 38."))),
    "Edmonton stage 0 has no risk factors, stage 1 subclinical risk factors or mild symptoms, stage 2 established disease, stage 3 end-organ damage, and stage 4 severe disability. Stage guides priority more than BMI.",
    "lk")

MOD_FIGS[("obesity-disease", "burden")] = fig(
    *_e("The global and regional picture"),
    tiles([("person", *_e("2021: 1.00 billion men and 1.11 billion women aged 25+ with overweight or obesity")),
           ("pulse", *_e("Since 1990: obesity up 155% in men and 105% in women")),
           ("calendar", *_e("By 2050: more than half of all adults forecast to have overweight or obesity")),
           ("alert", *_e("North Africa and the Middle East: fastest rise; obesity more than tripled in men, more than doubled in women"))], "four"),
    "In 2021, 1.00 billion men and 1.11 billion women aged 25 and over had overweight or obesity. Obesity rose 155 percent in men and 105 percent in women since 1990. North Africa and the Middle East had the fastest rise.",
    "lk")


# GI and microbiome modules are English-only, so their figures are English on both language pages.
# Each adds something the module's own picture slides do not already show.
def _col(tone, icon, head, rows):
    return (tone, icon, head, head, [(r, r) for r in rows])


def _steps(items):
    return flow([(i, h, h, s, s, t) for i, h, s, t in items])


def _tl(items, cls="three"):
    return tiles([(i, t, t) for i, t in items], cls)


def _note(text):
    return '<p class="lf-note">%s</p>' % b(text, text)


def _centre(icon, text):
    return '<p class="lf-centre">%s%s</p>' % (ico(icon, "big"), b(text, text))


MOD_FIGS[("gi-microbiome-science", "how-big-is-it")] = fig(
    *_e("The gut microbiome in numbers"),
    _tl([("person", "About 38 trillion bacteria in a reference adult: roughly the same number as human cells, not ten times more"),
         ("bowl", "Most gut microbes live in the colon (large bowel)"),
         ("dna", "Millions of microbial genes: far more than our own")]),
    "A reference adult carries about 38 trillion bacteria, roughly the same number as human cells. Most live in the colon, and together they carry millions of genes, far more than our own.",
    "lk")

MOD_FIGS[("gi-microbiome-science", "what-can-we-measure-and-what-can-t-we")] = fig(
    *_e("A stool microbiome test: what it can and cannot tell you"),
    cols([_col("ok", "check", "What it does", [
              "Reads bacterial DNA in stool: one marker gene (16S) or all the DNA (shotgun metagenomics)",
              "Describes the stool on one day"]),
          _col("stop", "cross", "What it cannot do", [
              "Show the microbes on the gut wall, which can differ",
              "Stay stable: it changes with meals, medicines and illness",
              "Compare with an agreed 'normal' microbiome: there is none yet",
              "Diagnose a disease or choose a treatment (expert consensus 2025)"])]),
    "A stool microbiome test reads bacterial DNA and describes the stool on one day. It cannot show the gut wall, it changes day to day, there is no agreed normal, and it is not for routine diagnosis or treatment choice.",
    "lk")

MOD_FIGS[("gi-not-every-symptom", "ibs-is-a-positive-diagnosis-but-only-whe")] = fig(
    *_e("When it is safe to call it IBS"),
    _steps([("pulse", "Typical symptoms", "Pain at least 1 day a week for 3 months, with 2 of: linked to stools, change in frequency, change in form", ""),
            ("calendar", "Long enough", "Symptoms started at least 6 months ago", ""),
            ("alert", "No alarm features", "For example night-time diarrhoea, weight loss, low iron", "mid"),
            ("flask", "Simple tests normal", "Blood count, CRP, celiac serology; calprotectin if diarrhoea", "ok")])
    + _centre("check", "Then IBS is a positive diagnosis, not a diagnosis of exclusion after endless tests (BSG 2021)."),
    "IBS can be diagnosed positively when Rome IV symptoms have lasted long enough, there are no alarm features, and a blood count, CRP, celiac serology and, with diarrhoea, calprotectin are normal.",
    "lk")

MOD_FIGS[("gi-tests", "celiac-disease-easy-to-miss-easy-to-test")] = fig(
    *_e("Testing for celiac disease (ACG 2023)"),
    _steps([("bread", "Still eating gluten", "Off gluten, the test can be falsely normal", "mid"),
            ("flask", "tTG-IgA plus total IgA", "Ordered together", ""),
            ("alert", "Low total IgA?", "tTG-IgA can be falsely negative: use an IgG-based test", "mid"),
            ("scan", "Positive in an adult", "Confirm with endoscopy and duodenal biopsies", "ok")])
    + _note("In one study of 1,167 healthy Saudi teenagers, about 1 in 45 had positive celiac blood tests. Celiac disease can look exactly like IBS."),
    "Test for celiac disease while the patient is still eating gluten, with tTG-IgA plus total IgA. If total IgA is low, use an IgG-based test. In adults, confirm a positive result with duodenal biopsies.",
    "lk")

MOD_FIGS[("gi-red-flags-referral", "how-urgent")] = fig(
    *_e("How urgent is the referral?"),
    scale("Level", "Level", [
        ("ok", "Routine", "Symptoms that do not settle after good first-line care, with no red flags", "Symptoms that do not settle after good first-line care, with no red flags"),
        ("mid", "Urgent", "Days to a few weeks, local fast-track: weight loss, anaemia, blood in stool, very high calprotectin, suspected cancer", "Days to a few weeks, local fast-track: weight loss, anaemia, blood in stool, very high calprotectin, suspected cancer"),
        ("stop", "Emergency", "Same day, emergency department: heavy bleeding, fainting, severe pain, bowel blockage, high fever with bloody diarrhoea", "Same day, emergency department: heavy bleeding, fainting, severe pain, bowel blockage, high fever with bloody diarrhoea")])
    + _centre("alert", "Diet and probiotics must never delay the work-up of a red flag."),
    "Routine referral for symptoms that do not settle without red flags. Urgent, within days to weeks, for weight loss, anaemia, blood in stool, very high calprotectin or suspected cancer. Emergency, the same day, for heavy bleeding, fainting, severe pain, blockage or high fever with bloody diarrhoea.",
    "lk")

MOD_FIGS[("gi-probiotics", "how-a-gastroenterologist-runs-a-probioti")] = fig(
    *_e("A simple probiotic trial"),
    _steps([("scan", "Diagnose first", "Rule out red flags", ""),
            ("pill", "One product, trial dose", "Identifiable, with evidence for this condition", ""),
            ("check", "One goal", "Agreed with the patient, such as less pain or less bloating", "ok"),
            ("calendar", "Review at 4–12 weeks", "Stop if there is no clear benefit; do not add a second product", "mid")]),
    "Diagnose first, choose one identifiable product with evidence at the trial dose, agree one goal, review at about 4 weeks and no later than 12, and stop if there is no clear benefit.",
    "lk")

MOD_FIGS[("gi-probiotics", "when-to-avoid-probiotics")] = fig(
    *_e("When to avoid probiotics"),
    _tl([("alert", "Critically ill patients, such as those in intensive care"),
         ("needle", "Patients with central venous lines"),
         ("cross", "Patients with severe immune suppression")])
    + _note("Probiotic organisms matching the product taken have been found in the blood of some ICU patients, and Saccharomyces bloodstream infections are reported. Rare, but serious."),
    "Avoid probiotics in critically ill patients, in patients with central venous lines and in severe immune suppression. Bloodstream infections with the product's organisms are rare but serious.",
    "lk")

MOD_FIGS[("gi-gut-liver-axis", "the-words-what-is-masld")] = fig(
    *_e("MASLD in one line"),
    '<div class="lf-eq"><span class="lf-eqb">%s</span><b aria-hidden="true">+</b><span class="lf-eqb">%s</span><span class="lf-eqend"><b aria-hidden="true">=</b><span class="lf-eqb res">MASLD</span></span></div>' % (
        b("Fat in the liver (steatosis)", "Fat in the liver (steatosis)"),
        b("At least 1 cardiometabolic risk factor", "At least 1 cardiometabolic risk factor"))
    + _note("Risk factors: overweight, diabetes or prediabetes, high blood pressure, abnormal blood lipids. MASLD replaced NAFLD in 2023. MASH is the inflamed form and can lead to fibrosis and cirrhosis. About 30% of adults worldwide."),
    "Fat in the liver plus at least one cardiometabolic risk factor equals MASLD. About 30 percent of adults worldwide have it.",
    "lk")

MOD_FIGS[("gi-gut-liver-axis", "what-really-helps-in-masld-today")] = fig(
    *_e("What really helps in MASLD today"),
    _tl([("weight", "Weight loss: 7–10% improves liver fat and inflammation; 10% or more can improve fibrosis"),
         ("leaf", "Mediterranean-style diet rich in fibre; limit sugary drinks, ultra-processed food and alcohol"),
         ("walk", "Activity, and control of diabetes, blood pressure and lipids"),
         ("scan", "Fibrosis assessment: FIB-4 1.3–2.67 is indeterminate, so the next step is elastography"),
         ("pill", "Medicines for MASH with moderate to advanced fibrosis: a liver specialist decides"),
         ("cross", "Not a 'detox' probiotic: not among the recommended treatments (EASL–EASD–EASO 2024)")]),
    "Weight loss of 7 to 10 percent, a fibre-rich Mediterranean diet, activity and metabolic control help MASLD. An indeterminate FIB-4 of 1.3 to 2.67 needs elastography. Probiotics are not among the recommended treatments.",
    "lk")
