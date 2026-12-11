# -*- coding: utf-8 -*-
"""
MLA Evidence & Reference Library (English + Arabic labels).

One page, evidence.html, that groups the papers the Academy already cites into six
categories, each with a cover picture drawn in code (no photo, no licence issue).

Every paper here must already exist in a SOURCES table (content/ref.py, learn.py, ...),
where its full citation and DOI link were checked on PubMed. This file adds only the
year, the journal and the evidence type. To add a paper: put its citation in ref.py
SOURCES first, then add one line below.

Entry:  (source key, year, journal, kind)   kind = a key of KINDS
Newest first inside each category is applied by build.py.
"""

UPDATED = "2026-12-12"

# Evidence type labels (English, Arabic)
KINDS = {
    "guideline":  ("Guideline", "إرشادات سريرية"),
    "guidance":   ("Practice guidance", "توجيهات الممارسة"),
    "consensus":  ("Consensus statement", "بيان إجماع"),
    "pathway":    ("Clinical care pathway", "مسار رعاية سريرية"),
    "standards":  ("Standards of care", "معايير الرعاية"),
    "rct":        ("Randomised trial", "تجربة عشوائية"),
    "cohort":     ("Cohort study", "دراسة أترابية"),
    "prospective": ("Prospective study", "دراسة استباقية"),
    "meta":       ("Systematic review and meta-analysis", "مراجعة منهجية وتحليل تجميعي"),
    "ipd":        ("Individual-patient-data meta-analysis", "تحليل تجميعي لبيانات المرضى الفردية"),
    "sr":         ("Systematic review", "مراجعة منهجية"),
    "epi":        ("Epidemiological analysis", "تحليل وبائي"),
    "burden":     ("Burden analysis", "تحليل العبء"),
    "survey":     ("Survey", "مسح"),
    "observational": ("Observational study", "دراسة رصدية"),
    "biblio":     ("Bibliometric analysis", "تحليل ببليومتري"),
    "score":      ("Score development", "تطوير مقياس"),
    "diag":       ("Diagnostic accuracy study", "دراسة دقة تشخيصية"),
    "expert":     ("Expert panel recommendations", "توصيات لجنة خبراء"),
}

CATEGORIES = [
    {
        "key": "guidelines",
        "title": ("Clinical Guidelines", "الإرشادات السريرية"),
        "lead": ("International, regional and national recommendations for MASLD and MASH.",
                 "توصيات دولية وإقليمية ووطنية للكبد الدهني الأيضي والتهابه."),
        "items": [
            ("easl2024", 2024, "J Hepatol", "guideline"),
            ("aasld2023", 2023, "Hepatology", "guidance"),
            ("delphi2023", 2023, "J Hepatol", "consensus"),
            ("aga2026", 2026, "Gastroenterology", "pathway"),
            ("aga2021", 2021, "Gastroenterology", "pathway"),
            ("aace2022", 2022, "Endocr Pract", "guideline"),
            ("nice2026", 2026, "NICE", "guideline"),
            ("global2025", 2025, "Gastroenterology", "consensus"),
            ("global2026", 2026, "Clin Gastroenterol Hepatol", "consensus"),
            ("apasl2025", 2025, "Hepatol Int", "guideline"),
            ("china2024", 2024, "J Clin Transl Hepatol", "guideline"),
            ("egypt2022", 2022, "Saudi J Gastroenterol", "guideline"),
            ("saudi2026", 2026, "Saudi J Gastroenterol", "consensus"),
            ("peds2025", 2025, "Hepatology", "guidance"),
            ("naspghan", 2017, "J Pediatr Gastroenterol Nutr", "guideline"),
            ("ada2026", 2026, "Diabetes Care", "standards"),
        ],
    },
    {
        "key": "trials",
        "title": ("Landmark Trials", "التجارب السريرية المفصلية"),
        "lead": ("The trials and long-term studies that changed treatment: drugs, lifestyle and surgery.",
                 "التجارب والدراسات طويلة الأمد التي غيّرت العلاج: الأدوية ونمط الحياة والجراحة."),
        "items": [
            ("maestro", 2024, "N Engl J Med", "rct"),
            ("essence", 2025, "N Engl J Med", "rct"),
            ("braves2023", 2023, "Lancet", "rct"),
            ("vilar", 2015, "Gastroenterology", "prospective"),
            ("lassailly", 2020, "Gastroenterology", "cohort"),
        ],
    },
    {
        "key": "reviews",
        "title": ("Systematic Reviews", "المراجعات المنهجية"),
        "lead": ("Evidence synthesis: pooled results from many studies.",
                 "تجميع الأدلة: نتائج مدمجة من دراسات عديدة."),
        "items": [
            ("dulai2017", 2017, "Hepatology", "meta"),
            ("mozes2022", 2022, "Gut", "ipd"),
            ("mozes2023", 2023, "Lancet Gastroenterol Hepatol", "ipd"),
            ("encho2023", 2023, "Gut", "meta"),
        ],
    },
    {
        "key": "epidemiology",
        "title": ("Epidemiology", "علم الوبائيات"),
        "lead": ("How common fatty liver is worldwide, in the Middle East and North Africa, and in Saudi Arabia.",
                 "مدى انتشار الكبد الدهني عالمياً وفي الشرق الأوسط وشمال أفريقيا وفي المملكة."),
        "items": [
            ("riazi2022", 2022, "Lancet Gastroenterol Hepatol", "meta"),
            ("younossi2023", 2023, "Hepatology", "sr"),
            ("mena2024", 2024, "Liver Int", "epi"),
            ("menagbd2025", 2025, "J Health Popul Nutr", "epi"),
            ("ksaburden2024", 2024, "Saudi J Gastroenterol", "burden"),
            ("sanai2021", 2021, "Hepatol Int", "burden"),
            ("stigma2024", 2024, "Saudi J Gastroenterol", "survey"),
            ("menaknow2025", 2025, "Ann Hepatol", "observational"),
            ("arabbiblio2025", 2025, "Saudi J Gastroenterol", "biblio"),
        ],
    },
    {
        "key": "therapeutics",
        "title": ("Therapeutics", "العلاج الدوائي والجراحي"),
        "lead": ("Practice guidance on the approved drugs and on bariatric surgery.",
                 "توجيهات الممارسة حول الأدوية المعتمدة وجراحة السمنة."),
        "items": [
            ("resm2024", 2025, "Hepatology", "guidance"),
            ("sema2025", 2026, "Hepatology", "guidance"),
            ("easl2026", 2026, "J Hepatol", "guidance"),
            ("noureddin2024", 2024, "Clin Gastroenterol Hepatol", "expert"),
            ("asmbs2022", 2022, "Surg Obes Relat Dis", "guideline"),
        ],
    },
    {
        "key": "diagnostic",
        "title": ("Diagnostic Evidence", "الأدلة التشخيصية"),
        "lead": ("Fibrosis scores and non-invasive tests, and what fibrosis predicts.",
                 "مقاييس التليّف والفحوص غير الجراحية، وما يتنبأ به التليّف."),
        "items": [
            ("fib4", 2006, "Hepatology", "score"),
            ("nfs", 2007, "Hepatology", "score"),
            ("apri", 2003, "Hepatology", "score"),
            ("shah", 2009, "Clin Gastroenterol Hepatol", "diag"),
            ("mcpherson", 2017, "Am J Gastroenterol", "diag"),
            ("nit2021", 2021, "J Hepatol", "guideline"),
            ("eddowes2019", 2019, "Gastroenterology", "diag"),
            ("srivastava2019", 2019, "J Hepatol", "prospective"),
            ("angulo2015", 2015, "Gastroenterology", "cohort"),
            ("sanyal2021", 2021, "N Engl J Med", "prospective"),
        ],
    },
]

# Covers: simple pictures drawn in code (viewBox 320 x 170). Colours come from style.css classes.
COVERS = {
    "guidelines": (
        '<rect class="ev-a" x="92" y="30" width="136" height="112" rx="10"/>'
        '<rect class="ev-w" x="104" y="20" width="136" height="112" rx="10"/>'
        '<rect class="ev-b" x="116" y="10" width="136" height="112" rx="10"/>'
        '<path class="ev-line" d="M136 38h72M136 56h92M136 74h60M136 92h80"/>'
        '<circle class="ev-c" cx="224" cy="96" r="24"/>'
        '<path class="ev-tick" d="M213 96l8 8 15-17"/>'
    ),
    "trials": (
        '<path class="ev-axis" d="M52 20v118h224"/>'
        '<path class="ev-curve-a" d="M52 28h38v14h34v18h40v20h44v22h68"/>'
        '<path class="ev-curve-b" d="M52 28h38v6h34v8h40v8h44v10h68"/>'
        '<circle class="ev-c" cx="260" cy="48" r="5"/><circle class="ev-b" cx="260" cy="104" r="5"/>'
    ),
    "reviews": (
        '<path class="ev-axis" d="M160 16v120"/>'
        '<path class="ev-line" d="M70 34h84M100 58h96M124 82h70M84 106h120"/>'
        '<rect class="ev-b" x="108" y="28" width="12" height="12"/><rect class="ev-b" x="140" y="52" width="12" height="12"/>'
        '<rect class="ev-b" x="154" y="76" width="12" height="12"/><rect class="ev-b" x="138" y="100" width="12" height="12"/>'
        '<path class="ev-c" d="M104 134l50-12 50 12-50 12z"/>'
    ),
    "epidemiology": (
        '<rect class="ev-a" x="52" y="96" width="30" height="42"/><rect class="ev-a" x="92" y="76" width="30" height="62"/>'
        '<rect class="ev-b" x="132" y="56" width="30" height="82"/><rect class="ev-b" x="172" y="36" width="30" height="102"/>'
        '<circle class="ev-globe" cx="248" cy="62" r="34"/>'
        '<path class="ev-axis" d="M216 48h64M214 62h68M216 76h64M248 28v68"/><ellipse class="ev-axis" cx="248" cy="62" rx="14" ry="34"/>'
        '<path class="ev-axis" d="M40 138h174"/>'
    ),
    "therapeutics": (
        '<g transform="rotate(-30 120 85)"><rect class="ev-a" x="66" y="60" width="108" height="50" rx="25"/>'
        '<path class="ev-b" d="M120 60h29a25 25 0 0 1 0 50h-29z"/></g>'
        '<circle class="ev-c" cx="236" cy="62" r="28"/><path class="ev-axis" d="M214 84l44-44"/>'
        '<path class="ev-drop" d="M232 120q-16 20 0 30q16-10 0-30z"/>'
    ),
    "diagnostic": (
        '<path class="ev-f0" d="M60 138a100 100 0 0 1 20-60l22 16a72 72 0 0 0-14 44z"/>'
        '<path class="ev-f1" d="M80 78a100 100 0 0 1 40-34l12 26a72 72 0 0 0-30 24z"/>'
        '<path class="ev-f2" d="M120 44a100 100 0 0 1 42-12l2 28a72 72 0 0 0-30 10z"/>'
        '<path class="ev-f3" d="M162 32a100 100 0 0 1 42 10l-12 26a72 72 0 0 0-28-8z"/>'
        '<path class="ev-f4" d="M204 42a100 100 0 0 1 36 36l-22 16a72 72 0 0 0-26-24z"/>'
        '<path class="ev-needle" d="M150 138L196 78"/><circle class="ev-pivot" cx="150" cy="138" r="8"/>'
        '<rect class="ev-a" x="238" y="118" width="40" height="20" rx="4"/>'
    ),
}
