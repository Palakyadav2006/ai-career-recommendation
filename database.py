users = []
skills = []
career_dataset = {}

def store_user(user_data):
    users.append(user_data)

def store_skill(skill):
    if skill not in skills:
        skills.append(skill)

def store_career(career, required_skills):
    career_dataset[career] = required_skills
