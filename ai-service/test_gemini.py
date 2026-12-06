
from app.services.gemini_service import generate_questions_with_gemini

try:
    result = generate_questions_with_gemini(
        role="Data Analyst",
        skills=["Python", "SQL", "Pandas"],
        difficulty="Beginner",
        count=5
    )

    print("Gemini connection successful!")
    print(result)

except Exception as error:
    print("Gemini connection failed:")
    print(error)
