import streamlit as st
import math

# Вэб хуудасны гарчиг болон өнгө
st.set_page_config(page_title="CU Salary Calculator", page_icon="💜")

st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stButton>button {
        width: 100%;
        background-color: #96C11F;
        color: white;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("💜 CU Цалингийн Төлөвлөгч")
st.info("Өмнөх Баасан - Энэ Пүрэв хүртэлх ээлжээ сонгоно уу.")

# --- Тохиргоо ---
col1, col2 = st.columns(2)
with col1:
    level = st.selectbox("Таны Level (Career):", [1, 2, 3, 4, 5, 6])
with col2:
    stress_pct = st.selectbox("Ачааллын нэмэгдэл:", ["0%", "10%", "20%", "30%"], index=2)

levels = {1: 5500, 2: 5800, 3: 6100, 4: 6400, 5: 6700, 6: 7000}
hourly_wage = levels[level]
stress_rate = float(stress_pct.replace("%", "")) / 100

# --- Ээлжүүд ---
st.subheader("🗓️ 7 хоногийн хуваарь")
options = ["Амрах", "08-16 (Өглөө)", "16-00 (Орой)", "00-08 (Шөнө)"]
shifts_data = {
    "Амрах": (0, 0), 
    "08-16 (Өглөө)": (8, 0), 
    "16-00 (Орой)": (8, 2), 
    "00-08 (Шөнө)": (8, 6)
}

days = ["Баасан (Өмнөх)", "Бямба (Өмнөх)", "Ням (Өмнөх)", "Даваа (Энэ)", "Мягмар (Энэ)", "Лхагва (Энэ)", "Пүрэв (Энэ)"]
selected_shifts = []

# Өдөр бүрийг гоё харагдуулахын тулд багана ашиглав
for day in days:
    choice = st.selectbox(f"{day}:", options, key=day)
    selected_shifts.append(choice)

# --- Тооцоолол ---
st.divider()
is_last_week = st.checkbox("Татварын хөнгөлөлт эдлэх (18,000₮)")

if st.button("ЦАЛИН БОДОХ"):
    total_hours = 0
    night_hours = 0
    work_days = 0

    for shift in selected_shifts:
        h, n = shifts_data[shift]
        total_hours += h
        night_hours += n
        if h > 0: work_days += 1

    if work_days > 0:
        base_pay = total_hours * hourly_wage
        night_bonus = night_hours * hourly_wage * 0.56
        stress_bonus = base_pay * stress_rate
        transport = work_days * 2000
        
        total_gross = base_pay + night_bonus + stress_bonus + transport
        
        ndsh = total_gross * 0.115
        taxable = total_gross - ndsh
        tax_discount = 18000 if is_last_week else 0
        tax = (taxable * 0.10) - tax_discount
        if tax < 0: tax = 0
        
        net_salary = total_gross - ndsh - tax
        
        # Үр дүнгийн карт
        st.balloons()
        st.success(f"### 💰 Гар дээр ирэх: {net_salary:,.0f} ₮")
        
        res_col1, res_col2 = st.columns(2)
        with res_col1:
            st.write(f"**Нийт цаг:** {total_hours}ц")
            st.write(f"**Шөнийн цаг:** {night_hours}ц")
            st.write(f"**Нийт Цалин:** {total_gross:,.0f} ₮")
        with res_col2:
            st.write(f"**Ачаалал:** {stress_bonus:,.0f} ₮")
            st.write(f"**НДШ:** {ndsh:,.0f} ₮")
            st.write(f"**Орлогын татвар:** {tax:,.0f} ₮")
    else:
        st.warning("Ядаж нэг ажилласан өдөр сонгоно уу!")
