import streamlit as st
from email_generator import generate_leave_email

st.set_page_config(
    page_title="GenAI Leave Email Generator",
    page_icon="📧",
    layout="centered"
)

# UI/UX CSS Styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #667eea, #764ba2);
}
.main-box {
    background: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
    margin-bottom: 20px;
}
.title {
    text-align: center;
    color: white;
    font-size: 42px;
    font-weight: bold;
    margin-bottom: 20px;
}
.stButton > button {
    width: 100%;
    background: #0072ff;
    color: white;
    border-radius: 10px;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
}
.output {
    background: #f8f9fa;
    padding: 20px;
    border-radius: 10px;
    margin-top: 20px;
    border-left: 5px solid #0072ff;
    color: #333333;
    white-space: pre-wrap; /* Yeh email ka text structure kharab nahi hone deta */
    font-family: Arial, sans-serif;
    font-size: 16px;
    line-height: 1.5;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>📧 GenAI Leave Email Generator</div>", unsafe_allow_html=True)

# Main Form Card
st.markdown("<div class='main-box'>", unsafe_allow_html=True)

employee_name = st.text_input("Employee Name")
manager_name = st.text_input("Manager Name")
reason = st.text_area("Leave Reason (e.g., Fever, Family Event, Vacation)")

# Dates in side-by-side columns
col1, col2 = st.columns(2)
with col1:
    start_date = st.date_input("Start Date")
with col2:
    end_date = st.date_input("End Date")

submit_button = st.button("Generate Email")

st.markdown("</div>", unsafe_allow_html=True)

# Button click logic (Main container box ke bahar responsive look ke liye)
if submit_button:
    with st.spinner("Generating your professional email... 🤖"):
        email_content = generate_leave_email(
            employee_name,
            manager_name,
            reason,
            start_date,
            end_date
        )
        
        # Output template render
        st.markdown(f"""
        <div class='output'>
        {email_content}
        </div>
        """, unsafe_allow_html=True)