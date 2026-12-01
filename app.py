import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader

genai.configure(api_key=(api_key=st.secrets["GEMINI_API_KEY"]))
model = genai.GenerativeModel("gemini-3.8-flash")

st.set_page_config(page_title="ResumeAI - Smart Resume Analyzer", page_icon="✨", layout="wide")

"""web design"""

st.markdown("""
<style>
    .main { background-color: #f8fafc; }
    .navbar {
        display: flex; justify-content: space-between; align-items: center;
        background: white; padding: 15px 30px; border-radius: 15px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05); margin-bottom: 20px;
    }
    .logo { font-size: 24px; font-weight: 800; color: #0f172a; }
    .logo span { color: #6366f1; }
    .nav-links { color: #64748b; font-weight: 500; }
    .hero {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #d946ef 100%);
        padding: 50px 40px; border-radius: 20px; color: white; text-align: center; margin-bottom: 25px;
    }
    .hero h1 { font-size: 42px; font-weight: 800; margin-bottom: 10px; }
    .hero p { font-size: 18px; opacity: 0.9; }
    .card {
        background: white; padding: 25px; border-radius: 15px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05); border: 1px solid #e2e8f0;
    }
    .feature-box {
        background: white; padding: 20px; border-radius: 15px; text-align: center;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    .footer { text-align: center; color: #94a3b8; margin-top: 40px; padding: 20px; font-size: 14px; }
    .stButton > button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white; border: none; padding: 12px 30px; border-radius: 30px;
        font-weight: 700; font-size: 16px; width: 100%;
    }
    .stButton > button:hover { opacity: 0.9; color: white; }
</style>
""", unsafe_allow_html=True)

# --- NAVBAR ---
st.markdown("""
<div class="navbar">
    <div class="logo">Resume<span>AI</span> ✨</div>
    <div class="nav-links">Home &nbsp; • &nbsp; Features &nbsp; • &nbsp; How It Works &nbsp; • &nbsp; Contact</div>
    <div><b>Get Started →</b></div>
</div>
""", unsafe_allow_html=True)

# --- HERO SECTION ---
st.markdown("""
<div class="hero">
    <h1>Your Resume, Perfected by AI</h1>
    <p>Get instant Match Score, Missing Skills & Interview Questions in seconds.<br>Trusted by 10,000+ Job Seekers</p>
</div>
""", unsafe_allow_html=True)

# --- FEATURES ---
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<div class="feature-box"><h3>🎯 Match Score</h3><p>Know how much your resume matches the job</p></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="feature-box"><h3>🧠 Skill Gap Analysis</h3><p>Find missing skills instantly</p></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="feature-box"><h3>💬 Interview Prep</h3><p>Get 5 real interview questions</p></div>', unsafe_allow_html=True)

st.write("")

# --- MAIN APP IN 2 COLUMNS ---
left, right = st.columns([1, 1])

with left:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("1. Job Description")
    jd = st.text_area("Paste Job Description Here", height=200, label_visibility="collapsed", placeholder="Paste the full Job Description here...")
    st.subheader("2. Upload Resume")
    uploaded_file = st.file_uploader("Upload Your Resume (PDF)", type=["pdf"], label_visibility="collapsed")
    analyze = st.button("✨ Analyze My Resume Now")
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📊 Your AI Report")
    if analyze:
        if uploaded_file and jd:
            with st.spinner("AI is analyzing your resume..."):
                reader = PdfReader(uploaded_file)
                resume_text = ""
                for page in reader.pages:
                    resume_text += page.extract_text() or ""
                prompt = f"""
                You are an expert HR Recruiter. Compare Resume and Job Description.
                Entire answer must be in English only.
                RESUME: {resume_text}
                JOB DESCRIPTION: {jd}
                Give answer in English in this format:
                1. Match Score in %
                2. Missing Skills
                3. Strengths
                4. Improvement Suggestions
                5. Interview Questions - Ask 5 questions in English
                """
                response = model.generate_content(prompt)
                st.markdown(response.text)
        else:
            st.warning("Please provide both Resume and Job Description!")
    else:
        st.info("👈 Upload your resume and paste job description to see your report here.")
        st.image("https://cdn-icons-png.flaticon.com/512/3135/3135755.png", width=200)
    st.markdown('</div>', unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("""
<div class="footer">
    <hr>
    <b>ResumeAI</b> - Built with ❤️ for Job Seekers | © 2026 All Rights Reserved<br>
    Privacy Policy • Terms of Service
</div>
""", unsafe_allow_html=True)