# AI Resume Analyzer & Job Matcher

An AI-powered application that analyzes resumes, extracts candidate skills, and matches candidate profiles with job descriptions to help improve job opportunities.

## 📌 Project Overview

AI Resume Analyzer & Job Matcher is designed to simplify the resume evaluation process using Artificial Intelligence and Natural Language Processing. It analyzes uploaded resumes, identifies technical skills, evaluates job compatibility, highlights missing skills, and provides AI-generated suggestions to improve resume quality.

The application uses Google Gemini AI to generate intelligent insights and personalized recommendations based on resume content and job requirements.

## ✨ Key Features

- **Resume Upload:** Upload resumes in PDF format.
- **Resume Analysis:** Extract and analyze resume content.
- **Skill Extraction:** Identify technical and professional skills.
- **Job Matching:** Compare resumes with job descriptions.
- **Match Score:** Evaluate how well a candidate's profile matches a job role.
- **Skill Gap Analysis:** Identify missing skills based on job requirements.
- **AI Feedback:** Generate suggestions to improve resume quality.
- **Improvement Recommendations:** Provide actionable suggestions to enhance candidate profiles.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| Google Gemini AI | AI-powered resume analysis |
| HTML | Frontend structure |
| CSS | UI styling |
| JavaScript | Frontend functionality |
| PostgreSQL | Database management |
| Pypdf | PDF text extraction |

## 🏗️ System Architecture

1. User uploads a resume in PDF format.
2. Pypdf extracts text from the uploaded resume.
3. Extracted content is processed and analyzed.
4. User provides a job description.
5. Gemini AI analyzes the resume against job requirements.
6. The system identifies skills, strengths, and missing skills.
7. AI generates matching insights and improvement suggestions.
8. Results are presented through the user interface.

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── ...
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .env
├── .gitignore
└── README.md
```

*Note: Adjust the folder structure according to your actual project.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd AI-Resume-Analyzer
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file and configure your Gemini API key and database credentials.

```env
GEMINI_API_KEY=your_api_key
DATABASE_URL=your_database_url
```

### 6. Run the Application

```bash
uvicorn main:app --reload
```

Open the frontend in your browser and start analyzing resumes.

## 🎯 Project Objectives

- Automate resume analysis using AI.
- Reduce manual resume screening effort.
- Improve job-role matching.
- Identify skill gaps in candidate profiles.
- Help candidates improve their resumes.

## 🔮 Future Enhancements

- Support for multiple resume formats.
- Advanced semantic job matching.
- Resume comparison for multiple candidates.
- Downloadable AI-generated analysis reports.
- Integration with job portals.

## 👨‍💻 Author

**Santhosh Kumar P T**

GitHub: Add your GitHub profile link here.

## 📄 License

This project is developed for educational and learning purposes.
