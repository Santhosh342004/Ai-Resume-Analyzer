
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


def match_resume_with_job(resume_text, job_description):

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text is empty")

    if not job_description or not job_description.strip():
        raise ValueError("Job description is empty")

    prompt = f"""
    You are an expert AI-powered Resume and Job Matching System.

    Compare the candidate's resume with the given job description.

    Provide the following sections:

    1. Match Percentage
       - Give a realistic match score out of 100.
       - Explain briefly how you calculated it.

    2. Matching Skills
       - List skills present in both the resume and job description.

    3. Missing Skills
       - List important job requirements not found in the resume.
       - Do not assume the candidate knows these skills.

    4. Relevant Experience
       - Explain how the candidate's projects and experience relate to the role.

    5. Strengths
       - Highlight the candidate's strongest areas for this job.

    6. Improvement Suggestions
       - Suggest practical ways to improve the resume for this job.

    Important Instructions:
    - Use only the information provided.
    - Never invent skills, qualifications, or experience.
    - Distinguish between skills explicitly mentioned and skills inferred.
    - Be honest and objective.
    - Use clear headings and bullet points.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}
    """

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
        raise RuntimeError(f"Job matching failed: {str(e)}")
