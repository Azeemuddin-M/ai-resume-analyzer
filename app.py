import streamlit as st
import PyPDF2
from analyzer import analyze_resume, match_resume_job

st.set_page_config(page_title="AI Career Assistant", page_icon="🚀")

st.title("🚀 AI Career Assistant")
st.write("Analyze your resume and match it with job descriptions")

# Input options
option = st.radio("Choose input method:", ["Paste Text", "Upload File"])

resume_text = ""

if option == "Paste Text":
    resume_text = st.text_area("Paste your resume here", height=200)

elif option == "Upload File":
    uploaded_file = st.file_uploader("Upload .txt or .pdf file", type=["txt", "pdf"])

    if uploaded_file is not None:
        if uploaded_file.type == "application/pdf":
            pdf_reader = PyPDF2.PdfReader(uploaded_file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            resume_text = text
        else:
            resume_text = uploaded_file.read().decode("utf-8")

# Job Description
st.subheader("📋 Job Description (Optional)")
job_desc = st.text_area("Paste job description here", height=150)

# Analyze
if st.button("Analyze"):
    if resume_text.strip() != "":
        with st.spinner("Analyzing..."):

            result = analyze_resume(resume_text)

            if job_desc.strip() != "":
                match_result = match_resume_job(resume_text, job_desc)

        st.success("Analysis Complete ✅")

        st.subheader("📄 Resume Analysis")
        st.write(result)

        if job_desc.strip() != "":
            st.subheader("🎯 Job Match Analysis")
            st.write(match_result)

    else:
        st.warning("Please provide resume text")