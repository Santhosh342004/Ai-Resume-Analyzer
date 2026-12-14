
from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException,
    Depends
)

from sqlalchemy.orm import Session

from database import get_db
from models import Resume, JobMatch

from services.resume_parser import extract_text_from_pdf
from services.ai_analyzer import analyze_resume
from services.job_matcher import match_resume_with_job

import os
import uuid
import re

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

MAX_FILE_SIZE = 5 * 1024 * 1024


def validate_pdf(file: UploadFile, content: bytes):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files allowed"
        )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="File is empty"
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="Maximum file size is 5 MB"
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )


def extract_match_score(result: str):
    """Extract a score such as 80/100 or 80% from AI output."""

    patterns = [
        r"(\d{1,3})\s*/\s*100",
        r"(\d{1,3})\s*%"
    ]

    for pattern in patterns:
        match = re.search(pattern, result)

        if match:
            score = int(match.group(1))

            if 0 <= score <= 100:
                return score

    return None


# -----------------------------------------
# 1. RESUME UPLOAD AND AI ANALYSIS
# -----------------------------------------

@router.post("/upload-resume")
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    content = await file.read()
    file_path = None

    try:
        validate_pdf(file, content)

        filename = f"{uuid.uuid4()}.pdf"
        file_path = os.path.join(UPLOAD_DIR, filename)

        with open(file_path, "wb") as f:
            f.write(content)

        extracted_text = extract_text_from_pdf(file_path)

        ai_analysis = analyze_resume(extracted_text)

        # Save resume details in PostgreSQL
        new_resume = Resume(
            filename=file.filename,
            extracted_text=extracted_text,
            ai_analysis=ai_analysis
        )

        db.add(new_resume)
        db.commit()
        db.refresh(new_resume)

        return {
            "message": "Resume analyzed and saved successfully",
            "resume_id": new_resume.id,
            "filename": new_resume.filename,
            "ai_analysis": new_resume.ai_analysis
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis or database save failed: {str(e)}"
        )

    finally:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)

        await file.close()


# -----------------------------------------
# 2. RESUME AND JOB DESCRIPTION MATCHING
# -----------------------------------------

@router.post("/match-job")
async def match_job(
    file: UploadFile = File(...),
    job_description: str = Form(...),
    db: Session = Depends(get_db)
):

    content = await file.read()
    file_path = None

    try:
        validate_pdf(file, content)

        if not job_description.strip():
            raise HTTPException(
                status_code=400,
                detail="Job description is required"
            )

        filename = f"{uuid.uuid4()}.pdf"
        file_path = os.path.join(UPLOAD_DIR, filename)

        with open(file_path, "wb") as f:
            f.write(content)

        resume_text = extract_text_from_pdf(file_path)

        match_result = match_resume_with_job(
            resume_text,
            job_description
        )

        match_score = extract_match_score(match_result)

        # Save resume in PostgreSQL
        new_resume = Resume(
            filename=file.filename,
            extracted_text=resume_text
        )

        db.add(new_resume)
        db.flush()

        # Save job matching details
        new_job_match = JobMatch(
            resume_id=new_resume.id,
            job_description=job_description,
            match_score=match_score,
            match_analysis=match_result
        )

        db.add(new_job_match)

        db.commit()

        db.refresh(new_resume)
        db.refresh(new_job_match)

        return {
            "message": "Resume matched and saved successfully",
            "resume_id": new_resume.id,
            "job_match_id": new_job_match.id,
            "filename": new_resume.filename,
            "match_score": new_job_match.match_score,
            "job_match_analysis": new_job_match.match_analysis
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Job matching or database save failed: {str(e)}"
        )

    finally:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)

        await file.close()
