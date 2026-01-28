import streamlit as st
import openai
from docx import Document
from PyPDF2 import PdfReader
import tempfile
import os

# 🔐 SET YOUR OPENAI KEY
import os
openai.api_key = st.secrets["sP6PPEOHnM_iFLAHwnZlehZC_nkPs55mPw8QK6u9cZQ37MLoA"]

st.set_page_config(page_title="FormatFix AI", layout="centered")

# 🎯 APP HEADER
st.title("📄 FormatFix AI")
st.subheader("Fix your assignment formatting in 60 seconds")

st.write("Supports **APA**, **IEEE**, and **Harvard** formats.")

# 📥 INPUT SECTION
input_method = st.radio("Choose input method:", ["Paste Text", "Upload File"])

text_input = ""

if input_method == "Paste Text":
    text_input = st.text_area("Paste your assignment text here:", height=250)

else:
    uploaded_file = st.file_uploader("Upload DOCX or PDF", type=["docx", "pdf"])
    if uploaded_file:
        if uploaded_file.name.endswith(".pdf"):
            reader = PdfReader(uploaded_file)
            for page in reader.pages:
                text_input += page.extract_text()
        else:
            doc = Document(uploaded_file)
            for para in doc.paragraphs:
                text_input += para.text + "\n"

# 🎓 FORMAT SELECTION
format_style = st.selectbox(
    "Select formatting style:",
    ["APA", "IEEE", "Harvard"]
)

# 🚀 AI PROCESS
def format_assignment(text, style):
    prompt = f"""
You are an academic formatting assistant.

Format the following assignment strictly in {style} style.
Apply:
- Proper headings
- Margins
- Font recommendations
- Citation style
- Professional academic tone

Text:
{text}
"""

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content

# 🟢 ACTION BUTTON
if st.button("✨ Fix & Format"):
    if not text_input.strip():
        st.warning("Please provide assignment text.")
    else:
        with st.spinner("Formatting your assignment..."):
            formatted_text = format_assignment(text_input, format_style)

        # 📄 CREATE DOCX
        doc = Document()
        for line in formatted_text.split("\n"):
            doc.add_paragraph(line)

        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".docx")
        doc.save(temp_file.name)

        st.success("✅ Formatting complete!")

        with open(temp_file.name, "rb") as file:
            st.download_button(
                label="⬇ Download Formatted Assignment",
                data=file,
                file_name="Formatted_Assignment.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

# ⚠ DISCLAIMER
st.markdown("---")
st.caption("⚠ This tool assists with formatting only. Follow your university’s academic integrity policies.")
