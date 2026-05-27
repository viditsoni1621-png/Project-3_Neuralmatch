import streamlit as st

from engine.vectorizer import (
    load_dataset,
    create_vectors
)

from engine.similarity import (
    get_recommendations
)

from engine.explainer import (
    explain_recommendation
)

from engine.adapters import (
    apply_trending_bias,
    apply_mood_filter
)

from components.dashboard import (
    show_dashboard
)

from components.onboarding import (
    onboarding_questions
)

from components.profile import (
    save_profile,
    load_profile
)


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="NeuralMatch",
    page_icon="🧠",
    layout="wide"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(
    """
    <style>

    .stApp {
        background:
        linear-gradient(
            135deg,
            #0f1117,
            #151928,
            #1b1f35
        );

        color: white;
    }

    .main-title {
        font-size: 65px;
        font-weight: bold;
        color: #00ffe7;
        text-align: center;
    }

    .sub-text {
        color: #b3b3b3;
        font-size: 22px;
        text-align: center;
        margin-bottom: 30px;
    }

    .recommendation-card {

        transition: 0.3s;

        backdrop-filter: blur(10px);

        background: rgba(30,30,47,0.75);

        padding: 25px;

        border-radius: 20px;

        margin-bottom: 25px;

        border: 1px solid rgba(255,255,255,0.1);

        box-shadow:
        0px 0px 25px rgba(0,255,255,0.08);
    }

    .recommendation-card:hover {

        transform: scale(1.02);

        box-shadow:
        0px 0px 35px rgba(0,255,255,0.25);
    }

    .skill-badge {

        background:
        linear-gradient(
            90deg,
            #00ffe7,
            #00b3ff
        );

        color: white;

        padding: 7px 14px;

        border-radius: 20px;

        margin-right: 6px;

        display: inline-block;

        margin-top: 6px;

        font-size: 14px;

        font-weight: bold;
    }

    .footer {
        text-align: center;
        color: #888;
        margin-top: 40px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🧠 NeuralMatch AI")

st.sidebar.info(
    """
    ### AI Features

    ✔ TF-IDF Vectorization

    ✔ Cosine Similarity

    ✔ Explainable AI

    ✔ Trending Skill Analysis

    ✔ Mood-Based Ranking

    ✔ Personalized Recommendations
    """
)

st.sidebar.success(
    "🚀 Portfolio-Level AI Project"
)

st.sidebar.markdown("---")

st.sidebar.write(
    "Built by Vidit Soni 🚀"
)


# =====================================================
# MAIN TITLE
# =====================================================

st.markdown(
    """
    <div class='main-title'>
    🧠 NeuralMatch
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='sub-text'>
    AI-Powered Career DNA Analyzer
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================================
# ONBOARDING QUIZ
# =====================================================

quiz_data = onboarding_questions()


# =====================================================
# LOAD SAVED PROFILE
# =====================================================

saved_profile = load_profile()


# =====================================================
# USER INPUT
# =====================================================

skills_input = st.text_input(
    "Enter your skills",
    value=saved_profile.get("skills", ""),
    placeholder="python ai tensorflow machine-learning"
)


# =====================================================
# MOOD SELECTION
# =====================================================

mood = st.selectbox(
    "Choose Recommendation Mode",
    [
        "Exploring",
        "Job Hunting",
        "Upskilling"
    ]
)


# =====================================================
# GENERATE BUTTON
# =====================================================

if st.button("🚀 Generate Recommendations"):

    if skills_input.strip() == "":

        st.warning(
            "⚠ Please enter your skills"
        )

    else:

        # Save profile
        profile_data = {
            "skills": skills_input,
            "quiz": quiz_data
        }

        save_profile(profile_data)

        # Load dataset
        df = load_dataset()

        # Create vectors
        vectorizer, tfidf_matrix = create_vectors(df)

        # Generate recommendations
        recommendations = get_recommendations(
            skills_input,
            vectorizer,
            tfidf_matrix,
            df
        )

        # Apply trending skill boost
        recommendations = apply_trending_bias(
            recommendations
        )

        # Apply mood-based ranking
        recommendations = apply_mood_filter(
            recommendations,
            mood
        )

        # =====================================================
        # SHOW RESULTS
        # =====================================================

        st.subheader(
            "🚀 Recommended Career Paths"
        )

        for rec in recommendations[:5]:

            matched_skills = explain_recommendation(
                skills_input,
                rec["skills"]
            )

            # Confidence color
            if rec["score"] >= 80:
                color = "🟢"

            elif rec["score"] >= 50:
                color = "🟡"

            else:
                color = "🔴"

            # Skill badges
            badges = ""

            for skill in matched_skills:

                badges += f"""
                <span class='skill-badge'>
                {skill}
                </span>
                """

            st.markdown(
                f"""
                <div class="recommendation-card">

                <h2>
                {rec["role"]}
                </h2>

                <h3>
                {color}
                Confidence Score:
                {round(rec["score"], 2)}%
                </h3>

                <!-- Progress Bar -->

                <div style="
                background:#333;
                border-radius:10px;
                overflow:hidden;
                height:18px;
                margin-top:12px;
                margin-bottom:20px;
                ">

                <div style="
                width:{min(rec['score'], 100)}%;
                background:
                linear-gradient(
                    90deg,
                    #00ffe7,
                    #00b3ff
                );

                height:100%;
                ">
                </div>

                </div>

                <p>
                <strong>
                Why Recommended?
                </strong>
                </p>

                <div>
                {badges}
                </div>

                </div>
                """,
                unsafe_allow_html=True
            )

            # =====================================================
            # FEEDBACK BUTTONS
            # =====================================================

            col1, col2 = st.columns(2)

            with col1:

                st.button(
                    f"👍 Helpful - {rec['role']}"
                )

            with col2:

                st.button(
                    f"👎 Not Relevant - {rec['role']}"
                )

        # =====================================================
        # ANALYTICS DASHBOARD
        # =====================================================

        st.subheader(
            "📊 Recommendation Analytics"
        )

        show_dashboard(recommendations)

        st.success(
            "✅ Recommendations Generated Successfully"
        )


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
    <div class='footer'>

    <h4>
    Built with ❤️ by Vidit Soni
    </h4>

    <p>
    Artificial Intelligence Intern @ DecodeLabs
    </p>

    </div>
    """,
    unsafe_allow_html=True
)