import pandas as pd
import plotly.express as px
import streamlit as st

from utils.parser import extract_text_from_pdf

from utils.analyzer import (
    detect_skills,
    detect_resume_sections,
    calculate_ats_score,
    generate_suggestions,
    analyze_job_description,
    generate_job_recommendations,
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide",
)


# ==================================================
# APP HEADER
# ==================================================

st.title("🤖 AI Resume Analyzer")

st.write(
    "Upload your resume to analyze technical skills, resume sections, "
    "ATS compatibility, personalized improvement suggestions, "
    "and job description matching."
)

st.caption(
    "ATS compatibility scores are heuristic estimates generated "
    "by the application's rule-based analysis engine."
)

st.divider()


# ==================================================
# FILE UPLOADER
# ==================================================

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"],
    help="Upload a text-based PDF resume.",
)


# ==================================================
# RESUME PROCESSING
# ==================================================

if uploaded_file is not None:

    st.success(f"Uploaded successfully: {uploaded_file.name}")

    try:

        resume_text = extract_text_from_pdf(uploaded_file)

        if resume_text:

            # ==========================================
            # BASIC ANALYSIS
            # ==========================================

            word_count = len(resume_text.split())

            detected_skills = detect_skills(resume_text)

            present_sections, missing_sections = (
                detect_resume_sections(resume_text)
            )

            ats_score, score_breakdown = calculate_ats_score(
                resume_text,
                detected_skills,
                present_sections,
                missing_sections,
            )

            suggestions = generate_suggestions(
                resume_text,
                detected_skills,
                missing_sections,
                ats_score,
            )


            # ==========================================
            # EXTRACTED RESUME TEXT
            # ==========================================

            st.subheader("📄 Extracted Resume Text")

            with st.expander(
                "View Extracted Text",
                expanded=False,
            ):

                st.text_area(
                    "Resume Content",
                    value=resume_text,
                    height=400,
                    disabled=True,
                )

            st.info(
                f"Successfully extracted approximately "
                f"{word_count} words."
            )


            # ==========================================
            # TECHNICAL SKILLS
            # ==========================================

            st.divider()

            st.subheader("🛠️ Detected Technical Skills")

            if detected_skills:

                st.success(
                    f"{len(detected_skills)} "
                    f"technical skills detected."
                )

                skill_columns = st.columns(4)

                for index, skill in enumerate(detected_skills):

                    with skill_columns[index % 4]:

                        st.info(f"⚡ {skill}")

            else:

                st.warning(
                    "No supported technical skills were detected."
                )


            # ==========================================
            # RESUME SECTION ANALYSIS
            # ==========================================

            st.divider()

            st.subheader("📑 Resume Section Analysis")

            present_column, missing_column = st.columns(2)


            with present_column:

                st.markdown("### ✅ Present Sections")

                if present_sections:

                    for section in present_sections:

                        st.success(f"✓ {section}")

                else:

                    st.info(
                        "No important resume sections detected."
                    )


            with missing_column:

                st.markdown("### ⚠️ Missing Sections")

                if missing_sections:

                    for section in missing_sections:

                        st.warning(f"⚠ {section}")

                else:

                    st.success(
                        "All important resume sections are present!"
                    )


            # ==========================================
            # ATS COMPATIBILITY SCORE
            # ==========================================

            st.divider()

            st.subheader("📊 ATS Compatibility Score")

            score_column, words_column, skills_column = (
                st.columns(3)
            )


            with score_column:

                st.metric(
                    label="ATS Score",
                    value=f"{ats_score}/100",
                )


            with words_column:

                st.metric(
                    label="Resume Words",
                    value=word_count,
                )


            with skills_column:

                st.metric(
                    label="Skills Detected",
                    value=len(detected_skills),
                )


            st.progress(ats_score / 100)


            if ats_score >= 85:

                st.success(
                    "Strong ATS compatibility based on the "
                    "current rule-based evaluation criteria."
                )

            elif ats_score >= 70:

                st.info(
                    "Good resume compatibility, with some "
                    "opportunities for improvement."
                )

            elif ats_score >= 50:

                st.warning(
                    "Moderate ATS compatibility. Improve weak "
                    "resume categories and relevant content."
                )

            else:

                st.error(
                    "Low ATS compatibility. Improve resume "
                    "structure, skills, achievements, and content."
                )


            # ==========================================
            # ATS SCORE BREAKDOWN
            # ==========================================

            st.subheader("📋 ATS Score Breakdown")

            max_scores = {
                "Sections": 30,
                "Technical Skills": 25,
                "Resume Length": 15,
                "Contact Information": 10,
                "Quantified Impact": 10,
                "Action Verbs": 10,
            }

            breakdown_columns = st.columns(3)

            for index, (
                category,
                earned_score,
            ) in enumerate(score_breakdown.items()):

                maximum_score = max_scores[category]

                with breakdown_columns[index % 3]:

                    st.metric(
                        label=category,
                        value=(
                            f"{earned_score}/"
                            f"{maximum_score}"
                        ),
                    )

                    st.progress(
                        earned_score / maximum_score
                    )


            # ==========================================
            # ATS SCORE VISUALIZATION
            # ==========================================

            st.divider()

            st.subheader("📈 ATS Score Visualization")

            chart_data = pd.DataFrame(
                {
                    "Category": list(
                        score_breakdown.keys()
                    ),
                    "Earned Score": list(
                        score_breakdown.values()
                    ),
                    "Maximum Score": [
                        max_scores[category]
                        for category
                        in score_breakdown.keys()
                    ],
                }
            )

            chart_data_long = chart_data.melt(
                id_vars="Category",
                value_vars=[
                    "Earned Score",
                    "Maximum Score",
                ],
                var_name="Score Type",
                value_name="Points",
            )

            figure = px.bar(
                chart_data_long,
                x="Category",
                y="Points",
                color="Score Type",
                barmode="group",
                title="ATS Score Breakdown by Category",
            )

            figure.update_layout(
                xaxis_title="ATS Evaluation Category",
                yaxis_title="Points",
                legend_title="Score Type",
            )

            st.plotly_chart(
                figure,
                use_container_width=True,
            )


            # ==========================================
            # PERSONALIZED RESUME SUGGESTIONS
            # ==========================================

            st.divider()

            st.subheader(
                "💡 Personalized Resume Suggestions"
            )

            st.write(
                f"Based on the resume analysis, "
                f"{len(suggestions)} improvement "
                f"suggestions were generated."
            )


            for index, suggestion in enumerate(
                suggestions,
                start=1,
            ):

                st.info(
                    f"💡 Suggestion {index}: "
                    f"{suggestion}"
                )


            # ==========================================
            # ANALYSIS SUMMARY
            # ==========================================

            st.divider()

            st.subheader("📋 Analysis Summary")

            summary_column_1, summary_column_2 = (
                st.columns(2)
            )


            with summary_column_1:

                st.write(
                    f"**ATS Score:** {ats_score}/100"
                )

                st.write(
                    f"**Resume Word Count:** {word_count}"
                )

                st.write(
                    f"**Technical Skills Detected:** "
                    f"{len(detected_skills)}"
                )


            with summary_column_2:

                st.write(
                    f"**Sections Present:** "
                    f"{len(present_sections)}"
                )

                st.write(
                    f"**Sections Missing:** "
                    f"{len(missing_sections)}"
                )

                st.write(
                    f"**Suggestions Generated:** "
                    f"{len(suggestions)}"
                )


            st.success(
                "🎉 Resume analysis completed successfully!"
            )


            # ==========================================
            # DOWNLOAD RESUME ANALYSIS REPORT
            # ==========================================

            st.divider()

            st.subheader(
                "📥 Download Resume Analysis Report"
            )

            report_text = f"""
AI RESUME ANALYZER REPORT
========================================

ATS SCORE
---------
{ats_score}/100


RESUME STATISTICS
-----------------
Resume Word Count: {word_count}

Technical Skills Detected:
{len(detected_skills)}


DETECTED TECHNICAL SKILLS
-------------------------
{", ".join(detected_skills)
if detected_skills
else "No supported technical skills detected."}


PRESENT RESUME SECTIONS
-----------------------
{", ".join(present_sections)
if present_sections
else "No important sections detected."}


MISSING RESUME SECTIONS
-----------------------
{", ".join(missing_sections)
if missing_sections
else "No important sections missing."}


ATS SCORE BREAKDOWN
-------------------
Sections:
{score_breakdown["Sections"]}/30

Technical Skills:
{score_breakdown["Technical Skills"]}/25

Resume Length:
{score_breakdown["Resume Length"]}/15

Contact Information:
{score_breakdown["Contact Information"]}/10

Quantified Impact:
{score_breakdown["Quantified Impact"]}/10

Action Verbs:
{score_breakdown["Action Verbs"]}/10


PERSONALIZED SUGGESTIONS
------------------------
{chr(10).join(
    f"{index}. {suggestion}"
    for index, suggestion
    in enumerate(suggestions, start=1)
)}


========================================
Generated by AI Resume Analyzer

Note:
ATS scores are heuristic estimates generated
by a rule-based analysis engine.
"""

            st.download_button(
                label="📄 Download Analysis Report",
                data=report_text,
                file_name="resume_analysis_report.txt",
                mime="text/plain",
                use_container_width=True,
            )


            # ==========================================
            # JOB DESCRIPTION MATCHING
            # ==========================================

            st.divider()

            st.subheader("🎯 Job Description Matching")

            st.write(
                "Paste a job description to compare its "
                "detected technical skills with your resume."
            )

            job_description = st.text_area(
                "Paste Job Description",
                height=250,
                placeholder=(
                    "Paste the complete job description "
                    "here..."
                ),
            )


            if st.button(
                "🔍 Analyze Job Match",
                use_container_width=True,
            ):

                if not job_description.strip():

                    st.warning(
                        "Please paste a job description "
                        "before starting the analysis."
                    )

                else:

                    job_result = analyze_job_description(
                        resume_text,
                        job_description,
                    )

                    match_score = (
                        job_result["match_score"]
                    )

                    matched_skills = (
                        job_result["matched_skills"]
                    )

                    missing_skills = (
                        job_result["missing_skills"]
                    )


                    # ==============================
                    # JOB MATCH RESULT
                    # ==============================

                    st.divider()

                    st.subheader("📊 Job Match Result")

                    st.metric(
                        "Job Match Score",
                        f"{match_score}%",
                    )

                    st.progress(match_score / 100)


                    # ==============================
                    # MATCH QUALITY MESSAGE
                    # ==============================

                    if not job_result["job_skills"]:

                        st.warning(
                            "No supported technical skills "
                            "were detected in the job "
                            "description."
                        )

                    elif match_score >= 80:

                        st.success(
                            "Excellent technical skill match "
                            "for the current job description."
                        )

                    elif match_score >= 60:

                        st.info(
                            "Good technical skill match. "
                            "Review the missing skills and "
                            "role requirements."
                        )

                    elif match_score >= 40:

                        st.warning(
                            "Moderate technical skill match. "
                            "The resume needs stronger "
                            "alignment with this role."
                        )

                    else:

                        st.error(
                            "Low technical skill match. "
                            "Review the role requirements "
                            "and relevant missing skills."
                        )


                    # ==============================
                    # MATCHED AND MISSING SKILLS
                    # ==============================

                    matched_column, missing_column = (
                        st.columns(2)
                    )


                    with matched_column:

                        st.subheader("✅ Matched Skills")

                        if matched_skills:

                            for skill in matched_skills:

                                st.success(f"✓ {skill}")

                        else:

                            st.info(
                                "No matching supported "
                                "technical skills detected."
                            )


                    with missing_column:

                        st.subheader("⚠️ Missing Skills")

                        if missing_skills:

                            for skill in missing_skills:

                                st.warning(f"⚠ {skill}")

                        else:

                            st.success(
                                "No supported technical "
                                "skills are missing!"
                            )


                    # ==============================
                    # JOB SKILL SUMMARY
                    # ==============================

                    st.subheader("📋 Job Skill Summary")

                    required_column, matched_summary_column, (
                        missing_summary_column
                    ) = st.columns(3)


                    required_column.metric(
                        "Required Skills",
                        len(job_result["job_skills"]),
                    )

                    matched_summary_column.metric(
                        "Matched Skills",
                        len(matched_skills),
                    )

                    missing_summary_column.metric(
                        "Missing Skills",
                        len(missing_skills),
                    )


                    # ==============================
                    # JOB-SPECIFIC RECOMMENDATIONS
                    # ==============================

                    st.divider()

                    st.subheader(
                        "💡 Job-Specific Recommendations"
                    )

                    job_recommendations = (
                        generate_job_recommendations(
                            job_result
                        )
                    )


                    for index, recommendation in enumerate(
                        job_recommendations,
                        start=1,
                    ):

                        st.info(
                            f"Recommendation {index}: "
                            f"{recommendation}"
                        )


        else:

            st.warning(
                "No readable text was found. "
                "The PDF may be scanned or image-based."
            )


    except Exception as error:

        st.error(
            f"Unable to process the PDF: {error}"
        )


else:

    st.info(
        "Upload a PDF resume to start the analysis."
    )