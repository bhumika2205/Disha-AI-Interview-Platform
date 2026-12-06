
# DISHA: Interview Question Generator

ROLE_QUESTIONS = {
    "Data Analyst": [
        "What is Exploratory Data Analysis (EDA), and why is it important?",
        "How would you handle missing values in a dataset?",
        "Explain the difference between INNER JOIN and LEFT JOIN."
    ],
    "Data Scientist": [
        "Explain the difference between supervised and unsupervised learning.",
        "What is overfitting, and how can you prevent it?",
        "How would you evaluate a machine learning model?"
    ],
    "Data Engineer": [
        "What is an ETL pipeline?",
        "Explain the difference between SQL and NoSQL databases.",
        "How would you handle a large volume of data?"
    ],
    "Business Analyst": [
        "What is the role of a Business Analyst in a project?",
        "How do you gather business requirements?",
        "How would you present data-driven insights to stakeholders?"
    ],
    "ML Engineer": [
        "Explain the machine learning model development lifecycle.",
        "What is the difference between training and testing data?",
        "How would you deploy a machine learning model?"
    ],
    "AI Engineer": [
        "What is the difference between AI and Machine Learning?",
        "What are Large Language Models?",
        "How would you integrate an AI model into an application?"
    ],
    "NLP Engineer": [
        "What is Natural Language Processing?",
        "What is tokenization in NLP?",
        "Explain the purpose of word embeddings."
    ],
    "Python Developer": [
        "What are the main features of Python?",
        "Explain object-oriented programming in Python.",
        "What is the difference between a list and a tuple?"
    ],
    "Backend Developer": [
        "What is a REST API?",
        "Explain authentication and authorization.",
        "How does a backend application communicate with a database?"
    ],
    "Frontend Developer": [
        "What is the DOM in JavaScript?",
        "What are components in React?",
        "Explain the difference between props and state."
    ],
    "Full Stack Developer": [
        "Explain the role of frontend and backend development.",
        "How does a frontend application communicate with a backend API?",
        "How would you manage user authentication in a web application?"
    ],
    "Mobile App Developer": [
        "What is the difference between native and cross-platform development?",
        "How do mobile applications communicate with APIs?",
        "How would you store data in a mobile application?"
    ],
    "DevOps Engineer": [
        "What is CI/CD?",
        "What is the purpose of Docker?",
        "Explain the difference between continuous integration and continuous deployment."
    ],
    "Cloud Engineer": [
        "What is cloud computing?",
        "Explain the difference between IaaS, PaaS and SaaS.",
        "What are the benefits of cloud platforms?"
    ],
    "Cybersecurity Analyst": [
        "What is the difference between authentication and authorization?",
        "What is a vulnerability assessment?",
        "How would you identify suspicious network activity?"
    ],
    "QA / Test Engineer": [
        "What is the difference between manual and automation testing?",
        "What is a test case?",
        "Explain the software testing life cycle."
    ],
    "UI/UX Designer": [
        "What is the difference between UI and UX?",
        "What is wireframing?",
        "How do you conduct user research?"
    ]
}


def generate_interview_questions(
    role: str,
    skills: list,
    difficulty: str = "Beginner",
    count: int = 5
) -> list:

    if role not in ROLE_QUESTIONS:
        raise ValueError("Unsupported job role.")

    if difficulty not in ["Beginner", "Intermediate"]:
        raise ValueError(
            "Difficulty must be Beginner or Intermediate."
        )

    if count < 1 or count > 10:
        raise ValueError("Question count must be between 1 and 10.")

    questions = []

    # Add questions based on the selected job role
    questions.extend(ROLE_QUESTIONS[role])

    # Add questions based on the candidate's identified skills
    for skill in skills:
        questions.append(
            f"Explain how you have used {skill} in a project."
        )

        if difficulty == "Intermediate":
            questions.append(
                f"Describe a practical challenge involving {skill} "
                "and explain how you would solve it."
            )

    # Remove duplicate questions
    unique_questions = list(dict.fromkeys(questions))

    return [
        {
            "question_number": index + 1,
            "question": question,
            "difficulty": difficulty
        }
        for index, question in enumerate(unique_questions[:count])
    ]
