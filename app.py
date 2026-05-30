import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="MindCare Pro",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
    background: linear-gradient(135deg,#0f172a,#1e293b);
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

st.title("🧠 MindCare Pro")
st.caption("AI-Powered Mental Wellness Platform")

# Create users.csv if not exists
if not os.path.exists("users.csv"):
    pd.DataFrame(columns=["Username", "Password"]).to_csv(
        "users.csv",
        index=False
    )

tab1, tab2 = st.tabs(["Login", "Signup"])

# LOGIN
with tab1:

    st.subheader("🔐 Login")

    login_user = st.text_input(
        "Username",
        key="login_user"
    )

    login_pass = st.text_input(
        "Password",
        type="password",
        key="login_pass"
    )

    if st.button("Login"):

        users = pd.read_csv("users.csv")

        user_exists = users[
            (users["Username"] == login_user)
            &
            (users["Password"] == login_pass)
        ]

        if len(user_exists) > 0:
            st.success(
                f"Welcome back, {login_user}! 🎉"
            )
        else:
            st.error(
                "Invalid username or password"
            )

# SIGNUP
with tab2:

    st.subheader("📝 Create Account")

    new_user = st.text_input(
        "Choose Username"
    )

    new_pass = st.text_input(
        "Choose Password",
        type="password"
    )

    if st.button("Signup"):

        users = pd.read_csv("users.csv")

        if new_user in users["Username"].values:

            st.warning(
                "Username already exists."
            )

        else:

            new_data = pd.DataFrame({
                "Username": [new_user],
                "Password": [new_pass]
            })

            new_data.to_csv(
                "users.csv",
                mode="a",
                header=False,
                index=False
            )

            st.success(
                "Account created successfully! 🎉"
            )

st.markdown("---")

st.info(
    "Use the sidebar to access Mood Tracker, Analytics, AI Assistant and Profile."
)