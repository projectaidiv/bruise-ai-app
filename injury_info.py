"""معلومات مبسطة عن كل حالة (للأغراض التعليمية فقط)."""

INJURIES = {
    "bruise": {
        "ar": {
            "name": "كدمة (Bruise)",
            "what": "تجمّع دم تحت الجلد بيحصل لما شعيرات دموية صغيرة تتقطع من غير ما الجلد نفسه يتجرح. لونها بيتغير مع الوقت من أحمر/بنفسجي لأخضر وأصفر لحد ما بتختفي.",
            "causes": [
                "خبطة أو صدمة أو وقعة (أشهر سبب)",
                "ضغط شديد على مكان معين (زي حزام أو شنطة تقيلة)",
                "أدوية بتقلل تجلط الدم (زي الأسبرين والوارفارين) أو الكورتيزون",
                "ترقّق الجلد مع السن",
                "نقص فيتامين C أو K",
                "نقص الصفائح الدموية أو أمراض الدم والكبد، وده السبب لما الكدمات تظهر من غير أي خبطة",
            ],
            "first_aid": [
                "ريّح المكان المصاب وبلاش مجهود عليه.",
                "ضع كمادات باردة (ملفوفة في قماشة، مش الثلج على الجلد مباشرة) 10 إلى 20 دقيقة، وكرّرها كذا مرة في اليوم أول 24 إلى 48 ساعة.",
                "ارفع الجزء المصاب لو ينفع (ذراع أو رجل) عشان الورم يقل.",
                "بعد 48 ساعة ممكن كمادات دافية تساعد الدم المتجمع يتمتص أسرع.",
                "بلاش تدليك المكان أول يومين.",
                "لو فيه ألم، الباراسيتامول غالبًا أنسب. تجنّب الأسبرين لأنه ممكن يزوّد النزيف، واسأل الصيدلي.",
            ],
            "see_doctor": [
                "الخبطة كانت في الراس أو العين أو الصدر أو البطن.",
                "ألم شديد أو ورم بيكبر بسرعة أو المكان بقى مشدود، أو فيه تنميل أو مش قادر تحرّك الطرف.",
                "كدمات بتظهر من غير سبب واضح أو بتتكرر، أو معاها نزيف لثة أو أنف أو دم في البول أو البراز.",
                "أنت بتاخد مُسيّلات دم.",
                "الكدمة ما اتحسنتش بعد أسبوعين لأربعة، أو ظهر احمرار وسخونة وصديد (احتمال التهاب).",
                "كدمات غير مفسّرة عند طفل أو كبير في السن.",
            ],
            "note": "لون الكدمة بيدّي تقدير تقريبي بس لعمرها ومش دليل قاطع. مش كل الكدمات سببها خبطة.",
        },
        "en": {
            "name": "Bruise",
            "what": "Blood collecting under the skin when small blood vessels break without the skin itself being cut. Its colour changes over time from red/purple to green and yellow until it fades.",
            "causes": [
                "A knock, blow or fall (the most common cause)",
                "Strong pressure on one spot (such as a belt or heavy bag)",
                "Medicines that thin the blood (such as aspirin or warfarin) or corticosteroids",
                "Thinner skin with age",
                "Vitamin C or K deficiency",
                "Low platelets or blood and liver diseases, which is the cause when bruises appear without any injury",
            ],
            "first_aid": [
                "Rest the injured area and avoid straining it.",
                "Apply a cold pack wrapped in cloth (not ice directly on the skin) for 10 to 20 minutes, several times a day for the first 24 to 48 hours.",
                "Raise the injured limb if possible to reduce swelling.",
                "After 48 hours a warm compress may help the pooled blood clear faster.",
                "Do not massage the area for the first two days.",
                "For pain, paracetamol is usually the better choice. Avoid aspirin as it may increase bleeding, and ask a pharmacist.",
            ],
            "see_doctor": [
                "The blow was to the head, eye, chest or abdomen.",
                "Severe pain, rapidly growing swelling, a tight swollen area, numbness, or you cannot move the limb.",
                "Bruises that appear without a clear cause or keep coming back, or come with bleeding gums or nose, or blood in urine or stool.",
                "You take blood thinners.",
                "No improvement after two to four weeks, or redness, warmth and pus appear (possible infection).",
                "Unexplained bruises in a child or an older adult.",
            ],
            "note": "The colour only gives a rough idea of a bruise's age and is not conclusive. Not every bruise is caused by an impact.",
        },
    },
    "abrasion": {
        "ar": {
            "name": "سحجة (Abrasion)",
            "what": "خدش في الطبقة السطحية من الجلد بسبب احتكاك أو وقعة على سطح خشن. ممكن ينزل منها نقط دم بسيطة.",
            "causes": ["الوقوع أو الجرّ على سطح خشن", "احتكاك شديد بالجلد", "حوادث الدراجات أو الرياضة"],
            "first_aid": [
                "اغسل إيدك الأول.",
                "اغسل الجرح بمياه جارية وصابون خفيف وشيل أي أتربة.",
                "لو بينزل دم اضغط عليه بشاش نضيف.",
                "حط مرهم مطهّر خفيف وغطّيه بشاش أو لاصق نضيف، وبدّله كل يوم.",
            ],
            "see_doctor": [
                "الجرح كبير أو عميق أو فيه أتربة ماقدرتش تشيلها.",
                "ظهر احمرار بيزيد أو صديد أو سخونة أو حمى.",
                "ما اتلقحتش ضد التيتانوس بقالك سنين، أو مش فاكر آخر مرة.",
            ],
        },
        "en": {
            "name": "Abrasion",
            "what": "A scrape of the top layer of skin caused by friction or falling on a rough surface. It may ooze a little blood.",
            "causes": ["Falling or sliding on a rough surface", "Strong friction against the skin", "Bike accidents or sports"],
            "first_aid": [
                "Wash your hands first.",
                "Rinse the wound with running water and mild soap and remove any dirt.",
                "If it bleeds, press on it with clean gauze.",
                "Apply a light antiseptic ointment and cover with clean gauze or a plaster, changing it daily.",
            ],
            "see_doctor": [
                "The wound is large or deep, or has dirt you cannot remove.",
                "Spreading redness, pus, warmth or fever appears.",
                "You have not had a tetanus shot for years or do not remember the last one.",
            ],
        },
    },
    "burn": {
        "ar": {
            "name": "حرق (Burn)",
            "what": "إصابة في الجلد بسبب حرارة أو مواد كيميائية أو كهرباء. بتتقسم لدرجات حسب العمق: سطحي (احمرار)، أو فقاعات، أو عميق.",
            "causes": ["سوائل أو بخار ساخن", "نار أو أسطح ساخنة", "مواد كيميائية", "الشمس أو الكهرباء"],
            "first_aid": [
                "ابعد عن مصدر الحرارة وشيل الخواتم والحاجات الضيقة قبل ما المكان يورم.",
                "برّد الحرق بمياه جارية عادية (مش ثلج) لمدة 20 دقيقة تقريبًا.",
                "غطّيه بشاش نضيف أو قماشة نضيفة بشكل مرتخي.",
                "بلاش معجون أسنان أو زبدة أو زيت، وماتفقعش الفقاعات.",
            ],
            "see_doctor": [
                "الحرق كبير أو في الوش أو اليدين أو القدمين أو الأعضاء الحساسة.",
                "فيه فقاعات كتير، أو الجلد أبيض أو أسود متفحم.",
                "الحرق كيميائي أو كهربائي، أو المصاب طفل أو كبير في السن.",
                "في الحالات الشديدة اتصل بالإسعاف (123).",
            ],
        },
        "en": {
            "name": "Burn",
            "what": "Skin injury from heat, chemicals or electricity. Burns are graded by depth: superficial (redness), blistering, or deep.",
            "causes": ["Hot liquids or steam", "Fire or hot surfaces", "Chemicals", "Sun or electricity"],
            "first_aid": [
                "Move away from the heat source and remove rings and tight items before swelling starts.",
                "Cool the burn under plain running water (not ice) for about 20 minutes.",
                "Cover loosely with clean gauze or a clean cloth.",
                "Do not use toothpaste, butter or oil, and do not pop blisters.",
            ],
            "see_doctor": [
                "The burn is large, or on the face, hands, feet or sensitive areas.",
                "Many blisters, or the skin looks white or charred.",
                "A chemical or electrical burn, or the patient is a child or an older adult.",
                "For severe cases call an ambulance (123).",
            ],
        },
    },
    "cut": {
        "ar": {
            "name": "جرح قطعي / تمزق (Cut / Laceration)",
            "what": "جرح بيقطع الجلد وممكن يوصل لطبقات أعمق. الجرح القطعي حواله نظيفة غالبًا، والتمزق حواله غير منتظمة.",
            "causes": ["أدوات حادة (سكين أو زجاج)", "حوادث أو وقعات", "إصابات العمل"],
            "first_aid": [
                "اغسل إيدك واضغط على الجرح بشاش نضيف لحد ما النزيف يقف (10 دقايق تقريبًا).",
                "ارفع المكان المصاب لو ينفع.",
                "اغسل الجرح بمياه جارية وصابون خفيف بعد ما النزيف يهدى.",
                "غطّيه بشاش نضيف أو لاصق.",
            ],
            "see_doctor": [
                "النزيف مش بيقف بعد 10 دقايق ضغط، أو الدم بيتدفق بقوة (اتصل بالإسعاف 123).",
                "الجرح عميق أو واسع أو حواله مفتوحة وممكن يحتاج غُرز.",
                "الجرح في الوش أو المفصل أو بسبب عضة أو جسم صدئ.",
                "فقدان إحساس أو حركة، أو علامات التهاب، أو مفيش تطعيم تيتانوس حديث.",
            ],
        },
        "en": {
            "name": "Cut / Laceration",
            "what": "A wound that breaks the skin and may reach deeper layers. A cut usually has clean edges, while a laceration has irregular edges.",
            "causes": ["Sharp objects (knife or glass)", "Accidents or falls", "Workplace injuries"],
            "first_aid": [
                "Wash your hands and press on the wound with clean gauze until bleeding stops (about 10 minutes).",
                "Raise the injured area if possible.",
                "Rinse with running water and mild soap once bleeding slows.",
                "Cover with clean gauze or a plaster.",
            ],
            "see_doctor": [
                "Bleeding does not stop after 10 minutes of pressure, or blood is spurting (call an ambulance, 123).",
                "The wound is deep, wide or gaping and may need stitches.",
                "The wound is on the face or a joint, or caused by a bite or a rusty object.",
                "Loss of feeling or movement, signs of infection, or no recent tetanus shot.",
            ],
        },
    },
    "normal": {
        "ar": {
            "name": "جلد سليم (No Visible Injury)",
            "what": "الموديل ما لقاش علامات كدمة أو سحجة أو حرق أو جرح في الصورة دي.",
            "causes": [],
            "first_aid": [],
            "see_doctor": [],
            "note": "ده لا يعني بالضرورة إن مفيش مشكلة. لو عندك ألم أو ورم أو كدمات بتظهر من غير سبب، اعرض نفسك على الطبيب حتى لو النتيجة سليمة.",
        },
        "en": {
            "name": "No Visible Injury",
            "what": "The model did not find signs of a bruise, abrasion, burn or cut in this image.",
            "causes": [],
            "first_aid": [],
            "see_doctor": [],
            "note": "This does not necessarily mean there is no problem. If you have pain, swelling or bruises that appear for no reason, see a doctor even if the result is normal.",
        },
    },
}


# دليل الكدمات (صفحة مستقلة): الأنواع، مش كل الكدمات من خبطة، الألوان
BRUISE_GUIDE = {
    "ar": {
        "types_intro": "الأطباء بيفرّقوا بين أشكال الكدمات حسب الحجم والعمق. الموديل بتاعنا بيعرّف الكدمة كشكل عام، لكن الفروق دي معلومات تعليمية لفهم الحالة:",
        "types": [
            ("كدمة سطحية (Ecchymosis)", "بقعة مسطحة أكبر من حوالي 1 سم، لونها أحمر/أزرق/بنفسجي، وسببها غالبًا خبطة."),
            ("نمنمات (Petechiae)", "نقط حمراء أو بنفسجية صغيرة (أقل من 3 مم)، ما بتبيّضش لما تضغط عليها. ممكن تظهر بعد سعال أو قيء شديد، لكن لو ظهرت من غير سبب أو معاها حمى فلازم كشف."),
            ("بقع دموية (Purpura)", "بقع أكبر من النمنمات (من 3 مم لـ 1 سم). ممكن تدل على مشكلة في الصفائح أو الأوعية الدموية، فتستاهل فحص."),
            ("ورم دموي (Hematoma)", "تجمّع دم أكبر وأعمق، شكله منتفخ ومؤلم ويتحسس باليد كتلة. ممكن يحتاج تدخل طبي لو كبير."),
        ],
        "colors_title": "تغيّر لون الكدمة مع الوقت (تقريبي)",
        "colors": [
            "أول يوم: أحمر أو وردي",
            "من اليوم الأول للخامس: أزرق أو بنفسجي",
            "من اليوم الخامس للعاشر: أخضر ثم أصفر",
            "حوالي أسبوعين إلى ثلاثة: بني فاتح ثم تختفي",
        ],
        "colors_note": "ده تقدير عام فقط، والتوقيت بيختلف من شخص لشخص، فمينفعش نحدد عمر الكدمة بدقة من لونها.",
        "non_trauma_title": "مش كل الكدمات سببها خبطة",
        "non_trauma_intro": "الكدمة ممكن تظهر من غير أي صدمة بسبب:",
        "non_trauma": [
            "أدوية: مُسيّلات الدم، الأسبرين، الكورتيزون",
            "نقص فيتامين C (الإسقربوط) أو فيتامين K",
            "انخفاض الصفائح الدموية أو أمراض الدم (زي اللوكيميا أو الهيموفيليا)",
            "أمراض الكبد",
            "ترقّق الجلد مع السن أو التعرض الطويل للشمس",
            "عدوى شديدة أو التهاب الأوعية الدموية",
            "اضطرابات وراثية في تخثّر الدم",
        ],
        "non_trauma_warn": "لو الكدمات بتظهر كتير أو من غير سبب، أو بحجم كبير، أو معاها نزيف تاني (لثة، أنف، دورة غزيرة)، فده معناه إن في تحاليل لازم تتعمل: صورة دم كاملة (CBC) وتحاليل التجلط، وفي الغالب الطبيب هو اللي يطلبها.",
    },
    "en": {
        "types_intro": "Doctors distinguish bruise patterns by size and depth. Our model recognises a bruise as a general shape, and these differences are educational information to understand the condition:",
        "types": [
            ("Ecchymosis", "A flat patch larger than about 1 cm, red, blue or purple, usually caused by a knock."),
            ("Petechiae", "Tiny red or purple dots (under 3 mm) that do not fade when pressed. They can follow severe coughing or vomiting, but if they appear without a cause or with fever, get checked."),
            ("Purpura", "Larger patches than petechiae (3 mm to 1 cm). They may point to a platelet or blood vessel problem and deserve an examination."),
            ("Hematoma", "A larger, deeper collection of blood that looks swollen, is painful and feels like a lump. It may need medical treatment if large."),
        ],
        "colors_title": "How a bruise changes colour over time (approximate)",
        "colors": [
            "Day one: red or pink",
            "Day one to five: blue or purple",
            "Day five to ten: green, then yellow",
            "About two to three weeks: light brown, then it fades",
        ],
        "colors_note": "This is only a general estimate and timing varies from person to person, so a bruise's age cannot be determined precisely from its colour.",
        "non_trauma_title": "Not every bruise comes from an impact",
        "non_trauma_intro": "A bruise can appear without any injury because of:",
        "non_trauma": [
            "Medicines: blood thinners, aspirin, corticosteroids",
            "Vitamin C (scurvy) or vitamin K deficiency",
            "Low platelets or blood diseases (such as leukemia or hemophilia)",
            "Liver disease",
            "Thinning skin with age or long sun exposure",
            "Severe infection or inflammation of the blood vessels",
            "Inherited clotting disorders",
        ],
        "non_trauma_warn": "If bruises appear often, without a cause, are large, or come with other bleeding (gums, nose, heavy periods), tests are needed: a complete blood count (CBC) and clotting tests, which the doctor usually orders.",
    },
}
