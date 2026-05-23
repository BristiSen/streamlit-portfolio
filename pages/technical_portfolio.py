import streamlit as st

st.set_page_config(page_title="Technical Portfolio")
# ---------------- BACK BUTTON ---------------- #

st.page_link("app.py", label="⬅ Back to Home")

st.title("💻 Technical Portfolio")

st.write("""
A collection of technical projects, machine learning systems,
and practical tools focused on user-centric problem solving,
data-driven applications, and computational experimentation.
""")

# ---------------- GITHUB SECTION ---------------- #

st.divider()

st.subheader("🔗 GitHub Profile")

st.write("""
Additional mini-projects, experimental tools, utilities,
and ongoing technical work can be explored through my GitHub profile.
""")

st.link_button(
    "💻 Visit GitHub",
    "https://github.com/BristiSen"
)

# ---------------- DNA PROJECT ---------------- #

st.divider()

st.header("🧬 DNA Sequence Classification System")

st.write("""
A hybrid bioinformatics and machine learning platform designed
for DNA sequence classification, mutation analysis, motif detection,
and interpretable genomic experimentation.

The system combines computational intelligence with biological
insight through k-mer based feature engineering, GC-content analysis,
multi-model classification pipelines, and interactive sequence analysis tools.
""")

st.subheader("Key Features")

st.markdown("""
- K-mer based feature extraction
- GC-content analysis integration
- Random Forest, Logistic Regression, and Naive Bayes models
- Species classification using genomic datasets
- Promoter vs non-promoter detection
- Mutation impact analysis
- Sequence alignment and motif detection
- Biological interpretability and feature importance analysis
- Interactive Streamlit interface
""")

st.subheader("Technologies Used")

st.markdown("""
- Python
- Streamlit
- Scikit-learn
- Pandas & NumPy
- Matplotlib & Seaborn
""")

col1, col2 = st.columns(2)

with col1:
    st.link_button(
        "🌐 Live Application",
        "https://dna-sequence-classifier-h2rdkshdw6ux49fj4dn5uv.streamlit.app/"
    )

with col2:
    st.link_button(
        "💻 GitHub Repository",
        "https://github.com/BristiSen/DNA-Sequence-Classifier"
    )

# ---------------- PDF TOOL ---------------- #

st.divider()

st.header("📖 PDF Reading Time Estimator")

st.write("""
A lightweight frontend utility that estimates the time
required to complete a PDF based on reading speed and
daily reading duration.

The tool supports direct PDF uploads and automatic
page count detection using pdf.js.
""")

st.subheader("Technologies Used")

st.markdown("""
- HTML
- CSS
- Vanilla JavaScript
- pdf.js
- GitHub Pages
""")

col3, col4 = st.columns(2)

with col3:
    st.link_button(
        "🌐 Live Demo",
        "https://bristisen.github.io/pdf-reading-time-estimator/"
    )

with col4:
    st.link_button(
        "💻 GitHub Repository",
        "https://github.com/BristiSen/pdf-reading-time-estimator"
    )