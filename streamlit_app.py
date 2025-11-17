import streamlit as st
import pandas as pd

st.set_page_config(page_title="Bike Sales Data Panel")

st.title("🚲 Bike Sales - Data Panel")
st.write("نظام لإدخال بيانات مبيعات الدراجات بسهولة")

# --- Form Inputs ---
st.header("إدخال بيانات الدراجة المباعة")

bike_type = st.selectbox("نوع الدراجة", ["Mountain Bike", "Road Bike", "Electric Bike", "Kids Bike"])

bike_color = st.selectbox("لون الدراجة", ["Black", "White", "Red", "Blue", "Green"])

frame_size = st.selectbox("حجم الإطار (Frame Size)", ["Small", "Medium", "Large", "XL"])

price = st.number_input("السعر بالدينار", min_value=1, max_value=5000, value=200)

customer_name = st.text_input("اسم الزبون")
customer_phone = st.text_input("رقم الهاتف")

payment_method = st.selectbox("طريقة الدفع", ["Cash", "Credit Card", "Debit Card", "Online Payment"])

notes = st.text_area("ملاحظات إضافية")

submitted = st.button("💾 احفظ البيانات")

# --- Save Data ---
if submitted:
    new_data = {
        "Bike Type": bike_type,
        "Color": bike_color,
        "Frame Size": frame_size,
        "Price": price,
        "Customer Name": customer_name,
        "Phone": customer_phone,
        "Payment Method": payment_method,
        "Notes": notes
    }

    try:
        df = pd.read_csv("bikes_sales.csv")
        df = df.append(new_data, ignore_index=True)
    except:
        df = pd.DataFrame([new_data])

    df.to_csv("bikes_sales.csv", index=False)

    st.success("تم حفظ البيانات بنجاح!")
    st.dataframe(df.tail(5))