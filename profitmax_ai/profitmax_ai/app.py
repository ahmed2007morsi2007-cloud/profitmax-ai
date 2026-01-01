import streamlit as st
import pandas as pd
import requests

# عنوان الصفحة
st.title("📈 ProfitMax AI — MVP")
st.write("حساب التكلفة والربح للمنتجات وتحليل السوق")

# Sidebar
st.sidebar.header("إعدادات")
safe_margin = st.sidebar.slider("هامش الربح الآمن %", 0, 100, 20)
bold_margin = st.sidebar.slider("هامش الربح الجريء %", 0, 100, 40)
ai_enabled = st.sidebar.checkbox("AI مفعل", value=True)

# المدخلات الرئيسية
st.header("مدخلات المنتج")
product_name = st.text_input("اسم المنتج", "بيض")
sale_type = st.selectbox("نوع البيع", ["جملة", "تجزئة"])
date = st.date_input("التاريخ")
units = st.number_input("عدد الوحدات", min_value=0, value=100)
cost_per_unit = st.number_input("سعر شراء الوحدة", min_value=0.0, value=10.0)
extra_expenses = st.number_input("مصاريف إضافية", min_value=0.0, value=5.0)
loss_percent = st.number_input("فاقد %", min_value=0.0, max_value=100.0, value=2.0)
market_price = st.number_input("سعر السوق (تقديري)", min_value=0.0, value=20.0)

# زر الحساب
if st.button("🔍 احسب الآن"):
    total_cost = units * cost_per_unit + extra_expenses
    available_units = units * (1 - loss_percent / 100)
    actual_unit_cost = total_cost / available_units

    safe_price = actual_unit_cost * (1 + safe_margin / 100)
    bold_price = actual_unit_cost * (1 + bold_margin / 100)

    profit_safe = (safe_price - actual_unit_cost) * available_units
    profit_bold = (bold_price - actual_unit_cost) * available_units

    # KPIs
    st.subheader("🔑 النتائج")
    st.metric("إجمالي التكاليف", f"{total_cost:.2f}")
    st.metric("الكمية المتاحة للبيع", f"{available_units:.2f}")
    st.metric("تكلفة الوحدة الفعلية", f"{actual_unit_cost:.2f}")

    # جدول الأسعار المقترحة
    df = pd.DataFrame({
        "طريقة البيع": ["آمن", "جريء"],
        "السعر المقترح": [safe_price, bold_price],
        "الربح المتوقع": [profit_safe, profit_bold]
    })
    st.subheader("📊 جدول الأسعار المقترحة")
    st.dataframe(df)

    # --- تحليل السوق للبيض ---
    st.subheader("📈 تحليل السوق")

    try:
        # مثال API وهمي، استبدل بالرابط الفعلي
        response = requests.get("https://api.example.com/egg_price_today")
        data = response.json()
        market_egg_price_today = data.get("price", market_price)
    except:
        market_egg_price_today = market_price  # لو API فشل نستخدم السعر اللي دخله المستخدم

    market_trend = "زيادة" if market_egg_price_today > market_price else "انخفاض"

    st.write(f"سعر السوق اليوم للبيض: {market_egg_price_today:.2f} جنيه")
    st.write(f"اتجاه السوق الحالي: {market_trend}")

    # سعر بيع مقترح للبيض
    suggested_egg_price = market_egg_price_today * (1 + safe_margin / 100)
    st.write(f"سعر بيع مقترح للبيض اليوم: {suggested_egg_price:.2f} جنيه")

    # --- نصائح لزيادة الربح وتقليل الخسارة ---
    st.subheader("💡 نصائح اليوم")

    if safe_price < market_egg_price_today:
        st.success(f"يمكنك البيع بسعر آمن أعلى من التكلفة: {safe_price:.2f} جنيه لتحقيق ربح مستقر")
    else:
        st.warning("السوق ضعيف، حاول تخفيض السعر قليلاً لتجنب الخسارة")

    if loss_percent > 10:
        st.warning("الفاقد عالي جدًا! قلل الهدر لتحسين الربح")

    if ai_enabled:
        st.info("AI يقترح: بيع جزء من الكمية بالسعر الجريء إذا السوق صاعد")

    # أزرار تحميل
    st.download_button("تحميل CSV", df.to_csv(index=False), file_name="report.csv")
    st.download_button("تحميل تقرير TXT", f"تقرير {product_name}", file_name="report.txt")
