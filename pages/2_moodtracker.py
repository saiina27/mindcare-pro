import streamlit as st
import pandas as pd
from textblob import TextBlob
from datetime import datetime
import os
import random

st.set_page_config(
    page_title="Mood Tracker",
    page_icon="😊",
    layout="wide"
)

st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
    background: linear-gradient(135deg,#0f172a,#1e293b);
}

[data-testid="stSidebar"]{
    background-color:#0f172a;
}

[data-testid="stSidebar"] *{
    color:white;
}

h1,h2,h3,p,label{
    color:white;
}

.stButton > button{
    width:100%;
    border-radius:12px;
    height:3em;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

st.title("😊 Mood Tracker")

st.caption("Track your emotions and monitor your mental wellness journey.")

st.markdown("---")

quotes = [
    "Your feelings are valid.",
    "One day at a time.",
    "Progress is progress, no matter how small.",
    "Take care of yourself today.",
    "You are stronger than you think."
]

st.info(f"💡 Daily Reminder: {random.choice(quotes)}")

st.markdown("---")

mood = st.selectbox(
    "How are you feeling today?",
    [
        "😊 Happy",
        "😐 Neutral",
        "😔 Sad",
        "😫 Stressed",
        "🤩 Excited",
        "😴 Tired"
    ]
)

journal = st.text_area(
    "Write about your day",
    height=200,
    placeholder="Share your thoughts..."
)

st.caption(f"Characters: {len(journal)}")

if st.button("Analyze & Save"):

    if journal.strip() == "":
        st.warning("Please write something before saving.")
    else:

        sentiment = TextBlob(journal).sentiment.polarity

        if sentiment > 0:
            result = "Positive 😊"
            quote = "Every day may not be good, but there is something good in every day."

        elif sentiment < 0:
            result = "Negative 😔"
            quote = "Tough times never last, but tough people do."

        else:
            result = "Neutral 😐"
            quote = "Stay calm and keep moving forward."

        st.success(f"Sentiment Analysis Result: {result}")

        st.info(f"🌱 Wellness Message: {quote}")

        data = {
            "Date": [datetime.now().strftime("%Y-%m-%d %H:%M")],
            "Mood": [mood],
            "Journal": [journal],
            "Sentiment": [result]
        }

        df = pd.DataFrame(data)

        if os.path.exists("mood_data.csv") and os.path.getsize("mood_data.csv") > 0:
            df.to_csv(
                "mood_data.csv",
                mode="a",
                header=False,
                index=False
            )
        else:
            df.to_csv(
                "mood_data.csv",
                index=False
            )

        st.balloons()

        st.success(
            "🎉 Mood entry saved successfully!"
        )

st.markdown("---")

st.subheader("🌟 Quick Wellness Tips")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("💧 Drink enough water")

with col2:
    st.info("🚶 Take a short walk")

with col3:
    st.info("😴 Get proper sleep")