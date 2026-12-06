
from app.services.gemini_service import client


def evaluate_interview_answer(
    question: str,
    answer: str,
    role: str
):

    prompt = f"""
    You are an experienced technical interviewer.

    Evaluate the candidate's interview answer.

    Job Role: {role}
    Interview Question: {question}
    Candidate Answer: {answer}

    Evaluate these criteria:
    1. Relevance to the question
    2. Technical correctness
    3. Clarity of explanation

    Give each criterion a score out of 10.

    Also provide:
    - Overall score out of 10
    - Strengths of the answer
    - Areas for improvement
    - A better sample answer

    Return the result in valid JSON only, using this structure:

    {{
        "relevance_score": 0,
        "technical_score": 0,
        "clarity_score": 0,
        "overall_score": 0,
        "strengths": [],
        "improvements": [],
        "sample_answer": ""
    }}
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

import json
from app.services.gemini_service import client


def evaluate_interview_answer(question, answer, role):

    prompt = f"""
    You are an experienced technical interviewer.

    Evaluate this candidate's answer.

    Job Role: {role}
    Question: {question}
    Candidate Answer: {answer}

    Evaluate:
    1. Relevance to the question
    2. Technical correctness
    3. Clarity of explanation

    Give each criterion a score between 0 and 10.

    Also provide:
    - Strengths
    - Areas for improvement
    - A better sample answer

    Return valid JSON only, without markdown.

    Use this structure:
    {{
        "relevance_score": 0,
        "technical_score": 0,
        "clarity_score": 0,
        "strengths": [],
        "improvements": [],
        "sample_answer": ""
    }}
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    result = json.loads(response.text)

    scores = [
        result["relevance_score"],
        result["technical_score"],
        result["clarity_score"]
    ]

    if any(not isinstance(score, (int, float)) or isinstance(score, bool)
           or not 0 <= score <= 10 for score in scores):
        raise ValueError("Gemini returned invalid evaluation scores.")

    result["overall_score"] = round(sum(scores) / 3, 2)

    return result

    return response.text
