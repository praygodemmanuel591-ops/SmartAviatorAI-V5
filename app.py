
import streamlit as st
from supabase import create_client
from datetime import datetime, timezone

st.set_page_config(
    page_title="SmartAviatorAI V5.0",
    page_icon="✈️",
    layout="wide"
)

try:
    from streamlit_autorefresh import st_autorefresh
    st_autorefresh(interval=30000, key="aviation_refresh")
except ImportError:
    pass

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


def connect_supabase():
    url = str(st.secrets["SUPABASE_URL"]).strip().rstrip("/")
    key = str(st.secrets["SUPABASE_KEY"]).strip()

    # Ondoa njia zisizotakiwa kwenye Project URL
    for suffix in ("/rest/v1", "/auth/v1"):
        if url.endswith(suffix):
            url = url[:-len(suffix)]

    if not url.startswith("https://"):
        raise ValueError("Supabase URL must start with https://")

    return create_client(url, key)


try:
    supabase = connect_supabase()
    connection_error = None
except Exception as e:
    supabase = None
    connection_error = str(e)


if "user" not in st.session_state:
    st.session_state.user = None


st.title("✈️ SmartAviatorAI V5.0")
st.caption("AI-Powered Smart Aviation Assistant")
st.divider()

st.sidebar.title("✈️ SmartAviatorAI")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Account", "About"]
)


if page == "Account":

    st.header("🔐 SmartAviatorAI Account")

    if supabase is None:
        st.error("Supabase connection failed.")
        st.code(connection_error)

    elif st.session_state.user is None:

        tab1, tab2 = st.tabs(["Login", "Register"])

        with tab1:
            st.subheader("Welcome Back")

            email = st.text_input(
                "Email Address",
                key="login_email"
            )

            password = st.text_input(
                "Password",
                type="password",
                key="login_password"
            )

            if st.button("Sign In"):
                if not email or not password:
                    st.warning("Enter email and password.")
                else:
                    try:
                        result = supabase.auth.sign_in_with_password({
                            "email": email.strip(),
                            "password": password
                        })

                        st.session_state.user = result.user
                        st.success("Login successful!")
                        st.rerun()

                    except Exception as e:
                        st.error("Login failed.")
                        st.code(str(e))

        with tab2:
            st.subheader("Create New Account")

            reg_email = st.text_input(
                "Email Address",
                key="register_email"
            )

            reg_password = st.text_input(
                "Create Password",
                type="password",
                key="register_password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                key="confirm_password"
            )

            if st.button("Create Account"):

                if not reg_email or not reg_password:
                    st.warning("Fill in all required fields.")

                elif len(reg_password) < 8:
                    st.warning("Password must have at least 8 characters.")

                elif reg_password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    try:
                        result = supabase.auth.sign_up({
                            "email": reg_email.strip(),
                            "password": reg_password
                        })

                        if result.user:
                            if result.session:
                                st.session_state.user = result.user
                                st.success("Account created successfully!")
                                st.rerun()
                            else:
                                st.success(
                                    "Registration submitted. "
                                    "Check your email for confirmation."
                                )
                        else:
                            st.warning("Please try again.")

                    except Exception as e:
                        st.error("Registration failed. Actual error:")
                        st.code(str(e))

    else:
        st.success("You are signed in!")

        st.write(
            "Email: " + (st.session_state.user.email or "")
        )

        st.info("Welcome to your SmartAviatorAI account.")

        if st.button("Sign Out"):
            try:
                supabase.auth.sign_out()
            except Exception as e:
                st.error(str(e))
            finally:
                st.session_state.user = None
                st.rerun()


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
