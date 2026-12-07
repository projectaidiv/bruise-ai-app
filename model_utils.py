"""تحميل الموديل والتنبؤ بالصورة."""
import json
from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image, ImageOps

from config import IMG_SIZE, OOD_MARGIN

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model" / "bruise_model.keras"
CLASSES_PATH = BASE_DIR / "model" / "class_names.json"
OOD_PATH = BASE_DIR / "model" / "ood_stats.npz"      # لرفض الصور اللي مش جلد/إصابة
METRICS_PATH = BASE_DIR / "model" / "metrics.json"   # أرقام التقييم (بتظهر في صفحة عن المشروع)


def normalize_name(name: str) -> str:
    """Bruises / bruise / Cuts / Laceration ... -> مفتاح موحد."""
    n = name.lower().replace("_", "").replace(" ", "").replace("-", "")
    for key, out in (("bruise", "bruise"), ("abrasion", "abrasion"), ("burn", "burn"),
                     ("lacer", "cut"), ("laser", "cut"), ("cut", "cut"), ("normal", "normal")):
        if key in n:
            return out
    return n


def model_files_exist() -> bool:
    return MODEL_PATH.exists() and CLASSES_PATH.exists()


def load_metrics():
    if METRICS_PATH.exists():
        try:
            return json.loads(METRICS_PATH.read_text(encoding="utf-8"))
        except Exception:
            return None
    return None


@st.cache_resource(show_spinner=False)
def load_model_and_classes():
    """يتحمل مرة واحدة بس ويفضل في الذاكرة."""
    from tensorflow import keras  # استيراد متأخر عشان الصفحة تفتح أسرع

    model = keras.models.load_model(MODEL_PATH, compile=False)
    with open(CLASSES_PATH, encoding="utf-8") as f:
        class_names = json.load(f)

    # موديل بيرجّع (الاحتمالات + الـ features) مرة واحدة، عشان فحص الصور الغلط
    gap = next(l for l in model.layers if isinstance(l, keras.layers.GlobalAveragePooling2D))
    feat_model = keras.Model(model.input, [model.output, gap.output])

    ood = None
    if OOD_PATH.exists():
        d = np.load(OOD_PATH)
        ood = (d["means"].astype("float64"), d["precision"].astype("float64"), float(d["threshold"]))
    return feat_model, [normalize_name(c) for c in class_names], ood


def preprocess(image: Image.Image) -> np.ndarray:
    image = ImageOps.exif_transpose(image).convert("RGB").resize(IMG_SIZE)
    arr = np.asarray(image, dtype="float32")  # 0..255 (الموديل بيعمل التحجيم جواه)
    return np.expand_dims(arr, axis=0)


def mahalanobis_min(feat: np.ndarray, means: np.ndarray, precision: np.ndarray) -> float:
    """أقل مسافة (Mahalanobis) بين الصورة ومتوسط أي تصنيف من تصنيفات التدريب."""
    diff = feat[None, :] - means          # (classes, features)
    return float((diff @ precision * diff).sum(axis=1).min())


def predict_image(image: Image.Image):
    """يرجع (الصنف الأعلى، ثقته، قاموس بكل الاحتمالات، هل الصورة غريبة؟)."""
    model, classes, ood = load_model_and_classes()
    probs, feats = model.predict(preprocess(image), verbose=0)
    probs = {c: float(p) for c, p in zip(classes, probs[0])}
    top = max(probs, key=probs.get)

    out_of_dist = False
    if ood is not None:
        means, precision, threshold = ood
        dist = mahalanobis_min(feats[0].astype("float64"), means, precision)
        out_of_dist = dist > threshold * OOD_MARGIN
    return top, probs[top], probs, out_of_dist
