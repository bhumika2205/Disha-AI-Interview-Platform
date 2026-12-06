from app.services.evaluation_service import evaluate_interview_answer
from app.services.gemini_service import generate_questions_with_gemini
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field

from app.services.resume_service import extract_text_from_pdf
from app.services.skill_service import identify_skills, match_job_role
from app.services.recommendation_service import generate_recommendations
from app.services.interview_service import generate_interview_questions


app = FastAPI(
    title="DISHA AI Service",
    description="AI and NLP services for interview preparation",
    version="1.0.0"
)


# -------------------------------
# REQUEST MODELS
# -------------------------------

class ResumeAnalysisRequest(BaseModel):
    resume_text: str
    role: str


class InterviewRequest(BaseModel):
    role: str
    skills: list[str] = Field(default_factory=list)
    difficulty: str = "Beginner"
    count: int = Field(default=5, ge=1, le=10)

class AnswerEvaluationRequest(BaseModel):
    question: str
    answer: str
    role: str


# -------------------------------
# HOME ENDPOINT
# -------------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to DISHA AI Service",
        "status": "Running"
    }


# -------------------------------
# HEALTH CHECK
# -------------------------------

@app.get("/health")
def health_check():
    return {
        "service": "DISHA AI Service",
        "status": "Healthy"
    }


# -------------------------------
# RESUME PDF EXTRACTION
# -------------------------------

@app.post("/api/ai/resume/extract")
async def extract_resume(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    try:
        file_bytes = await file.read()

        if not file_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        extracted_text = extract_text_from_pdf(file_bytes)

        return {
            "filename": file.filename,
            "extracted_text": extracted_text,
            "status": "success"
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process the PDF."
        )

    finally:
        await file.close()


# -------------------------------
# RESUME SKILL ANALYSIS
# -------------------------------

@app.post("/api/ai/resume/analyze")
def analyze_resume(request: ResumeAnalysisRequest):

    if not request.resume_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Resume text cannot be empty."
        )

    try:
        # Step 1: Identify skills
        found_skills = identify_skills(
            request.resume_text
        )

        # Step 2: Match skills with selected role
        analysis = match_job_role(
            found_skills,
            request.role
        )

        # Step 3: Generate recommendations
        recommendations = generate_recommendations(
            analysis["missing_skills"]
        )

        return {
            "status": "success",
            "identified_skills": found_skills,
            "role_analysis": analysis,
            "recommendations": recommendations
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# -------------------------------
# INTERVIEW QUESTION GENERATION
# -------------------------------

@app.post("/api/ai/interview/generate")
def generate_questions(request: InterviewRequest):

    try:
        try:
            questions = generate_questions_with_gemini(
                role=request.role,
                skills=request.skills,
                difficulty=request.difficulty,
                count=request.count
            )

            return {
                "status": "success",
                "role": request.role,
                "total_questions": request.count,
                "generation_method": "Gemini AI",
                "questions": questions
            }

        except Exception as gemini_error:
            print(f"Gemini failed: {gemini_error}")
            print("Using template-based fallback.")

            questions = generate_interview_questions(
                role=request.role,
                skills=request.skills,
                difficulty=request.difficulty,
                count=request.count
            )

            return {
                "status": "success",
                "role": request.role,
                "total_questions": len(questions),
                "generation_method": "Template fallback",
                "questions": questions
            }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@app.post("/api/ai/interview/evaluate")
def evaluate_answer(request: AnswerEvaluationRequest):

    if not request.question.strip() or not request.answer.strip():
        raise HTTPException(
            status_code=400,
            detail="Question and answer cannot be empty."
        )

    try:
        evaluation = evaluate_interview_answer(
            question=request.question,
            answer=request.answer,
            role=request.role
        )

        return {
            "status": "success",
            "role": request.role,
            "evaluation": evaluation
        }

    except Exception as error:
        print(f"Answer evaluation failed: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to evaluate the answer."
        )