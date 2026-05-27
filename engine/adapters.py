import json


# Load trending skill data
def load_trending_skills():

    with open("data/trending.json", "r") as file:
        return json.load(file)


trending_data = load_trending_skills()


# Apply trending skill boost
def apply_trending_bias(recommendations):

    for rec in recommendations:

        boost = 0

        for skill, weight in trending_data.items():

            if skill.lower() in rec["skills"].lower():
                boost += weight

        rec["score"] += boost

    recommendations = sorted(
        recommendations,
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations


# Mood-based recommendation logic
def apply_mood_filter(recommendations, mood):

    if mood == "Job Hunting":

        for rec in recommendations:
            rec["score"] += 3

    elif mood == "Upskilling":

        for rec in recommendations:

            if "ai" in rec["skills"].lower():
                rec["score"] += 5

    recommendations = sorted(
        recommendations,
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations