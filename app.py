import streamlit as st

st.set_page_config(page_title="AI Resume Analyzer")

st.title("📄 AI Resume Analyzer")

resume = st.text_area("Paste Resume")
job = st.text_area("Paste Job Description")

if st.button("Analyze"):
    if resume and job:
        resume_words = set(resume.lower().split())
        job_words = set(job.lower().split())

        matched = resume_words.intersection(job_words)

        score = (len(matched) / len(job_words)) * 100

        st.success(f"✅ Match Score: {round(score,2)}%")
    else:
        st.warning("Please fill both fields")
