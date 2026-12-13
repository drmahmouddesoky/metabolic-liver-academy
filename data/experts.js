/* ============================================================
   MEET THE EXPERT  –  the only file you edit to add an expert.
   No build step: edit on GitHub, click "Commit changes", and the
   site updates in a minute or two.

   HOW TO ADD AN EXPERT
   1. Copy one whole block, from { to }, including the comma after }.
   2. Paste it below the line  window.MLA_EXPERTS = [
   3. Fill in the values. Keep the "quotes". Leave "" for anything you
      do not have yet.
   4. Set  approved: true  ONLY when you hold the expert's WRITTEN
      approval of their bio, photo and interview. Entries without it
      are never shown on the site.
   5. Delete the line  sample: true  (it marks the fake examples).
   6. upcoming: true marks a "coming soon" specialty card: no link,
      no person, never on the home page. Delete it when the real
      interview for that specialty is added.
      A specialty card also has: color (its colour, e.g. "hepatology"),
      icon (its picture: liver, scale, drop, heart, leaf, pill, home or
      flask) and bio_en / bio_ar (two sentences about the specialty).

   THE FIELDS
   id          short code for the page address, e.g. "jane-doe"
               (lower case, no spaces). Page: expert.html?id=jane-doe
   name_en / name_ar        full name with title, e.g. "Prof. ..."
   title_en / title_ar      role, e.g. "Professor of Hepatology"
   country_en / country_ar  country
   region      "mena" (Middle East and North Africa) or "global"
   topics      one or more of: "masld", "mash-treatment", "obesity",
               "diabetes", "nutrition"
   audience    one or both of: "patients", "physicians"
   topic_en / topic_ar      the interview topic in one line
   photo       "" or a file you upload, e.g. "images/experts/jane-doe.jpg"
               (square, about 600 x 600, with the expert's permission)
   bio_en / bio_ar          3-4 modest sentences, approved by the expert
   video       "" or the YouTube code (the part after "watch?v=")
   language    language the interview was recorded in: "en" or "ar"
   recorded    date recorded, e.g. "2026-11-20"
   reviewed    date the page was last checked, e.g. "2026-11-25"
   session     "" or the date of an upcoming live session; dates today
               or later also appear on the home page
   takeaways_en / takeaways_ar   3 to 5 plain-language points
   qa          written questions and answers (optional)
   transcript_en / transcript_ar full transcript. If the interview is in
               English, the Arabic transcript (or summary) gives Arabic
               readers the content, and the other way round.
   publications  links to PubMed, ORCID or Google Scholar
   profile     the expert's own professional page
   disclosure_en / disclosure_ar  conflicts of interest the expert
               declares, or "No relevant conflicts declared."
   ============================================================ */

window.MLA_EXPERTS = [

  /* Planned interviews, one per specialty. upcoming: true shows a
     "coming soon" card with no link and no person's name. When a real,
     approved expert's interview is ready, add their entry and delete the
     upcoming card for that specialty. */
  {
    id: "upcoming-hepatology",
    upcoming: true,
    color: "hepatology",
    icon: "liver",
    bio_en: "Liver specialists diagnose and treat fatty liver at every stage, from early fat build-up to scarring and cirrhosis. They decide who needs a liver scan, specialist follow-up or one of the new MASH medicines.",
    bio_ar: "أطباء الكبد يشخّصون الكبد الدهني ويعالجونه في كل مراحله، من تراكم الدهون المبكر إلى التليّف والتشمّع. وهم من يقرر من يحتاج إلى فحص للكبد أو متابعة لدى المختص أو أحد أدوية MASH الجديدة.",
    name_en: "Hepatology",
    name_ar: "أمراض الكبد",
    title_en: "Liver specialist (hepatologist)",
    title_ar: "استشاري أمراض الكبد",
    topic_en: "Planned topic: From fatty liver to cirrhosis: who needs a specialist, and when",
    topic_ar: "الموضوع المخطط: من الكبد الدهني إلى التليّف: من يحتاج إلى أخصائي ومتى",
    topics: ["masld", "mash-treatment"],
    audience: ["patients", "physicians"]
  },
  {
    id: "upcoming-obesity",
    upcoming: true,
    color: "obesity",
    icon: "scale",
    bio_en: "Obesity medicine specialists help people lose weight safely and keep it off, with lifestyle plans, medicines and, when needed, surgery. Weight loss is the base of fatty liver treatment.",
    bio_ar: "أطباء السمنة يساعدون على إنقاص الوزن بأمان والمحافظة عليه، بخطط نمط الحياة والأدوية والجراحة عند الحاجة. وإنقاص الوزن هو أساس علاج الكبد الدهني.",
    name_en: "Obesity medicine",
    name_ar: "طب السمنة",
    title_en: "Obesity medicine specialist",
    title_ar: "استشاري طب السمنة",
    topic_en: "Planned topic: Weight loss that lasts, and what it does for the liver",
    topic_ar: "الموضوع المخطط: نزول وزن يدوم، وماذا يفعل للكبد",
    topics: ["obesity", "nutrition"],
    audience: ["patients"]
  },
  {
    id: "upcoming-endocrinology",
    upcoming: true,
    color: "endocrinology",
    icon: "drop",
    bio_en: "Endocrinologists treat diabetes and hormone problems. Fatty liver is very common in diabetes, and the right diabetes medicines can help the liver and the heart at the same time.",
    bio_ar: "أطباء الغدد الصماء يعالجون السكري واضطرابات الهرمونات. والكبد الدهني شائع جدًا مع السكري، والأدوية المناسبة للسكري قد تفيد الكبد والقلب معًا.",
    name_en: "Endocrinology and diabetes",
    name_ar: "الغدد الصماء والسكري",
    title_en: "Endocrinologist",
    title_ar: "استشاري الغدد الصماء والسكري",
    topic_en: "Planned topic: Diabetes and fatty liver: treating both together",
    topic_ar: "الموضوع المخطط: السكري والكبد الدهني: علاجهما معًا",
    topics: ["diabetes", "masld"],
    audience: ["patients", "physicians"]
  },
  {
    id: "upcoming-cardiometabolic",
    upcoming: true,
    color: "cardiometabolic",
    icon: "heart",
    bio_en: "Cardiometabolic specialists protect the heart and blood vessels. Heart disease is the most common cause of death in people with fatty liver, so heart care is liver care too.",
    bio_ar: "أطباء القلب والتمثيل الغذائي يحمون القلب والأوعية الدموية. وأمراض القلب هي السبب الأكثر شيوعًا للوفاة لدى مرضى الكبد الدهني، لذا فرعاية القلب رعاية للكبد أيضًا.",
    name_en: "Cardiometabolic medicine",
    name_ar: "القلب والتمثيل الغذائي",
    title_en: "Cardiologist or cardiometabolic specialist",
    title_ar: "استشاري القلب والتمثيل الغذائي",
    topic_en: "Planned topic: Why heart risk matters most in fatty liver",
    topic_ar: "الموضوع المخطط: لماذا يهم خطر القلب أكثر من غيره في الكبد الدهني",
    topics: ["masld"],
    audience: ["physicians"]
  },
  {
    id: "upcoming-nutrition",
    upcoming: true,
    color: "nutrition",
    icon: "leaf",
    bio_en: "Clinical dietitians turn healthy eating into a plan that fits each person, their family and the food of our region, from daily meals to Ramadan and family gatherings.",
    bio_ar: "أخصائيو التغذية العلاجية يحوّلون الأكل الصحي إلى خطة تناسب كل شخص وعائلته وطعام منطقتنا، من الوجبات اليومية إلى رمضان والعزائم.",
    name_en: "Clinical nutrition",
    name_ar: "التغذية العلاجية",
    title_en: "Clinical dietitian",
    title_ar: "أخصائي التغذية العلاجية",
    topic_en: "Planned topic: Eating well for the liver with the food of our region",
    topic_ar: "الموضوع المخطط: أكل صحي للكبد من طعام منطقتنا",
    topics: ["nutrition"],
    audience: ["patients"]
  },
  {
    id: "upcoming-pharmacy",
    upcoming: true,
    color: "pharmacy",
    icon: "pill",
    bio_en: "Clinical pharmacists make medicines safe and simple: the right dose, drug interactions, and how to take new medicines for MASH, obesity and diabetes.",
    bio_ar: "الصيادلة السريريون يجعلون الأدوية آمنة وسهلة: الجرعة الصحيحة، والتداخلات الدوائية، وطريقة تناول أدوية MASH والسمنة والسكري الجديدة.",
    name_en: "Clinical pharmacy",
    name_ar: "الصيدلة السريرية",
    title_en: "Clinical pharmacist",
    title_ar: "صيدلي سريري",
    topic_en: "Planned topic: New medicines for MASH and obesity: what to know",
    topic_ar: "الموضوع المخطط: أدوية MASH والسمنة الجديدة: ما الذي يجب معرفته",
    topics: ["mash-treatment", "obesity"],
    audience: ["patients", "physicians"]
  },
  {
    id: "upcoming-primary-care",
    upcoming: true,
    color: "primary-care",
    icon: "home",
    bio_en: "Family doctors and public health teams are where fatty liver is first found. They check people at risk with simple blood tests and look after most patients close to home.",
    bio_ar: "أطباء الأسرة وفرق الصحة العامة هم أول من يكتشف الكبد الدهني. يفحصون المعرّضين للخطر بتحاليل دم بسيطة، ويتابعون معظم المرضى قريبًا من بيوتهم.",
    name_en: "Primary care and public health",
    name_ar: "الرعاية الأولية والصحة العامة",
    title_en: "Family physician or public health specialist",
    title_ar: "طبيب أسرة أو أخصائي صحة عامة",
    topic_en: "Planned topic: Finding fatty liver early in the family clinic",
    topic_ar: "الموضوع المخطط: اكتشاف الكبد الدهني مبكرًا في عيادة الأسرة",
    topics: ["masld", "diabetes"],
    audience: ["patients", "physicians"]
  },
  {
    id: "upcoming-research",
    upcoming: true,
    color: "research",
    icon: "flask",
    bio_en: "Researchers run the studies and clinical trials that bring new tests and medicines. They explain what new results mean, and how patients in our region can take part.",
    bio_ar: "الباحثون يجرون الدراسات والتجارب السريرية التي تأتي بفحوص وأدوية جديدة. ويشرحون معنى النتائج الجديدة، وكيف يمكن لمرضى منطقتنا المشاركة فيها.",
    name_en: "Research",
    name_ar: "البحث العلمي",
    title_en: "Clinical researcher",
    title_ar: "باحث سريري",
    topic_en: "Planned topic: How clinical trials for fatty liver work",
    topic_ar: "الموضوع المخطط: كيف تعمل التجارب السريرية على الكبد الدهني",
    topics: ["mash-treatment"],
    audience: ["patients", "physicians"]
  }

];
