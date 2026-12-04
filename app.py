
import streamlit as st
from supabase import create_client
from datetime import datetime, timezone

# =====================================
# SMARTAVIATORAI V5.0
# =====================================

st.set_page_config(
    page_title="SmartAviatorAI V5.0",
    page_icon="✈️",
    layout="wide"
)

# =====================================
# AUTO REFRESH
# =====================================

try:
    from streamlit_autorefresh import st_autorefresh
    st_autorefresh(interval=30000, key="aviation_refresh")
except ImportError:
    pass

# =====================================
# DESIGN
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
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SUPABASE CONNECTION
# =====================================

@st.cache_resource
def connect_supabase():
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]

        return create_client(url, key)

    except Exception:
        return None


supabase = connect_supabase()

# =====================================
# SESSION
# =====================================

if "user" not in st.session_state:
    st.session_state.user = None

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
# ACCOUNT / AUTHENTICATION
# =====================================

if page == "Account":

    st.header("🔐 SmartAviatorAI Account")

    if supabase is None:
        st.error(
            "Supabase connection failed. "
            "Check your Streamlit Secrets."
        )

    else:

        if st.session_state.user is None:

            tab1, tab2 = st.tabs(["Login", "Register"])

            with tab1:

                st.subheader("Welcome Back")

                login_email = st.text_input(
                    "Email Address",
                    key="login_email"
                )

                login_password = st.text_input(
                    "Password",
                    type="password",
                    key="login_password"
                )

                if st.button("Sign In", key="login_button"):

                    if not login_email or not login_password:
                        st.warning("Enter email and password.")

                    else:
                        try:
                            result = supabase.auth.sign_in_with_password({
                                "email": login_email,
                                "password": login_password
                            })

                            st.session_state.user = result.user

                            st.success("Login successful!")
                            st.rerun()

                        except Exception:
                            st.error(
                                "Login failed. Check your email "
                                "and password."
                            )

            with tab2:

                st.subheader("Create New Account")

                register_email = st.text_input(
                    "Email Address",
                    key="register_email"
                )

                register_password = st.text_input(
                    "Create Password",
                    type="password",
                    key="register_password"
                )

                confirm_password = st.text_input(
                    "Confirm Password",
                    type="password",
                    key="confirm_password"
                )

                if st.button("Create Account", key="register_button"):

                    if not register_email or not register_password:
                        st.warning("Fill in all required fields.")

                    elif len(register_password) < 8:
                        st.warning(
                            "Password must contain at least 8 characters."
                        )

                    elif register_password != confirm_password:
                        st.error("Passwords do not match.")

                    else:
                        try:
                            result = supabase.auth.sign_up({
                                "email": register_email,
                                "password": register_password
                            })

                            if result.user:
                                st.success(
                                    "Registration successful! "
                                    "Check your email for confirmation "
                                    "if required."
                                )
                            else:
                                st.info(
                                    "Please check your email "
                                    "to complete registration."
                                )

                        except Exception:
                            st.error(
                                "Registration failed. "
                                "Check your email or try again."
                            )

        else:

            st.success("You are signed in!")

            st.write(
                "Email: " + (st.session_state.user.email or "")
            )

            st.info("Welcome to your SmartAviatorAI account.")

            if st.button("Sign Out"):

                try:
                    supabase.auth.sign_out()
                finally:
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
    - User Registration
    - Secure Login
    - User Account Management
    - Database Integration
    - Automatic Refresh
    - AI Aviation Intelligence
    - Flight Information Integration
    """)

    st.caption("SmartAviatorAI V5.0")
