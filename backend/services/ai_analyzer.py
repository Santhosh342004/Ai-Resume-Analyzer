
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)


def analyze_resume(resume_text):

    # Check whether resume text is available
    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text is empty")

    # Create AI prompt
    prompt = f"""
    You are an expert AI Resume Analyzer.

    Analyze the following resume and provide a structured analysis.

    Include these sections:

    1. Professional Summary
       - Summarize the candidate's profile.

    2. Technical Skills
       - Identify programming languages, frameworks,
         databases and tools.

    3. Education
       - List qualifications and academic details.

    4. Work Experience
       - Identify internships and professional experience.

    5. Projects
       - Explain the projects mentioned in the resume.

    6. Key Strengths
       - Highlight the candidate's strongest skills.

    7. Areas for Improvement
       - Suggest skills or areas that could be improved.

    Instructions:
    - Use only information available in the resume.
    - Do not invent qualifications or experience.
    - Do not assume skills that are not mentioned.
    - Give clear and professional feedback.
    - Use headings and bullet points.
    - If information is missing, mention "Not specified".

    RESUME:

    {resume_text}
    """

    # Send resume to Gemini AI
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "http_options": {
                    "timeout": 30000
                }
            }
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response")

        return response.text

    except Exception as e:
        raise RuntimeError(f"Gemini AI analysis failed: {str(e)}")
