# app.py
import streamlit as st
from datetime import date, timedelta

st.set_page_config(
    page_title="Pregnancy Week Calculator",
    page_icon="🤰",
    layout="centered",
)

st.title("🤰 Pregnancy Week Calculator")
st.caption(
    "Informational calculator for gestational age based on an estimated LMP (Last Menstrual Period) date. "
    "Not medical advice."
)

st.subheader("Enter dates")

col1, col2 = st.columns(2)

with col1:
    lmp_date = st.date_input(
        "Estimated LMP date (as given by your clinician)",
        value=date.today() - timedelta(days=70),  # ~10 weeks ago
        help="This is the estimated first day of the last menstrual period used for pregnancy dating."
    )

with col2:
    target_date = st.date_input(
        "Date to check",
        value=date.today(),
        help="The date you want to know the pregnancy week for."
    )

st.divider()

def gestational_age(lmp: date, on_date: date):
    """Return gestational age as (weeks, days) and total days since LMP."""
    delta_days = (on_date - lmp).days
    weeks = delta_days // 7
    days = delta_days % 7
    return weeks, days, delta_days

weeks, days, delta_days = gestational_age(lmp_date, target_date)

# EDD: 40 weeks (280 days) from LMP
edd = lmp_date + timedelta(days=280)

def trimester_for(weeks_num: int) -> str:
    # Common clinical convention (approx):
    # 1st: 0–13w6d, 2nd: 14–27w6d, 3rd: 28+
    if weeks_num < 14:
        return "1st trimester"
    if weeks_num < 28:
        return "2nd trimester"
    return "3rd trimester"

if delta_days < 0:
    st.error(
        "The selected date is *before* the estimated LMP date. "
        "Please choose a date on or after the LMP date."
    )
else:
    # Display main result
    st.markdown(
        f"""
### Results for **{target_date.strftime('%Y-%m-%d')}**

- Gestational age: **{weeks} weeks + {days} days**  
- Trimester: **{trimester_for(weeks)}**  
- Estimated due date (40 weeks from LMP): **{edd.strftime('%Y-%m-%d')}**
"""
    )

    # Helpful context/warnings (optional)
    if weeks < 4:
        st.info("This is very early pregnancy dating. Many clinicians confirm dating with ultrasound.")
    if weeks >= 42:
        st.warning("This is beyond 42 weeks. Please consult your clinician for accurate guidance.")

    # Progress bar for 40 weeks
    progress = min(max(delta_days / 280, 0.0), 1.0)
    st.markdown("#### Progress toward 40 weeks")
    st.progress(progress)

st.divider()
with st.expander("Notes (read this)", expanded=False):
    st.write(
        "- This tool uses the estimated LMP date for pregnancy dating.\n"
        "- Estimated due date is calculated as LMP + 280 days (40 weeks).\n"
        "- This is informational only and not a substitute for medical advice."
    )
