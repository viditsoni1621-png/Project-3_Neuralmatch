import plotly.express as px
import pandas as pd
import streamlit as st


def show_dashboard(recommendations):

    # Convert recommendations into dataframe
    df = pd.DataFrame(recommendations[:5])

    # Create bar chart
    fig = px.bar(
        df,
        x="role",
        y="score",
        title="Top Career Matches",
        text="score"
    )

    # Make chart beautiful
    fig.update_traces(textposition="outside")

    fig.update_layout(
        template="plotly_dark",
        height=500
    )

    # Display chart
    st.plotly_chart(
        fig,
        use_container_width=True
    )