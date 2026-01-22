
import streamlit as st
from backend import register_user, login_user
import base64

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="User Authentication System",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "home"

# ---------------- BACKGROUND IMAGE ----------------
def set_bg(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background: url("data:image/png;base64,{encoded}") no-repeat center center fixed;
            background-size: cover;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg("background.png")   # image same folder me ho
st.markdown("""
<style>

/* FORCE LIGHT THEME */
html, body, .stApp {
    background-color: #ffffff !important;
    color: #212529 !important;
}

/* Remove extra top padding */
.block-container {
    padding-top: 60px;
}

/* LEFT SIDE TITLE */
.main-title {
    font-size: 46px;
    font-weight: 900;
    color: #0d6efd;
}

.sub-title {
    font-size: 18px;
    color: #6c757d;
}

/* RIGHT SIDE CONTENT */
.right-box h2,
.right-box p,
label {
    color: #212529 !important;
}

/* INPUT FIELDS */
input, textarea {
    background-color: #ffffff !important;
    color: #212529 !important;
    border-radius: 10px !important;
}

/* Buttons */
.stButton > button {
    width: 100%;
    padding: 14px;
    border-radius: 14px;
    font-size: 16px;
    margin-top: 14px;
    background-color: #0d6efd;
    color: white;
    border: none;
}

.stButton > button:hover {
    background-color: #0b5ed7;
}

/* Footer */
.footer {
    text-align: center;
    margin-top: 80px;
    font-size: 14px;
    color: #6c757d;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HOME PAGE ----------------
if st.session_state.page == "home":
    col1, col2 = st.columns([1.4, 1])

    with col1:
        st.image("nsti_logo.png", width=180)
        st.markdown('<div class="main-title">User Authentication System</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub-title">Secure • Simple • Smart</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="right-box">', unsafe_allow_html=True)

        st.markdown("## Welcome 👋")
        st.markdown("<p>Access your account or create a new one</p>", unsafe_allow_html=True)

        if st.button("➕ Create Account"):
            st.session_state.page = "register"
            st.rerun()

        if st.button("🔑 Sign In"):
            st.session_state.page = "login"
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="footer">✨ Mini Project Created by Team AAVAA | NSTI Haldwani AI Project ✨</div>',
        unsafe_allow_html=True
    )

# ---------------- REGISTER PAGE ----------------
elif st.session_state.page == "register":
    st.subheader("📝 Create New Account")

    with st.form("register_form", clear_on_submit=True):
        name = st.text_input("👤 Name")
        email = st.text_input("📧 Email")
        password = st.text_input("🔒 Password", type="password")
        submit = st.form_submit_button("Register")

    if submit:
        if register_user(name, email, password):
            st.success("✅ Registration successful")
            st.session_state.page = "home"
            st.rerun()
        else:
            st.error("❌ Email already exists")

    if st.button("⬅ Back"):
        st.session_state.page = "home"
        st.rerun()

# ---------------- LOGIN PAGE ----------------
elif st.session_state.page == "login":
    st.subheader("🔐 User Login")

    with st.form("login_form", clear_on_submit=True):
        email = st.text_input("📧 Email")
        password = st.text_input("🔒 Password", type="password")
        submit = st.form_submit_button("Login")

    if submit:
        user = login_user(email, password)
        if user:
            st.success("✅ Login successful")
            st.session_state.page = "home"
            st.rerun()
        else:
            st.error("❌ Invalid credentials")

    if st.button("⬅ Back"):
        st.session_state.page = "home"
        st.rerun()
