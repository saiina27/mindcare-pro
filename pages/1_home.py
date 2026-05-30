import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Home",
    page_icon="🏠",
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

h1,h2,h3,p{
    color:white;
}

.card{
    background:#334155;
    padding:20px;
    border-radius:15px;
    text-align:center;
    margin:10px;
    box-shadow:0px 4px 10px rgba(0,0,0,0.3);
}

</style>
""", unsafe_allow_html=True)

entries = 0

if os.path.exists("mood_data.csv") and os.path.getsize("mood_data.csv") > 0:
    history = pd.read_csv("mood_data.csv")
    entries = len(history)

st.title("🧠 MindCare Pro")
st.caption("AI-Powered Mental Wellness Platform")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Mood Entries", entries)

with col2:
    st.metric("Wellness Score", "85%")

with col3:
    st.metric("Stress Level", "Low")

with col4:
    st.metric("Current Streak", "7 Days")

st.markdown("---")

st.subheader("🌱 Today's Wellness Reminder")

st.success(
    "Take a few minutes today to reflect, breathe deeply, and appreciate your progress."
)

st.markdown("---")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="card">
        <h3>😊 Mood Tracker</h3>
        <p>Track your daily emotions and journal entries.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="card">
        <h3>📊 Analytics</h3>
        <p>View mood trends, reports and wellness insights.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="card">
        <h3>🤖 AI Assistant</h3>
        <p>Receive wellness guidance and mental health support.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

st.subheader("📖 About MindCare Pro")

st.write("""
MindCare Pro is a mental wellness platform that helps users:

✅ Track moods

✅ Analyze emotions

✅ Manage stress

✅ Monitor wellness

✅ Get AI-inspired guidance

✅ Visualize mood analytics
""")

st.markdown("---")

st.info("👈 Use the sidebar to explore all features.")