# 🤖 AI Resume Analyzer

An intelligent resume analysis web application that evaluates resumes for ATS compatibility, detects technical skills and resume sections, generates personalized improvement suggestions, visualizes ATS score breakdowns, and compares resumes with job descriptions.

## 🚀 Live Demo

🔗 **Live Application:** https://ai-resume-analyzer-raunakkkk.streamlit.app/

## ✨ Features

- 📄 Upload and analyze PDF resumes
- 🔍 Extract resume text automatically
- 🛠️ Detect technical skills and technologies
- 📑 Identify present and missing resume sections
- 📊 Calculate ATS compatibility score
- 📈 Visualize ATS score breakdown by category
- 💡 Generate personalized resume improvement suggestions
- 🎯 Compare resumes with job descriptions
- ✅ Display matched technical skills
- ⚠️ Identify missing technical skills
- 📉 Calculate job-description match score

## 🧮 ATS Evaluation Categories

The ATS score is calculated using multiple resume-quality indicators:

| Category | Maximum Score |
|---|---:|
| Resume Sections | 30 |
| Technical Skills | 25 |
| Resume Length | 15 |
| Contact Information | 10 |
| Quantified Impact | 10 |
| Action Verbs | 10 |
| **Total** | **100** |

## 🛠️ Tech Stack

- Python
- Streamlit
- PyPDF2
- Pandas
- Plotly
- Regular Expressions (Regex)
- Git
- GitHub
- Streamlit Community Cloud

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── utils/
│   ├── __init__.py
│   ├── analyzer.py
│   └── parser.py
│
├── images/
│   ├── ats-score-breakdown.png
│   ├── job-description-matching.png
│   └── resume-analysis-dashboard.png
│
├── reports/
│   └── .gitkeep
│
└── uploads/
    └── .gitkeep
```

## 📸 Application Screenshots

### Resume Analysis Dashboard

![Resume Analysis Dashboard](images/resume-analysis-dashboard.png)

### ATS Score Breakdown

![ATS Score Breakdown](images/ats-score-breakdown.png)

### Job Description Matching

![Job Description Matching](images/job-description-matching.png)

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kumariraunak-creator/AI-Resume-Analyzer.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Resume-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## 🎯 How It Works

1. The user uploads a PDF resume.
2. The application extracts text from the resume.
3. Technical skills are detected using keyword-based analysis.
4. Important resume sections are identified.
5. The ATS scoring engine evaluates multiple resume-quality indicators.
6. Personalized improvement suggestions are generated.
7. The user can paste a job description to compare required skills with resume skills.
8. The application displays matched skills, missing skills, and a job-match percentage.

## 📊 ATS Scoring Methodology

The project uses a custom rule-based ATS compatibility scoring system.

The score is intended as a resume-quality indicator for educational and portfolio purposes. It does not reproduce the proprietary ranking algorithm of any commercial Applicant Tracking System.

## 🔮 Future Improvements

- NLP-based semantic resume analysis
- AI-generated resume recommendations
- Resume-to-job semantic similarity scoring
- Support for DOCX resumes
- Downloadable analysis reports
- Resume ranking for multiple candidates
- Database integration and analysis history
- User authentication

## 👩‍💻 Author

**Raunak Kumari**

GitHub: https://github.com/kumariraunak-creator

## ⭐ Support

If you find this project useful, consider giving the repository a star.