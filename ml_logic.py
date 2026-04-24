# Career dataset (skills required for each career)
career_dataset = {
    "Data Scientist": ["Python", "Machine Learning", "Statistics", "SQL"],
    "Web Developer": ["HTML", "CSS", "JavaScript", "React"],
    "AI Engineer": ["Python", "Deep Learning", "TensorFlow", "NLP"],
    "Software Engineer": ["Java", "DSA", "OOP", "System Design"]
}


# Function to recommend career
def recommend_career(skills, interests, academicPerformance):
    skills = [s.strip() for s in skills]
    interests = [i.strip() for i in interests]

    # Simple matching logic
    if "Data Science" in interests or "ML" in skills:
        return "Data Scientist", ["Python", "Machine Learning", "Statistics", "Projects"]

    elif "Web Development" in interests or "HTML" in skills:
        return "Web Developer", ["HTML", "CSS", "JavaScript", "React"]

    elif "AI" in interests:
        return "AI Engineer", ["Python", "Deep Learning", "TensorFlow"]

    else:
        return "Software Engineer", ["Java", "DSA", "System Design"]


# Function to identify skill gaps
def identify_skill_gaps(user_skills, career):
    user_skills = [s.strip() for s in user_skills]

    required_skills = career_dataset.get(career, [])

    skill_gaps = []

    for skill in required_skills:
        if skill not in user_skills:
            skill_gaps.append(skill)

    return skill_gaps