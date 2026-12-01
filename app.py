import json
from pathlib import Path

import streamlit as st
from PIL import Image

st.set_page_config(page_title="PlantCare AI", page_icon="🌱", layout="centered")

DATA_PATH = Path(__file__).parent / "data" / "plant_care.json"
with DATA_PATH.open("r", encoding="utf-8") as f:
    PLANTS = json.load(f)

st.markdown("""
<style>
.stApp { background: #e5f1df; color: #183d2b; }
h1, h2, h3 { color: #174b32; }
div.stButton > button { background: #174b32; color: white; border-radius: 12px; }
</style>
""", unsafe_allow_html=True)

st.title("🌱 PlantCare AI")
st.caption("An intelligent assistant for understanding indoor plant care")

st.header("📷 التعرف على النبات بالصورة")
st.write("ارفعي صورة النبتة، ثم اختاري اسمها من القائمة. ملاحظة: اختيار الاسم هنا تجريبي وليس تعرّفًا آليًا فعليًا.")
uploaded = st.file_uploader("ارفعي صورة النبات", type=["jpg", "jpeg", "png"])

if uploaded:
    try:
        image = Image.open(uploaded).convert("RGB")
        st.image(image, caption="صورة النبات", use_container_width=True)
    except Exception:
        st.error("تعذر فتح الصورة. جربي صورة بصيغة JPG أو PNG.")

plant_names = list(PLANTS.keys())
selected_plant = st.selectbox("اختاري النبات", plant_names)

st.divider()
st.header("💧 ظروف نمو النبات")
moisture = st.slider("رطوبة التربة (%)", 0, 100, 36)
light = st.slider("شدة الإضاءة (Lux)", 0, 10000, 1000, step=100)
temperature = st.slider("درجة الحرارة (°C)", 0, 45, 24)

if st.button("تحليل حالة النبات", use_container_width=True):
    info = PLANTS[selected_plant]
    issues = []
    if moisture < info["moisture_min"]:
        issues.append("التربة جافة أكثر من النطاق المقترح؛ افحصي التربة قبل الري.")
    elif moisture > info["moisture_max"]:
        issues.append("رطوبة التربة مرتفعة؛ تأكدي من تصريف الماء قبل إضافة المزيد.")
    if light < info["light_min"]:
        issues.append("الإضاءة أقل من النطاق المقترح؛ جرّبي مكانًا أكثر إضاءة بشكل غير مباشر.")
    elif light > info["light_max"]:
        issues.append("الإضاءة أعلى من النطاق المقترح؛ أبعدي النبات عن أشعة الشمس المباشرة.")
    if temperature < info["temp_min"]:
        issues.append("درجة الحرارة أقل من النطاق المقترح.")
    elif temperature > info["temp_max"]:
        issues.append("درجة الحرارة أعلى من النطاق المقترح.")

    st.subheader("🌿 نتيجة التحليل")
    st.success(f"النبات المختار: {selected_plant}")
    st.write(f"**النطاقات الإرشادية:** رطوبة {info['moisture_min']}–{info['moisture_max']}%، "
             f"إضاءة {info['light_min']}–{info['light_max']} Lux، "
             f"حرارة {info['temp_min']}–{info['temp_max']}°C.")
    if issues:
        st.warning("توجد نقاط تحتاج إلى الانتباه:")
        for item in issues:
            st.write("• " + item)
    else:
        st.success("القراءات المدخلة ضمن النطاقات الإرشادية المسجلة لهذا النبات.")
    st.caption("هذه إرشادات عامة لأغراض العرض التعليمي، وقد تختلف الاحتياجات حسب الصنف والبيئة.")

st.divider()
st.caption("PlantCare AI — Demo implementation. Image upload is supported; automatic image recognition is not included in this package.")
