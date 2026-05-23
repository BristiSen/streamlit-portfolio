import streamlit as st

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(page_title="Reach Out")

# ---------------- BACK BUTTON ---------------- #

st.page_link("app.py", label="⬅ Back to Home")

# ---------------- TITLE ---------------- #

st.title("📬 Reach Out")

st.write("""
Professional and social platforms through which I can be contacted.
""")

st.divider()

# ---------------- CONTACT BUTTONS ---------------- #

st.subheader("Professional Contact")

col1, col2 = st.columns(2)

with col1:
    st.link_button(
        "📧 College Email",
        "mailto:bristi.sen.fiem.csds23@teamfuture.in"
    )

with col2:
    st.link_button(
        "📞 Contact Number",
        "tel:+919007597968"
    )

# ---------------- SOCIALS ---------------- #

st.divider()

st.subheader("Social Platforms")

col3, col4 = st.columns(2)

with col3:

    st.link_button(
        "🔗 LinkedIn",
        "https://linkedin.com/in/bristi-sen-709548311"
    )

    st.link_button(
        "💻 GitHub",
        "https://github.com/BristiSen"
    )

with col4:

    st.link_button(
        "📸 Instagram",
        "https://www.instagram.com/sen_bristi_/"
    )

    st.link_button(
        "🐦 X / Twitter",
        "https://x.com/sen_bristi_"
    )

# ---------------- FACEBOOK ---------------- #

st.link_button(
    "📘 Facebook",
    "https://www.facebook.com/bristi.sen.7106670/"
)