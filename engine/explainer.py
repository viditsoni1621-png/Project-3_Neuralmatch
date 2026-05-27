def explain_recommendation(user_input, role_skills):

    # Convert both into sets
    user_skills = set(user_input.lower().split())

    role_skill_set = set(role_skills.lower().split())

    # Find matching skills
    matched_skills = list(
        user_skills.intersection(role_skill_set)
    )

    # Return top matched skills
    return matched_skills[:5]