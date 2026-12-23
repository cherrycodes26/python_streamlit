import streamlit as st

st.title("My First Streamlit Application")

st.header("Employee Information")

name = st.text_input("Enter employee name")

age = st.number_input("Enter age", min_value=18, max_value=100)

department = st.selectbox(
    "Select department",
    ["Data Engineering", "Testing", "Development", "HR"]
)

if st.button("Submit"):
    st.success("Employee information submitted!")

    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Department:", department)





    