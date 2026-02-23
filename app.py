import streamlit as st
from resume_parser import extract_text_from_pdf
from nlp_engine import compute_similarity
from scoring import skill_analysis
import re

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# ======================
# SIDEBAR CONTROLS
# ======================

st.sidebar.title("⚙ Scoring Settings")

semantic_weight = st.sidebar.slider(
    "Semantic Similarity Weight",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.05
)

skill_weight = 1 - semantic_weight

st.sidebar.markdown(f"Skill Weight Automatically Set To: **{round(skill_weight,2)}**")

st.title("📄 AI Resume Match Analyzer")
st.markdown("Upload your resume and compare it with a job description.")

# -------- File Upload --------
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# -------- Job Description --------
job_description = st.text_area("Paste Job Description Here")

def highlight_keywords(text, matched_skills, missing_skills):
    highlighted_text = text

    # Highlight matched skills in green
    for skill in matched_skills:
        pattern = re.compile(rf"\b{re.escape(skill)}\b", re.IGNORECASE)
        highlighted_text = pattern.sub(
            lambda match: f"<span style='background-color:#1e7e34; color:white; padding:2px 4px; border-radius:4px;'>{match.group()}</span>",
            highlighted_text
        )

    # Highlight missing skills in red
    for skill in missing_skills:
        pattern = re.compile(rf"\b{re.escape(skill)}\b", re.IGNORECASE)
        highlighted_text = pattern.sub(
            lambda match: f"<span style='background-color:#1e7e34; color:white; padding:2px 4px; border-radius:4px;'>{match.group()}</span>",
            highlighted_text
        )

    return highlighted_text

# -------- Analyze Button --------
if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload a resume.")

    elif not job_description:
        st.warning("Please paste a job description.")

    else:
        # Extract text
        resume_text = extract_text_from_pdf(uploaded_file)

        # Semantic similarity
        similarity = float(compute_similarity(resume_text, job_description))
        semantic_percentage = round(similarity * 100, 2)

        # Skill analysis
        matched, missing, overlap_score = skill_analysis(
            resume_text, job_description
        )

        skill_percentage = round(overlap_score * 100, 2)

        # Smart weighted final score
        final_score = (semantic_weight * similarity) + (skill_weight * overlap_score)
        final_percentage = round(final_score * 100, 2)

        st.success("Analysis Complete!")

        # ===========================
        # SUMMARY CARD
        # ===========================

        st.divider()

        with st.container():
            col1, col2, col3 = st.columns(3)

            col1.metric("🏆 Final Score", f"{final_percentage}%")
            col2.metric("📊 Semantic Match", f"{semantic_percentage}%")
            col3.metric("🧠 Skill Match", f"{skill_percentage}%")

        st.progress(min(max(final_score, 0.0), 1.0))

        # Category Badge
        if final_percentage >= 75:
            st.success("🟢 Strong Match — Excellent alignment with job requirements.")
        elif final_percentage >= 50:
            st.warning("🟡 Moderate Match — Some improvement recommended.")
        else:
            st.error("🔴 Weak Match — Significant skill gaps detected.")

        st.divider()

        # ===========================
        # DETAILED BREAKDOWN
        # ===========================

        st.subheader("📈 Score Breakdown")

        st.markdown(f"""
        **Final Score Formula:**

        Final Score =  
        `{semantic_weight} × Semantic Similarity`  
        `+ {round(skill_weight, 2)} × Skill Overlap`
        """)

        semantic_contribution = round(semantic_weight * semantic_percentage, 2)
        skill_contribution = round(skill_weight * skill_percentage, 2)

        st.info(
            f"Semantic Contribution: {semantic_contribution}%\n\n"
            f"Skill Contribution: {skill_contribution}%"
        )

        st.divider()

        # ===========================
        # SKILL ANALYSIS SECTION
        # ===========================

        st.subheader("🧠 Skill Gap Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### ✅ Matched Skills")
            if matched:
                for skill in sorted(matched):
                    st.write(f"✔ {skill}")
            else:
                st.write("No matched skills found.")

        with col2:
            st.markdown("### ❌ Missing Skills")
            if missing:
                for skill in sorted(missing):
                    st.write(f"✘ {skill}")
            else:
                st.write("No missing skills 🎉")

        st.divider()

        st.subheader("📄 Resume & Job Description Analysis")

        with st.expander("🔍 View Highlighted Resume"):
            highlighted_resume = highlight_keywords(
                resume_text,
                matched,
                missing
            )
            st.markdown(highlighted_resume, unsafe_allow_html=True)

        with st.expander("📋 View Highlighted Job Description"):
            highlighted_jd = highlight_keywords(
                job_description,
                matched,
                missing
            )
            st.markdown(highlighted_jd, unsafe_allow_html=True)

        # ===========================
        # IMPROVEMENT SUGGESTIONS
        # ===========================

        if missing:
            st.subheader("🚀 Recommended Improvements")

            st.markdown("""
        To improve your match score:

        - Add missing technical skills to your resume.
        - Include relevant project experience.
        - Mention tools and frameworks explicitly.
        - Tailor resume keywords to job description.
        """)