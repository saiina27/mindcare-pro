import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Profile",
    page_icon="👤",
    layout="wide"
)

st.title("👤 User Profile")

if os.path.exists("mood_data.csv") and os.path.getsize("mood_data.csv") > 0:

    history = pd.read_csv("mood_data.csv")

    total_entries = len(history)

    unique_moods = history["Mood"].nunique()

    mood_mode = history["Mood"].mode()

    if not mood_mode.empty:
        favorite_mood = mood_mode.iloc[0]
    else:
        favorite_mood = "No Data"

    positive_count = len(
        history[
            history["Sentiment"].str.contains(
                "Positive",
                na=False
            )
        ]
    )

    wellness_score = min(
        100,
        int((positive_count / max(total_entries, 1)) * 100)
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Entries",
            total_entries
        )

        st.metric(
            "Unique Moods",
            unique_moods
        )

    with col2:
        st.metric(
            "Favorite Mood",
            favorite_mood
        )

        st.metric(
            "Wellness Score",
            f"{wellness_score}%"
        )

    st.markdown("---")

    st.subheader("🌱 Wellness Summary")

    if wellness_score >= 80:
        st.success(
            "Excellent emotional wellness. Keep maintaining healthy habits!"
        )

    elif wellness_score >= 50:
        st.warning(
            "You're doing okay. Try journaling and mindfulness regularly."
        )

    else:
        st.error(
            "Your recent entries indicate challenges. Consider self-care and reaching out for support."
        )

else:
    st.warning(
        "No mood data available. Add entries from Mood Tracker first."
    )