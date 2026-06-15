import streamlit as st
import pdfplumber
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="AI Resume Screening System",
    layout="wide"
)

st.title("📄 AI Resume Screening System")
st.write("Compare Resume against Job Description")

# -------------------------------
# SKILLS DATABASE
# -------------------------------
skills_db = [
    "python",
    "java",
    "sql",
    "machine learning",
    "deep learning",
    "data analysis",
    "power bi",
    "excel",
    "aws",
    "docker",
    "nlp",
    "tensorflow",
    "pandas",
    "numpy",
    "flask",
    "streamlit",
    "tableau",
    "git",
    "github"
]

# -------------------------------
# PDF TEXT EXTRACTION
# -------------------------------
def extract_text(pdf_file):
    text = ""

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + " "

    return text.lower()

# -------------------------------
# FILE UPLOAD
# -------------------------------
uploaded_resume = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description Here",
    height=250
)

# -------------------------------
# PROCESS
# -------------------------------
if uploaded_resume and job_description:

    resume_text = extract_text(uploaded_resume)

    jd_text = job_description.lower()

    jd_skills = []

    for skill in skills_db:
        if skill in jd_text:
            jd_skills.append(skill)

    matched_skills = []

    for skill in jd_skills:
        if skill in resume_text:
            matched_skills.append(skill)

    missing_skills = list(
        set(jd_skills) - set(matched_skills)
    )

    total_skills = len(jd_skills)

    if total_skills > 0:
        match_score = (
            len(matched_skills)
            / total_skills
        ) * 100
    else:
        match_score = 0

    # -------------------------------
    # RESULTS
    # -------------------------------
    st.header("📊 Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Match Score",
        f"{match_score:.2f}%"
    )

    col2.metric(
        "JD Skills",
        total_skills
    )

    col3.metric(
        "Matched",
        len(matched_skills)
    )

    col4.metric(
        "Missing",
        len(missing_skills)
    )

    st.success("✅ Matched Skills")

    if matched_skills:
        for skill in matched_skills:
            st.write("✔", skill)

    st.error("❌ Missing Skills")

    if missing_skills:
        for skill in missing_skills:
            st.write("✖", skill)

    # -------------------------------
    # ATS RECOMMENDATIONS
    # -------------------------------
    st.info("💡 Recommendations")

    if missing_skills:
        st.write(
            "Learn the following skills to improve ATS score:"
        )

        for skill in missing_skills:
            st.write("➡", skill)
    else:
        st.write(
            "Excellent! Resume matches most requirements."
        )

    # -------------------------------
    # PIE CHART
    # -------------------------------
    st.subheader("📈 Skill Match Analysis")

    chart_data = [
        len(matched_skills),
        len(missing_skills)
    ]

    labels = [
        "Matched",
        "Missing"
    ]

    fig, ax = plt.subplots()

    ax.pie(
        chart_data,
        labels=labels,
        autopct="%1.1f%%"
    )

    st.pyplot(fig)

    # -------------------------------
    # TABLE
    # -------------------------------
    st.subheader("📋 Skill Summary")

    df = pd.DataFrame({
        "Matched Skills": pd.Series(matched_skills),
        "Missing Skills": pd.Series(missing_skills)
    })

    st.dataframe(df)

    # -------------------------------
    # REPORT DOWNLOAD
    # -------------------------------
    report = f"""
AI Resume Screening Report

Match Score: {match_score:.2f}%

Total Skills in JD: {total_skills}

Matched Skills:
{', '.join(matched_skills)}

Missing Skills:
{', '.join(missing_skills)}

Recommendations:
Learn {', '.join(missing_skills)}
"""

    st.download_button(
        label="📥 Download Report",
        data=report,
        file_name="resume_report.txt",
        mime="text/plain"
    )