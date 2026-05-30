import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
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

[data-testid="stMetric"]{
    background:#334155;
    padding:15px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

st.title("📊 Mood Analytics Dashboard")

if os.path.exists("mood_data.csv") and os.path.getsize("mood_data.csv") > 0:

    try:

        history = pd.read_csv("mood_data.csv")

        if len(history) > 0:

            st.subheader("📈 Overview")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Total Entries",
                    len(history)
                )

            with col2:
                st.metric(
                    "Unique Moods",
                    history["Mood"].nunique()
                )

            with col3:

                mode_series = history["Mood"].mode()

                if not mode_series.empty:
                    most_common = mode_series.iloc[0]
                else:
                    most_common = "No Data"

                st.metric(
                    "Most Common Mood",
                    most_common
                )

            st.markdown("---")

            st.subheader("📋 Mood History")

            st.dataframe(
                history,
                use_container_width=True
            )

            st.markdown("---")

            with open("mood_data.csv", "rb") as file:

                st.download_button(
                    label="📥 Download Mood Report",
                    data=file,
                    file_name="mindcare_report.csv",
                    mime="text/csv"
                )

            st.markdown("---")

            st.subheader("📊 Mood Distribution")

            mood_counts = history["Mood"].value_counts()

            fig, ax = plt.subplots(figsize=(8, 4))

            ax.bar(
                mood_counts.index,
                mood_counts.values
            )

            ax.set_xlabel("Mood")
            ax.set_ylabel("Count")
            ax.set_title("Mood Distribution")

            st.pyplot(fig)

            st.markdown("---")

            st.subheader("🥧 Mood Breakdown")

            fig2, ax2 = plt.subplots(figsize=(6, 6))

            ax2.pie(
                mood_counts.values,
                labels=mood_counts.index,
                autopct="%1.1f%%"
            )

            ax2.set_title(
                "Mood Percentage Distribution"
            )

            st.pyplot(fig2)

            st.markdown("---")

            st.subheader("🌱 Wellness Insights")

            happy_count = len(
                history[
                    history["Mood"].astype(str).str.contains(
                        "Happy",
                        na=False
                    )
                ]
            )

            total_entries = len(history)

            happiness_score = int(
                (happy_count / max(total_entries, 1)) * 100
            )

            st.metric(
                "Happiness Score",
                f"{happiness_score}%"
            )

            if happiness_score >= 70:
                st.success(
                    "Excellent emotional wellness trend detected! 🎉"
                )

            elif happiness_score >= 40:
                st.warning(
                    "Your mood is balanced. Keep practicing healthy habits."
                )

            else:
                st.error(
                    "Your recent moods indicate stress or sadness. Consider self-care activities."
                )

        else:

            st.warning(
                "No mood entries found."
            )

    except Exception as e:

        st.error(
            f"Error reading mood data: {e}"
        )

else:

    st.warning(
        "No mood data available yet. Add entries from Mood Tracker first."
    )