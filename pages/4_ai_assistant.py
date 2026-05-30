import streamlit as st
import random

st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 MindCare AI Assistant")

st.markdown(
    "Talk with your wellness assistant and receive personalized guidance."
)

st.markdown("---")

user_message = st.text_area(
    "Tell me how you're feeling"
)

if st.button("Get Advice"):

    message = user_message.lower()

    motivational_quotes = [
        "Small progress is still progress.",
        "Your future self will thank you for not giving up.",
        "Difficult roads often lead to beautiful destinations.",
        "You are stronger than you think.",
        "Focus on progress, not perfection."
    ]

    if any(word in message for word in ["sad", "upset", "depressed", "lonely"]):

        st.error("😔 It sounds like you're having a difficult time.")

        st.write("""
### Suggestions

✅ Talk to a trusted friend

✅ Go for a short walk

✅ Listen to calming music

✅ Write your thoughts in a journal
""")

    elif any(word in message for word in ["stress", "stressed", "pressure"]):

        st.warning("😫 Stress detected.")

        st.write("""
### Stress Relief Tips

✅ Drink water

✅ Take a 10 minute break

✅ Deep breathing exercises

✅ Focus on one task at a time
""")

    elif any(word in message for word in ["anxiety", "anxious", "nervous"]):

        st.warning("😟 Anxiety detected.")

        st.write("""
### Anxiety Management

✅ Practice box breathing

✅ Reduce screen time

✅ Write down your worries

✅ Stay present in the moment
""")

    elif any(word in message for word in ["exam", "study", "college"]):

        st.info("📚 Study Support")

        st.write("""
### Study Tips

✅ Study in 25-minute sessions

✅ Remove distractions

✅ Revise actively

✅ Sleep at least 7 hours
""")

    elif any(word in message for word in ["interview", "job", "placement"]):

        st.success("💼 Interview Guidance")

        st.write("""
### Placement Advice

✅ Practice common HR questions

✅ Prepare project explanations

✅ Maintain confidence

✅ Focus on communication skills
""")

    elif any(word in message for word in ["happy", "great", "good", "excited"]):

        st.success("😊 That's wonderful!")

        st.write("""
Keep doing things that make you feel positive and motivated.
""")

    else:

        st.info("🤝 Thank you for sharing.")

        st.write("""
### General Wellness Tips

✅ Stay hydrated

✅ Exercise regularly

✅ Maintain a sleep schedule

✅ Practice gratitude daily
""")

    st.markdown("---")

    st.subheader("🌟 Daily Motivation")

    st.success(random.choice(motivational_quotes))

st.markdown("---")

st.subheader("😫 Stress Level Checker")

stress_level = st.slider(
    "Rate your stress level",
    1,
    10,
    5
)

if stress_level <= 3:
    st.success("😊 Low Stress Level")

elif stress_level <= 7:
    st.warning("😐 Moderate Stress Level")

else:
    st.error("😫 High Stress Level")

    st.write("""
### Recommended Actions

• Deep breathing

• Meditation

• Take a break

• Talk to someone you trust
""")