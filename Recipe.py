import streamlit as st
import pandas as pd

st.set_page_config(page_title="مدیریت رسپی کافه", page_icon="🥞", layout="centered")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn&display=swap');
    * { font-family: 'Vazirmatn', sans-serif; direction: rtl; text-align: right; }
    .stButton>button { width: 100%; border-radius: 10px; height: 3em; background-color: #27ae60; color: black; }
    .total-box { padding: 20px; border-radius: 15px; background-color: #152e38; border: 2px solid #4CAF50; }
    </style>
    """, unsafe_allow_html=True)

st.title("👨‍🍳 سیستم محاسبه بهای تمام‌شده")

if 'ingredients' not in st.session_state:
    st.session_state.ingredients = {
        "بکینگ پودر": 50000,
        "شکر": 35000,
        "آرد": 28000,
        "شیر (لیتر)": 30000,
        "تخم مرغ (عدد)": 5000,
        "قهوه": 800000
    }

if 'recipe_items' not in st.session_state:
    st.session_state.recipe_items = []

with st.expander("➕ افزودن یا ویرایش قیمت مواد اولیه"):
    new_name = st.text_input("نام ماده (مثلاً: پودر کاکائو)")
    new_price = st.number_input("قیمت واحد (تومان)", min_value=0, step=1000)
    if st.button("ذخیره در لیست"):
        st.session_state.ingredients[new_name] = new_price
        st.success(f"{new_name} با قیمت {new_price} ذخیره شد.")

st.divider()

st.subheader("📝 ساخت رسپی جدید")

col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    selected_item = st.selectbox("انتخاب ماده:", list(st.session_state.ingredients.keys()))
with col2:
    amount = st.number_input("مقدار:", min_value=0.0, step=1.0)
with col3:

    unit = "گرم/میل"
    if "عدد" in selected_item: unit = "عدد"
    st.write(f"\n واحد: {unit}")

if st.button("➕ افزودن به لیست رسپی"):
    unit_price = st.session_state.ingredients[selected_item]

    if unit == "گرم/میل":
        item_cost = (unit_price * amount) / 1000
    else:
        item_cost = unit_price * amount
    
    st.session_state.recipe_items.append({
        "ماده": selected_item,
        "مقدار": amount,
        "هزینه (تومان)": item_cost
    })


if st.session_state.recipe_items:
    st.write("### جزییات رسپی:")
    df = pd.DataFrame(st.session_state.recipe_items)
    st.table(df)
    
    total_cost = df["هزینه (تومان)"].sum()
    
    st.markdown(f"""
        <div class="total-box">
            <h3 style="text-align: center;"> مجموع بهای تمام‌شده:</h3>
            <h1 style="text-align: center; color: #2ecc71;">{total_cost:,.0f} تومان</h1>
        </div>
    """, unsafe_allow_html=True)

    if st.button("🗑️ پاک کردن کل لیست"):
        st.session_state.recipe_items = []
        st.rerun()

else:
    st.info("هنوز ماده‌ای به رسپی اضافه نشده است.")

st.markdown("<p style='text-align: center; color: #326587; margin-top: 50px;'>توسعه یافته برای کافه شما ☕</p>", unsafe_allow_html=True)