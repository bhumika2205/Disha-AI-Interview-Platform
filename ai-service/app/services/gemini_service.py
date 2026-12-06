
import os
from dotenv import load_dotenv
from google import genai


# Load environment variables from .env
load_dotenv()

# Read Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from the .env file.")

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def generate_questions_with_gemini(
    role: str,
    skills: list,
    difficulty: str,
    count: int
) -> str:

    prompt = f"""
    You are an experienced technical interviewer.

    Generate exactly {count} interview questions for this candidate.

    Job Role: {role}
    Candidate Skills: {", ".join(skills) if skills else "Not specified"}
    Difficulty: {difficulty}

    Requirements:
    1. Generate relevant questions for the selected job role.
    2. Consider the candidate's listed skills.
    3. Include practical and conceptual questions.
    4. Avoid duplicate questions.
    5. Return only a numbered list of questions.
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text
