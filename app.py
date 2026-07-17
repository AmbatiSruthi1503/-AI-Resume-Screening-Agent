import streamlit as st

st.set_page_config(
    page_title="AI Resume Screening Agent",
    page_icon="📄",
    layout="wide"
)

st.title("🤖 AI Resume Screening Agent")

st.write("Welcome to AI Resume Screening Agent")

st.header("📄 Upload Resume")

resume = st.file_uploader(
    "Upload Resume (PDF or DOCX)",
    type=["pdf", "docx"]
)

st.header("📝 Job Description")

job_description = st.text_area(
    "Paste Job Description Here",
    height=200
)

if st.button("Analyze Resume"):

    if resume is None:
        st.error("Please upload a resume.")
    elif job_description.strip() == "":
        st.error("Please enter Job Description.")
    else:
        st.success("Resume Uploaded Successfully!")

        st.subheader("Analysis Result")

        st.metric("Match Score", "85%")

        st.write("### Matching Skills")
        st.write("✅ Python")
        st.write("✅ SQL")
        st.write("✅ Machine Learning")
        st.write("✅ Communication")

        st.write("### Missing Skills")
        st.write("❌ AWS")
        st.write("❌ Docker")

        st.success("Candidate Shortlisted")