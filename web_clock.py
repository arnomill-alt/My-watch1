import streamlit as st
from datetime import datetime
from dateutil.relativedelta import relativedelta

st.title("מונה תאריכים אינטרנטי")

# בחירת תאריך בעזרת רכיב של לוח שנה מובנה
target_date = st.date_input("בחר תאריך יעד:")
today = datetime.now()

if st.button("חשב זמן"):
    target_dt = datetime(target_date.year, target_date.month, target_date.day)
    diff = relativedelta(target_dt, today)
    
    if target_dt < today:
        st.error("התאריך הזה כבר עבר!")
    else:
        st.success(f"נותרו בדיוק: {diff.months} חודשים, {diff.days // 7} שבועות ו-{diff.days % 7} ימים.")