import streamlit as st
from analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

st.title("📄 AI Resume Analyzer")
st.write("Upload or paste your resume and get AI-powered feedback")

# Input options
option = st.radio("Choose input method:", ["Paste Text", "Upload File"])

resume_text = ""

if option == "Paste Text":
    resume_text = st.text_area("Paste your resume here", height=200)

elif option == "Upload File":
    uploaded_file = st.file_uploader("Upload .txt file", type=["txt"])
    if uploaded_file is not None:
        resume_text = uploaded_file.read().decode("utf-8")

# Analyze button
if st.button("Analyze Resume"):
    if resume_text.strip() != "":
        with st.spinner("Analyzing..."):
            result = analyze_resume(resume_text)
        st.success("Analysis Complete ✅")
        st.write(result)
    else:
        st.warning("Please provide resume text")