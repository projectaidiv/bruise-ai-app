<div dir="rtl">

# 🩹 كاشف الكدمات والإصابات الجلدية بالذكاء الاصطناعي | AI Bruise & Skin Injury Classifier

موقع (Streamlit) بيستقبل صورة لإصابة جلدية ويصنّفها إلى: **Bruise (كدمة) / Abrasion (سحجة) / Burn (حرق) / Cut (جرح قطعي أو تمزق) / Normal (جلد سليم)**، ويعرض الأسباب والإسعاف الأولي ومتى تروح للدكتور، وفيه صفحة «دليل الكدمات» (أنواعها، وإن مش كل الكدمات سببها خبطة). لو الصورة مش إصابة جلدية بيرفضها. بالعربي والإنجليزي.

> ⚠️ مشروع تعليمي فقط، النتيجة ليست تشخيصًا طبيًا.

## 📁 المحتويات

| الملف | وظيفته |
|---|---|
| `app.py` | الموقع (3 صفحات: تحليل / دليل الكدمات / عن المشروع) |
| `config.py` | الإعدادات (حد الثقة، **حساسية رفض الصور الغلط `OOD_MARGIN`**) |
| `translations.py` | نصوص الواجهة عربي/إنجليزي |
| `injury_info.py` | المعلومات الطبية المبسطة + دليل الكدمات |
| `model_utils.py` | تحميل الموديل وتحليل الصورة |
| `training/train_bruise_colab.ipynb` | نوتبوك التدريب (Colab) |
| `docs/تقرير_المشروع.docx` | التقرير بالعربي |
| `PROJECT_GUIDE.md` | دليل الفريق للمناقشة |
| `model/` | هنا بتحط ملفات الموديل بعد التدريب |

## 🚀 الخطوات

### 1) التدريب على Google Colab
1. ارفع `training/train_bruise_colab.ipynb` على https://colab.research.google.com
2. **Runtime ← Change runtime type ← T4 GPU ← Save**، وبعدين **Run all**.
3. اسمح بربط Drive، وسجّل دخول Kaggle لو طلب منك (Settings ← API ← Create New Token).
   - لو الخلية قالت إن الداتاسيت مش موجود: دوّر على Kaggle بـ *wound classification*، وافتح الداتاسيت اللي فيه فولدرات `Bruises` و `Abrasions` و `Burns` و `Cut` و `Laceration` و `Normal`، وانسخ الـ slug بتاعه (`اسم-المستخدم/اسم-الداتاسيت`) في متغير `DATASET_SLUG`.
4. استنى (حوالي 15 إلى 30 دقيقة). هينزل `bruise_results.zip`.

### 2) تجهيز المشروع
فك الزيب وانسخ الملفات دي **جوه فولدر `model/`**:
`bruise_model.keras` · `class_names.json` · `ood_stats.npz` · `metrics.json`

وبعدين:
- افتح `requirements_tf_line.txt` وانسخ السطر اللي فيه مكان سطر `tensorflow-cpu==...` في `requirements.txt` (**ده بيضمن نفس نسخة TensorFlow اللي اتدرب بيها الموديل**، وأهم خطوة لتفادي مشاكل التحميل).
- `report_results_ar.md`: الصق محتواه في قسم «النتائج» في التقرير، وحط `confusion_matrix.png` و `training_curves.png` معاه.

### 3) تجربة على الجهاز (اختياري)
```bash
pip install -r requirements.txt
streamlit run app.py
```

### 4) الرفع: GitHub ثم Streamlit Cloud
1. ارفع كل محتويات المشروع على مستودع GitHub (بما فيها فولدر `model` وفيه الملفات الأربعة). ملف الموديل حوالي 25MB، فبيترفع عادي **من غير Git LFS**.
2. على https://share.streamlit.io اختار **New app** ← المستودع ← الفرع `main` ← الملف `app.py`.
3. من **Advanced settings** اختار **Python 3.11**، وبعدين **Deploy**.

## 🛠️ مشاكل شائعة

| المشكلة | الحل |
|---|---|
| «ملف الموديل غير موجود» | تأكد إن `bruise_model.keras` و `class_names.json` جوه `model/` |
| خطأ أثناء تحميل الموديل | نسخة TensorFlow مختلفة: حط في `requirements.txt` السطر الموجود في `requirements_tf_line.txt` |
| صور كدمات سليمة بتتترفض | زوّد `OOD_MARGIN` في `config.py` (1.3 ثم 1.6) |
| صور مش إصابات بتعدّي | قلّل `OOD_MARGIN` (0.8) |
| الموقع بطيء أول مرة | طبيعي، بيحمّل الموديل مرة واحدة وبيفضل في الذاكرة |
| Colab وقف قبل ما يخلص | Run all تاني، التدريب بيكمّل من آخر مرحلة خلصت |

## ⚠️ حدود المشروع
نسخة أولية (MVP). الموديل بيعرّف الكدمة كحالة عامة ومبيحددش نوعها التفصيلي ولا سببها ولا عمرها (مفيش داتا مصنفة بكده). الأنواع والأسباب في «دليل الكدمات» معلومات تعليمية. رفض الصور الغلط مش مضمون 100%. مش بديل عن الطبيب.

</div>
