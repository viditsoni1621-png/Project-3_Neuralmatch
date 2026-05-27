import streamlit as st


def onboarding_questions():

    st.subheader("🧠 Career DNA Quiz")

    favorite_domain = st.selectbox(
        "Choose your favorite domain",
        [
            "Artificial Intelligence",
            "Web Development",
            "Cybersecurity",
            "Cloud Computing",
            "Mobile Development",
            "Game Development"
        ]
    )

    coding_confidence = st.slider(
        "Coding Confidence",
        1,
        10,
        5
    )

    creativity_level = st.slider(
        "Creativity Level",
        1,
        10,
        5
    )

    teamwork = st.slider(
        "Team Collaboration Skills",
        1,
        10,
        5
    )

    learning_speed = st.slider(
        "Learning Speed",
        1,
        10,
        5
    )

    return {
        "favorite_domain": favorite_domain,
        "coding_confidence": coding_confidence,
        "creativity_level": creativity_level,
        "teamwork": teamwork,
        "learning_speed": learning_speed
    }