"""الموقع الرئيسي — شغّله بالأمر:  streamlit run app.py"""
from html import escape as esc

import streamlit as st
from PIL import Image, UnidentifiedImageError

from config import LOW_CONFIDENCE_THRESHOLD
from injury_info import BRUISE_GUIDE, INJURIES
from model_utils import load_metrics, model_files_exist, predict_image
from translations import TEXTS

st.set_page_config(page_title="Bruise & Injury Scanner", page_icon="🩹", layout="wide")

COLORS = {"bruise": "#8E5BB5", "abrasion": "#E39B3B", "burn": "#D9462F", "cut": "#B3263E", "normal": "#2E9E6B"}
ICONS = {"bruise": "🟣", "abrasion": "🟠", "burn": "🔥", "cut": "🩸", "normal": "✅"}
TIMELINE = ["#D96C7B", "#6B5BA8", "#6FA35B", "#C79A3A"]

# ---------------- اللغة (زرار فوق على الشمال/اليمين بدل القائمة الجانبية) ----------------
_, lang_col = st.columns([6, 2])
with lang_col:
    lang_choice = st.radio("lang", ["العربية", "English"], horizontal=True, label_visibility="collapsed", key="lang_choice")
lang = "ar" if lang_choice == "العربية" else "en"
t = TEXTS[lang]

# ---------------- الشكل (CSS) ----------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap');
html, body, .stApp, .stMarkdown, button, label, p, li, h1, h2, h3, h4, input, textarea { font-family: 'Tajawal', sans-serif !important; }
#MainMenu, footer, header [data-testid="stToolbar"] { visibility: hidden; }
.block-container { max-width: 1100px; padding-top: 4.2rem; padding-bottom: 3rem; }
header[data-testid="stHeader"] { background: transparent; }
__RTL__
.hero { display:flex; align-items:center; gap:1.1rem; color:#fff; border-radius:22px; padding:1.5rem 1.8rem; margin:.2rem 0 .8rem;
        background: linear-gradient(120deg,#12263A 0%,#1F3D5C 62%,#E85D4A 150%); }
.hero .icon { font-size:2.5rem; background:rgba(255,255,255,.13); border-radius:18px; width:74px; height:74px;
              display:flex; align-items:center; justify-content:center; flex-shrink:0; }
.hero h1 { margin:0; padding:0; font-size:2rem; font-weight:800; color:#fff; }
.hero p { margin:.3rem 0 0; opacity:.86; font-size:1.02rem; color:#fff; }
.chips { display:flex; flex-wrap:wrap; gap:.5rem; margin-bottom:.9rem; }
.chip { background:#fff; border:1px solid #EADFD8; color:#12263A; padding:.3rem .85rem; border-radius:999px; font-size:.88rem; font-weight:500; }
.card { background:#fff; border:1px solid #EADFD8; border-radius:16px; padding:1rem 1.2rem; margin-bottom:.85rem; box-shadow:0 1px 3px rgba(18,38,58,.05); }
.card h4 { margin:0 0 .5rem; font-size:1.05rem; color:#12263A; font-weight:800; }
.card p { margin:0; line-height:1.8; }
.card ul, .card ol { margin:0; padding-inline-start:1.3rem; }
.card li { margin-bottom:.35rem; line-height:1.75; }
.card.help { border-inline-start:6px solid #E85D4A; }
.card.info { border-inline-start:6px solid #12263A; }
.card.doctor { background:#FFF1EE; border-color:#F3C4BB; }
.card.dark { background:#12263A; color:#fff; border:none; }
.card.dark h4 { color:#fff; }
.rh { display:flex; align-items:center; gap:1.1rem; }
.muted { font-size:.88rem; opacity:.7; }
.rname { font-size:1.55rem; font-weight:800; color:#12263A; margin:.1rem 0 .4rem; }
.badge { display:inline-block; padding:.22rem .8rem; border-radius:999px; color:#fff; font-weight:700; font-size:.85rem; }
.ring { width:94px; height:94px; border-radius:50%; flex-shrink:0; position:relative; display:flex; align-items:center; justify-content:center;
        background: conic-gradient(var(--c) calc(var(--p) * 1%), #EADFD8 0); }
.ring::before { content:""; position:absolute; inset:9px; background:#fff; border-radius:50%; }
.ring span { position:relative; font-weight:800; font-size:1.15rem; color:#12263A; }
.pb { margin-bottom:.6rem; }
.pb-top { display:flex; justify-content:space-between; font-size:.92rem; margin-bottom:.22rem; }
.pb-track { height:10px; background:#EFE6E0; border-radius:999px; overflow:hidden; }
.pb-fill { height:100%; border-radius:999px; }
.step { display:flex; gap:.85rem; align-items:flex-start; margin-bottom:.75rem; }
.step .n { width:34px; height:34px; border-radius:50%; background:#E85D4A; color:#fff; font-weight:800;
           display:flex; align-items:center; justify-content:center; flex-shrink:0; }
.step > div:last-child { flex:1; text-align:start; }
.step b { display:block; color:#12263A; }
.step span { opacity:.75; font-size:.93rem; }
.timeline { display:flex; border-radius:14px; overflow:hidden; margin:.4rem 0 .5rem; }
.timeline div { flex:1; padding:.8rem .5rem; text-align:center; color:#fff; font-size:.86rem; font-weight:700; line-height:1.5; }
.empty { text-align:center; opacity:.6; padding:.6rem 0 1rem; }
.disclaimer { background:#12263A; color:#fff; border-radius:14px; padding:.85rem 1.2rem; margin-top:1.4rem; font-size:.92rem; line-height:1.7; }
.stTabs [data-baseweb="tab"] { font-weight:700; font-size:1.02rem; padding:.6rem 1.1rem; }
[data-testid="stFileUploaderDropzone"] { border:2px dashed #E85D4A; border-radius:16px; background:#fff; }
.stButton > button[kind="primary"] { background:#E85D4A; border:none; border-radius:12px; font-weight:800; padding:.6rem 1.2rem; }
</style>
"""
rtl_css = ".block-container { direction: rtl; text-align: right; }" if lang == "ar" else ""
st.markdown(CSS.replace("__RTL__", rtl_css), unsafe_allow_html=True)


def html(s: str):
    """يشيل المسافات اللي في أول كل سطر عشان Markdown ما يعتبرهاش كود."""
    st.markdown("".join(line.strip() for line in s.splitlines()), unsafe_allow_html=True)


def card(title, items=None, kind="", numbered=False, text=None):
    body = ""
    if text:
        body = f"<p>{esc(text)}</p>"
    elif items:
        tag = "ol" if numbered else "ul"
        body = f"<{tag}>" + "".join(f"<li>{esc(i)}</li>" for i in items) + f"</{tag}>"
    html(f'<div class="card {kind}"><h4>{esc(title)}</h4>{body}</div>')


def disclaimer():
    html(f'<div class="disclaimer">{esc(t["disclaimer"])}</div>')


def steps_card():
    rows = ""
    for i in (1, 2, 3):
        head, sub = t[f"step_{i}"]
        rows += f'<div class="step"><div class="n">{i}</div><div><b>{esc(head)}</b><span>{esc(sub)}</span></div></div>'
    html(f'<div class="card"><h4>{esc(t["steps_title"])}</h4>{rows}</div>')


# ---------------- الهيدر ----------------
html(
    f"""
<div class="hero"><div class="icon">🩹</div><div><h1>{esc(t['hero_title'])}</h1><p>{esc(t['hero_sub'])}</p></div></div>
<div class="chips"><span class="chip">{esc(t['chip_1'])}</span><span class="chip">{esc(t['chip_2'])}</span><span class="chip">{esc(t['chip_3'])}</span></div>
"""
)

tab_home, tab_guide, tab_about = st.tabs([t["nav_home"], t["nav_guide"], t["nav_about"]])


# ---------------- عرض النتيجة ----------------
def render_result(top, conf, probs):
    info = INJURIES.get(top, {}).get(lang, {"name": top, "what": "", "causes": [], "first_aid": [], "see_doctor": []})
    color = COLORS.get(top, "#E85D4A")
    html(
        f"""
<div class="card"><div class="rh">
<div class="ring" style="--p:{conf * 100:.0f};--c:{color}"><span>{conf * 100:.0f}%</span></div>
<div><div class="muted">{esc(t['predicted_disease'])}</div>
<div class="rname">{ICONS.get(top, '🩹')} {esc(info['name'])}</div>
<span class="badge" style="background:{color}">{esc(t['confidence'])}: {conf * 100:.1f}%</span></div>
</div></div>
"""
    )
    if conf < LOW_CONFIDENCE_THRESHOLD:
        st.warning(t["low_conf"])

    bars = ""
    for k, p in sorted(probs.items(), key=lambda kv: -kv[1]):
        name = INJURIES.get(k, {}).get(lang, {}).get("name", k)
        bars += (
            f'<div class="pb"><div class="pb-top"><span>{esc(name)}</span><b>{p * 100:.1f}%</b></div>'
            f'<div class="pb-track"><div class="pb-fill" style="width:{p * 100:.1f}%;background:{COLORS.get(k, "#888")}"></div></div></div>'
        )
    html(f'<div class="card"><h4>{esc(t["probs_title"])}</h4>{bars}</div>')

    if info.get("what"):
        card(t["what_is"], text=info["what"], kind="info")
    if info.get("causes"):
        card(t["causes"], info["causes"])
    if info.get("first_aid"):
        card(t["first_aid"], info["first_aid"], kind="help", numbered=True)
    if info.get("see_doctor"):
        card(t["see_doctor"], info["see_doctor"], kind="doctor")
    if info.get("note"):
        st.info(f"**{t['note']}:** {info['note']}")
    if top == "bruise":
        st.success(t["bruise_more"])


# ---------------- صفحة التحليل ----------------
with tab_home:
    if not model_files_exist():
        st.error(t["model_missing"])
    else:
        left, right = st.columns([5, 6], gap="large")
        src, image = None, None

        with left:
            html(f'<div class="card dark"><h4>{esc(t["photo_title"])}</h4><p>{esc(t["tips"])}</p></div>')
            uploaded = st.file_uploader(t["upload_label"], type=["jpg", "jpeg", "png"], help=t["upload_help"])
            with st.expander(t["camera_label"]):
                shot = st.camera_input(t["camera_label"], label_visibility="collapsed")
            src = shot or uploaded
            if src is not None:
                try:
                    image = Image.open(src)
                    image.load()
                except (UnidentifiedImageError, OSError):
                    image = None
                    st.error(t["bad_image"])
            if image is not None:
                st.image(image, caption=t["uploaded_image"], width=420)
            key = f"{getattr(src, 'name', '')}-{getattr(src, 'size', '')}" if src is not None else None
            clicked = st.button(t["analyze_btn"], type="primary", disabled=image is None)
            if clicked and image is not None:
                with st.spinner(t["analyzing"]):
                    st.session_state["res"] = (key, predict_image(image))

        with right:
            res = st.session_state.get("res")
            if image is None or not res or res[0] != key:
                steps_card()
                html(f'<div class="empty">{esc(t["empty_hint"])}</div>')
            else:
                top, conf, probs, out_of_dist = res[1]
                if out_of_dist:
                    st.error(t["not_skin"])
                else:
                    render_result(top, conf, probs)


# ---------------- صفحة دليل الكدمات ----------------
with tab_guide:
    g = BRUISE_GUIDE[lang]
    bruise = INJURIES["bruise"][lang]
    st.subheader(t["guide_title"])
    st.write(g["types_intro"])
    c1, c2 = st.columns(2)
    for i, (name, desc) in enumerate(g["types"]):
        with (c1 if i % 2 == 0 else c2):
            card(name, text=desc, kind="info")

    st.subheader(g["non_trauma_title"])
    st.write(g["non_trauma_intro"])
    html('<div class="chips">' + "".join(f'<span class="chip">{esc(x)}</span>' for x in g["non_trauma"]) + "</div>")
    st.warning(g["non_trauma_warn"])

    st.subheader(g["colors_title"])
    html('<div class="timeline">' + "".join(
        f'<div style="background:{TIMELINE[i % 4]}">{esc(x)}</div>' for i, x in enumerate(g["colors"])) + "</div>")
    st.caption(g["colors_note"])

    d1, d2 = st.columns(2)
    with d1:
        card(t["guide_first_aid"], bruise["first_aid"], kind="help", numbered=True)
    with d2:
        card(t["see_doctor"], bruise["see_doctor"], kind="doctor")


# ---------------- صفحة عن المشروع ----------------
with tab_about:
    st.subheader(t["about_title"])
    st.write(t["about_intro"])

    metrics = load_metrics()
    if metrics and "test_accuracy" in metrics:
        m1, m2, m3 = st.columns(3)
        m1.metric(t["about_acc"], f"{metrics['test_accuracy'] * 100:.1f}%")
        m2.metric("Classes", len(metrics.get("class_names", [])))
        m3.metric("Test images", metrics.get("split", {}).get("test", "-"))

    a1, a2 = st.columns(2)
    with a1:
        card(t["about_how_title"], t["about_how"], numbered=True, kind="info")
        card(t["about_data_title"], text=t["about_data"])
    with a2:
        card(t["about_model_title"], text=t["about_model"])
        card(t["about_limits_title"], t["about_limits"], kind="doctor")

disclaimer()
