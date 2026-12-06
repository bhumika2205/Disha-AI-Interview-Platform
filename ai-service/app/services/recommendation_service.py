
# DISHA: Personalized Skill Gap Recommendations


SKILL_RECOMMENDATIONS = {

    "Tableau": {
        "reason": "Tableau is widely used for data visualization and business reporting.",
        "action": "Learn Tableau fundamentals and build an interactive dashboard.",
        "priority": "High"
    },

    "EDA": {
        "reason": "Exploratory Data Analysis helps you understand patterns and trends in datasets.",
        "action": "Practice data cleaning, data visualization and exploratory analysis using Pandas.",
        "priority": "High"
    },

    "SQL": {
        "reason": "SQL is important for retrieving and managing database information.",
        "action": "Practice joins, subqueries, grouping and window functions.",
        "priority": "High"
    },

    "Python": {
        "reason": "Python is useful for programming, automation and data analysis.",
        "action": "Practice Python fundamentals, functions, OOP and problem-solving.",
        "priority": "High"
    },

    "Machine Learning": {
        "reason": "Machine Learning helps build predictive models from data.",
        "action": "Learn regression, classification and model evaluation using Scikit-learn.",
        "priority": "High"
    },

    "Deep Learning": {
        "reason": "Deep Learning is used to build neural network-based applications.",
        "action": "Study neural networks and practice using TensorFlow or PyTorch.",
        "priority": "Medium"
    },

    "Git": {
        "reason": "Git helps developers track changes and collaborate on projects.",
        "action": "Practice commits, branches, merging and pull requests.",
        "priority": "High"
    },

    "Docker": {
        "reason": "Docker helps package applications into portable containers.",
        "action": "Learn Docker images, containers and Dockerfiles.",
        "priority": "High"
    },

    "React": {
        "reason": "React is used to build interactive user interfaces.",
        "action": "Learn components, props, state and React hooks.",
        "priority": "High"
    },

    "REST APIs": {
        "reason": "REST APIs allow different applications and services to communicate.",
        "action": "Build and test REST APIs using FastAPI or Spring Boot.",
        "priority": "High"
    },

    "AWS": {
        "reason": "AWS provides cloud services for deploying and managing applications.",
        "action": "Learn EC2, S3, IAM and basic cloud deployment.",
        "priority": "Medium"
    },

    "Statistics": {
        "reason": "Statistics helps you understand and interpret data correctly.",
        "action": "Study probability, distributions, hypothesis testing and correlation.",
        "priority": "High"
    }
}


def generate_recommendations(missing_skills: list) -> list:
    """
    Generate learning recommendations for missing skills.
    """

    recommendations = []

    for skill in missing_skills:

        recommendation = SKILL_RECOMMENDATIONS.get(
            skill,
            {
                "reason": f"{skill} is included in the selected job role's skill requirements.",
                "action": f"Learn the fundamentals of {skill} and practise through a small project.",
                "priority": "Medium"
            }
        )

        recommendations.append({
            "skill": skill,
            "reason": recommendation["reason"],
            "suggested_action": recommendation["action"],
            "priority": recommendation["priority"]
        })

    return recommendations
