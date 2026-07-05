# utils/analyzer.py

import re


# ==================================================
# TECHNICAL SKILLS DATABASE
# ==================================================

TECHNICAL_SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "javascript",
    "typescript",
    "html",
    "css",
    "sql",
    "react",
    "react.js",
    "node.js",
    "express.js",
    "mongodb",
    "mysql",
    "postgresql",
    "firebase",
    "git",
    "github",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data analysis",
    "data structures",
    "algorithms",
    "pandas",
    "numpy",
    "matplotlib",
    "plotly",
    "streamlit",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "nlp",
    "natural language processing",
    "flask",
    "django",
    "fastapi",
    "rest api",
    "rest apis",
    "aws",
    "azure",
    "docker",
    "kubernetes"
]


# ==================================================
# IMPORTANT RESUME SECTIONS
# ==================================================

IMPORTANT_SECTIONS = [
    "education",
    "skills",
    "experience",
    "projects",
    "certifications",
    "achievements"
]


# ==================================================
# TECHNICAL SKILL DETECTION
# ==================================================

def detect_skills(resume_text):
    """
    Detect supported technical skills from text.
    """

    text = resume_text.lower()

    detected_skills = []

    for skill in TECHNICAL_SKILLS:

        if skill in text:
            detected_skills.append(skill.title())

    # Remove duplicates while preserving order

    detected_skills = list(
        dict.fromkeys(detected_skills)
    )

    return detected_skills


# ==================================================
# RESUME SECTION DETECTION
# ==================================================

def detect_resume_sections(resume_text):
    """
    Detect present and missing important resume sections.
    """

    text = resume_text.lower()

    present_sections = []
    missing_sections = []

    for section in IMPORTANT_SECTIONS:

        if section in text:
            present_sections.append(section.title())

        else:
            missing_sections.append(section.title())

    return present_sections, missing_sections


# ==================================================
# ATS SCORE CALCULATION
# ==================================================

def calculate_ats_score(
    resume_text,
    detected_skills,
    present_sections,
    missing_sections
):
    """
    Calculate a heuristic ATS compatibility score.

    Score Breakdown:

    Resume Sections      = 30 points
    Technical Skills     = 25 points
    Resume Length        = 15 points
    Contact Information  = 10 points
    Quantified Impact    = 10 points
    Action Verbs         = 10 points

    Total                 = 100 points
    """

    text_lower = resume_text.lower()


    # --------------------------------------------------
    # 1. RESUME SECTIONS - 30 POINTS
    # --------------------------------------------------

    total_sections = (
        len(present_sections)
        + len(missing_sections)
    )

    if total_sections:

        section_ratio = (
            len(present_sections)
            / total_sections
        )

        section_score = round(
            section_ratio * 30
        )

    else:

        section_score = 0


    # --------------------------------------------------
    # 2. TECHNICAL SKILLS - 25 POINTS
    # --------------------------------------------------

    skill_count = len(detected_skills)

    if skill_count >= 15:
        skill_score = 25

    elif skill_count >= 10:
        skill_score = 20

    elif skill_count >= 6:
        skill_score = 15

    elif skill_count >= 3:
        skill_score = 10

    elif skill_count >= 1:
        skill_score = 5

    else:
        skill_score = 0


    # --------------------------------------------------
    # 3. RESUME LENGTH - 15 POINTS
    # --------------------------------------------------

    word_count = len(resume_text.split())

    if 450 <= word_count <= 750:
        length_score = 15

    elif 350 <= word_count < 450:
        length_score = 12

    elif 250 <= word_count < 350:
        length_score = 8

    elif 750 < word_count <= 1000:
        length_score = 8

    else:
        length_score = 4


    # --------------------------------------------------
    # 4. CONTACT INFORMATION - 10 POINTS
    # --------------------------------------------------

    contact_score = 0

    # Email

    email_pattern = (
        r"\b[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    )

    if re.search(email_pattern, resume_text):
        contact_score += 4

    # LinkedIn

    if "linkedin.com" in text_lower:
        contact_score += 3

    # GitHub

    if "github.com" in text_lower:
        contact_score += 3


    # --------------------------------------------------
    # 5. QUANTIFIED IMPACT - 10 POINTS
    # --------------------------------------------------

    quantified_patterns = re.findall(
        r"\b\d+(?:\.\d+)?%|\b\d+\+",
        resume_text
    )

    quantified_count = len(quantified_patterns)

    if quantified_count >= 5:
        impact_score = 10

    elif quantified_count >= 3:
        impact_score = 7

    elif quantified_count >= 1:
        impact_score = 4

    else:
        impact_score = 0


    # --------------------------------------------------
    # 6. ACTION VERBS - 10 POINTS
    # --------------------------------------------------

    action_verbs = [
        "developed",
        "built",
        "implemented",
        "designed",
        "created",
        "improved",
        "optimized",
        "managed",
        "led",
        "achieved",
        "integrated",
        "automated",
        "analyzed",
        "deployed",
        "engineered",
        "collaborated",
        "solved",
        "increased",
        "reduced"
    ]

    detected_action_verbs = {
        verb
        for verb in action_verbs
        if re.search(
            rf"\b{re.escape(verb)}\b",
            text_lower
        )
    }

    action_count = len(detected_action_verbs)

    if action_count >= 6:
        action_score = 10

    elif action_count >= 4:
        action_score = 7

    elif action_count >= 2:
        action_score = 4

    elif action_count >= 1:
        action_score = 2

    else:
        action_score = 0


    # --------------------------------------------------
    # FINAL SCORE
    # --------------------------------------------------

    total_score = (
        section_score
        + skill_score
        + length_score
        + contact_score
        + impact_score
        + action_score
    )

    total_score = min(total_score, 100)


    # --------------------------------------------------
    # SCORE BREAKDOWN
    # --------------------------------------------------

    score_breakdown = {
        "Sections": section_score,
        "Technical Skills": skill_score,
        "Resume Length": length_score,
        "Contact Information": contact_score,
        "Quantified Impact": impact_score,
        "Action Verbs": action_score
    }


    return total_score, score_breakdown


# ==================================================
# PERSONALIZED RESUME SUGGESTIONS
# ==================================================

def generate_suggestions(
    resume_text,
    detected_skills,
    missing_sections,
    ats_score
):
    """
    Generate rule-based personalized resume suggestions.
    """

    suggestions = []

    word_count = len(resume_text.split())

    text_lower = resume_text.lower()


    # --------------------------------------------------
    # MISSING SECTIONS
    # --------------------------------------------------

    for section in missing_sections:

        suggestions.append(
            f"Add a dedicated {section} section "
            f"to improve resume completeness."
        )


    # --------------------------------------------------
    # TECHNICAL SKILLS
    # --------------------------------------------------

    if len(detected_skills) < 5:

        suggestions.append(
            "Add more relevant technical skills that "
            "accurately reflect your experience."
        )


    # --------------------------------------------------
    # RESUME LENGTH
    # --------------------------------------------------

    if word_count < 350:

        suggestions.append(
            "Add more detailed project, experience, "
            "and achievement descriptions."
        )

    elif word_count > 800:

        suggestions.append(
            "Consider reducing unnecessary content "
            "to keep the resume concise."
        )


    # --------------------------------------------------
    # QUANTIFIED ACHIEVEMENTS
    # --------------------------------------------------

    quantified_patterns = re.findall(
        r"\b\d+(?:\.\d+)?%|\b\d+\+",
        resume_text
    )

    if len(quantified_patterns) < 2:

        suggestions.append(
            "Add measurable achievements using numbers, "
            "percentages, scale, or performance improvements."
        )


    # --------------------------------------------------
    # ACTION VERBS
    # --------------------------------------------------

    action_verbs = [
        "developed",
        "built",
        "implemented",
        "designed",
        "created",
        "improved",
        "optimized",
        "integrated",
        "automated",
        "analyzed",
        "deployed"
    ]

    action_count = sum(
        1
        for verb in action_verbs
        if re.search(
            rf"\b{re.escape(verb)}\b",
            text_lower
        )
    )

    if action_count < 3:

        suggestions.append(
            "Use stronger action verbs in project and "
            "experience bullet points."
        )


    # --------------------------------------------------
    # ATS SCORE
    # --------------------------------------------------

    if ats_score < 60:

        suggestions.append(
            "Improve resume structure, technical keywords, "
            "achievements, and section completeness."
        )


    # --------------------------------------------------
    # STRONG RESUME
    # --------------------------------------------------

    if not suggestions:

        suggestions.append(
            "Your resume has strong basic compatibility. "
            "Customize skills and keywords for each job description."
        )


    return suggestions


# ==================================================
# JOB DESCRIPTION ANALYSIS
# ==================================================

def analyze_job_description(
    resume_text,
    job_description
):
    """
    Compare supported technical skills in the resume
    with supported technical skills in the job description.
    """

    resume_skills = set(
        detect_skills(resume_text)
    )

    job_skills = set(
        detect_skills(job_description)
    )


    matched_skills = sorted(
        resume_skills.intersection(job_skills)
    )


    missing_skills = sorted(
        job_skills.difference(resume_skills)
    )


    if job_skills:

        match_score = round(
            (
                len(matched_skills)
                / len(job_skills)
            )
            * 100
        )

    else:

        match_score = 0


    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "resume_skills": sorted(resume_skills),
        "job_skills": sorted(job_skills)
    }


# ==================================================
# JOB-SPECIFIC RECOMMENDATIONS
# ==================================================

def generate_job_recommendations(job_result):
    """
    Generate recommendations from technical skill matching.
    """

    recommendations = []

    match_score = job_result["match_score"]

    missing_skills = job_result["missing_skills"]

    job_skills = job_result["job_skills"]


    # --------------------------------------------------
    # NO SUPPORTED SKILLS IN JD
    # --------------------------------------------------

    if not job_skills:

        return [
            "No supported technical skills were detected "
            "in the job description. Paste a more detailed "
            "technical job description."
        ]


    # --------------------------------------------------
    # MISSING SKILLS
    # --------------------------------------------------

    if missing_skills:

        recommendations.append(
            "Review the following missing skills and only "
            "add them to your resume if you genuinely have "
            "experience with them: "
            + ", ".join(missing_skills)
            + "."
        )


    # --------------------------------------------------
    # MATCH-SCORE RECOMMENDATIONS
    # --------------------------------------------------

    if match_score < 40:

        recommendations.append(
            "Your resume has low technical alignment with "
            "this role. Build relevant projects and experience "
            "before targeting similar positions."
        )

    elif match_score < 70:

        recommendations.append(
            "Tailor your project and experience descriptions "
            "using relevant job-description terminology where accurate."
        )

    elif match_score < 90:

        recommendations.append(
            "Your resume has good technical alignment. "
            "Strengthen measurable achievements and role-specific evidence."
        )

    else:

        recommendations.append(
            "Your resume has strong technical-skill alignment. "
            "Also review experience level, education, responsibilities, "
            "and other job requirements before applying."
        )


    return recommendations