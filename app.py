
import os
import streamlit as st
from supabase import create_client, Client
from streamlit_autorefresh import st_autorefresh
from datetime import datetime, timezone

# =====================================
# SMARTAVIATORAI V5.0
# =====================================

st.set_page_config(
    page_title="SmartAviatorAI V5.0",
    page_icon="✈️",
    layout="wide"
)

# AUTO REFRESH - every 30 seconds
st_autorefresh(interval=30000, key="aviation_refresh")

# =====================================
# CUSTOM DESIGN
# =====================================

st.markdown("""
<style>
.stApp {
    background-color: #071426;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
div.stButton > button {
    background-color: #087cf0;
    color: white;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SUPABASE CONNECTION
# =====================================

@st.cache_resource
def connect_supabase():
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")

    if url and key:
        return create_client(url, key)
    return None

supabase = connect_supabase()

# =====================================
# HEADER
# =====================================

st.title("✈️ SmartAviatorAI V5.0")
st.caption("AI-Powered Smart Aviation Assistant")

st.divider()

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("✈️ SmartAviatorAI")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Account", "About"]
)

# =====================================
# AUTHENTICATION
# =====================================

if "user" not in st.session_state:
    st.session_state.user = None

if page == "Account":

    st.header("🔐 User Authentication")

    if supabase is None:
        st.warning("Supabase is not configured yet.")
    else:
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Sign In"):
                try:
                    result = supabase.auth.sign_in_with_password({
                        "email": email,
                        "password": password
                    })
                    st.session_state.user = result.user
                    st.success("Login successful!")
                except Exception as e:
                    st.error(f"Login failed: {e}")

        with col2:
            if st.button("Create Account"):
                try:
                    result = supabase.auth.sign_up({
                        "email": email,
                        "password": password
                    })
                    st.success("Account request submitted. Check your email.")
                except Exception as e:
                    st.error(f"Registration failed: {e}")

        if st.session_state.user:
            st.success("You are signed in.")

            if st.button("Sign Out"):
                supabase.auth.sign_out()
                st.session_state.user = None
                st.rerun()

# =====================================
# DASHBOARD
# =====================================

elif page == "Dashboard":

    st.header("🌍 Aviation Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("System Status", "ONLINE")

    with col2:
        st.metric("Refresh Rate", "30 Seconds")

    with col3:
        st.metric(
            "Current Time",
            datetime.now(timezone.utc).strftime("%H:%M:%S UTC")
        )

    st.divider()

    st.subheader("🛫 Smart Aviation Control Center")

    st.info(
        "Welcome to SmartAviatorAI V5.0. "
        "Your aviation assistant dashboard is ready."
    )

    st.warning(
        "Live flight tracking and AI predictions "
        "will be integrated in the next development stage."
    )

# =====================================
# ABOUT
# =====================================

elif page == "About":

    st.header("About SmartAviatorAI V5.0")

    st.write("""
    SmartAviatorAI is an AI-powered aviation assistant.

    Core development modules:
    - Smart Aviation Dashboard
    - Supabase Authentication
    - Database Integration
    - Automatic Refresh
    - AI Aviation Intelligence
    - Flight Information Integration
    """)

    st.caption("SmartAviatorAI V5.0")