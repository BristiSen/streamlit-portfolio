import streamlit as st

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Academic & Professional Credentials"
)

# ---------------- BACK BUTTON ---------------- #

st.page_link("app.py", label="⬅ Back to Home")

# ---------------- TITLE ---------------- #

st.title("🏆 Academic & Professional Credentials")

st.write("""
Academic records, examination results,
and professional certification documents
presented in reverse chronological order.
""")

# ---------------- DOCUMENTS ---------------- #

records = [

    ("Industrial Training Certificate", "documents/training_certificate.pdf"),

    ("Semester 5 Result", "documents/sem5.pdf"),

    ("Semester 4 Result", "documents/sem4.pdf"),

    ("Semester 3 Result", "documents/sem3.pdf"),

    ("Semester 2 Result", "documents/sem2.pdf"),

    ("Semester 1 Result", "documents/sem1.pdf"),

    ("Class XII Board Examination", "documents/class12.pdf"),

    ("Class X Board Examination", "documents/class10.pdf")
]

# ---------------- DISPLAY ---------------- #

for title, file_path in records:

    st.divider()

    st.subheader(title)

    with open(file_path, "rb") as pdf_file:
        PDFbyte = pdf_file.read()

    st.download_button(
        label=f"📄 Download {title}",
        data=PDFbyte,
        file_name=f"{title}.pdf",
        mime="application/pdf"
    )