import streamlit as st

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Bristi Sen | Portfolio",
    page_icon="✨",
    layout="wide"
)

# ---------------- HIDE SIDEBAR ---------------- #

st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HERO SECTION ---------------- #

col1, col2 = st.columns([1, 2])

with col1:
    st.image("assets/profile.jpg", width=220)

with col2:

    st.title("Bristi Sen")

    st.subheader(
        "B.Tech Undergraduate | Computer Science & Engineering (Data Science)"
    )

    st.write("""
    B.Tech undergraduate in Computer Science and Engineering (Data Science)
    with a strong foundation in data analysis, machine learning,
    and user-focused application development.
    """)

    st.write("📍 Kolkata, India")
    st.write("📧 senbristi2004@gmail.com")
    st.write("📞 +91 9007597968")

    # ---------------- MAIN BUTTONS ---------------- #

    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        st.link_button(
            "🔗 LinkedIn",
            "https://linkedin.com/in/bristi-sen-709548311"
        )

    with col_btn2:
        with open("documents/resume.pdf", "rb") as file:
            st.download_button(
                label="📄 Download Resume",
                data=file,
                file_name="Bristi_Sen_Resume.pdf",
                mime="application/pdf"
            )

st.divider()

# ---------------- PORTFOLIO NAVIGATION ---------------- #

st.subheader("Portfolio Sections")

col3, col4 = st.columns(2)

with col3:

    st.page_link(
        "pages/technical_portfolio.py",
        label="💻 Technical Portfolio"
    )

    st.page_link(
        "pages/credentials.py",
        label="🏆 Academic & Professional Credentials"
    )

    st.page_link(
        "pages/reach_out.py",
        label="📬 Reach Out"
    )