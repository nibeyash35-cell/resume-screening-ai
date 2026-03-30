import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import PyPDF2

# Page config
st.set_page_config(page_title="AI Resume Screener", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .title {
        font-size: 40px;
        font-weight: bold;
        color: #4CAF50;
    }
    .card {
        padding: 15px;
        border-radius: 10px;
        background-color: #1e1e1e;
        margin-bottom: 15px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">📄 AI Resume Screening System</div>', unsafe_allow_html=True)
st.write("Smart candidate ranking using NLP")

# PDF text extractor
def extract_text(file):
    pdf = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text()
    return text

# Layout
col1, col2 = st.columns(2)

with col1:
    job = st.text_area("📌 Job Description", height=200)

with col2:
    uploaded_files = st.file_uploader("📂 Upload Resumes", type=["pdf"], accept_multiple_files=True)

# Button
if st.button("🚀 Analyze Candidates"):
    if job and uploaded_files:
        texts = []
        names = []

        for file in uploaded_files:
            text = extract_text(file)
            texts.append(text)
            names.append(file.name)

        documents = [job] + texts

        vectorizer = TfidfVectorizer(stop_words="english")
        vectors = vectorizer.fit_transform(documents)

        scores = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

        results = list(zip(names, scores))
        results = sorted(results, key=lambda x: x[1], reverse=True)

        st.subheader("📊 Results")

        for i, (name, score) in enumerate(results):
            rank = ["🥇", "🥈", "🥉"]
            badge = rank[i] if i < 3 else "🏅"

            st.markdown(f"""
            <div class="card">
                <h4>{badge} {name}</h4>
                <p><b>Match Score:</b> {round(score*100,2)}%</p>
            </div>
            """, unsafe_allow_html=True)

            st.progress(score)

    else:
        st.warning("⚠️ Please add job description and upload resumes")