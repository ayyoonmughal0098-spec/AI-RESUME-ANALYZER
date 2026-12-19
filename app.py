import json
import re
import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader

st.set_page_config(page_title="ResumeAI - Smart Resume Analyzer", page_icon="✨", layout="wide")

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-3.8-flash")

st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent;}

    .stApp {
        background-color: #09090b;
        color: #fafafa;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1120px;
    }

    .navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #111114;
        padding: 14px 24px;
        border-radius: 12px;
        border: 1px solid #27272a;
        margin-bottom: 16px;
    }
    .logo {
        font-size: 22px;
        font-weight: 800;
        color: #f4f4f5;
        letter-spacing: -0.02em;
    }
    .logo span {
        background: linear-gradient(90deg, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .nav-badge {
        background: rgba(99, 102, 241, 0.15);
        color: #a5b4fc;
        border: 1px solid rgba(99, 102, 241, 0.35);
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 600;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #121216;
        border: 1px solid #27272a !important;
        border-radius: 14px !important;
        padding: 0.65rem;
    }

    div[data-testid="stMetric"] {
        background-color: #16161c;
        border: 1px solid #2e2e38;
        border-radius: 12px;
        padding: 14px 16px;
    }

    .stButton > button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: #ffffff;
        border: none;
        padding: 12px 24px;
        border-radius: 10px;
        font-weight: 700;
        font-size: 15px;
        width: 100%;
        transition: all 0.2s ease;
    }
    .stButton > button:hover {
        opacity: 0.92;
        color: #ffffff;
    }

    .footer {
        text-align: center;
        color: #71717a;
        margin-top: 36px;
        padding-top: 16px;
        border-top: 1px solid #27272a;
        font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)

# --- TOP HEADER ---
st.markdown("""
<div class="navbar">
    <div class="logo">Resume<span>AI</span> ✨</div>
    <div class="nav-badge">ATS Score • Skill Gap • Interview Prep</div>
</div>
""", unsafe_allow_html=True)

# --- 1. TOP INPUT SECTION ---
with st.container(border=True):
    in_left, in_right = st.columns([1.2, 1], gap="large")
    with in_left:
        st.subheader("1. Job Description")
        jd = st.text_area(
            "Paste Job Description Here",
            height=170,
            label_visibility="collapsed",
            placeholder="Paste the full Job Description here..."
        )
    with in_right:
        st.subheader("2. Upload Resume (PDF)")
        uploaded_file = st.file_uploader(
            "Upload Your Resume (PDF)",
            type=["pdf"],
            label_visibility="collapsed"
        )
        if uploaded_file:
            st.caption(f"✅ File ready: **{uploaded_file.name}**")
        else:
            st.caption("Upload a text-based PDF resume to compare against the job post.")

    analyze = st.button("✨ Analyze My Resume Now")

st.write("")

# --- 2. RESULTS SECTION (PERCENTAGE BOXES + DETAILS BELOW) ---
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

            Return ONLY valid JSON (no markdown fences, no extra text) in this exact format:
            {{
                "overall_match": 80,
                "skills_match": 75,
                "experience_match": 85,
                "ats_readability": 90,
                "summary": "One short professional sentence summarizing overall fit.",
                "missing_skills": ["Skill 1", "Skill 2", "Skill 3"],
                "strengths": ["Strength 1", "Strength 2", "Strength 3"],
                "improvements": ["Suggestion 1", "Suggestion 2", "Suggestion 3"],
                "interview_questions": [
                    "Question 1",
                    "Question 2",
                    "Question 3",
                    "Question 4",
                    "Question 5"
                ]
            }}
            """
            response = model.generate_content(prompt)

            try:
                cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", response.text.strip(), flags=re.MULTILINE)
                data = json.loads(cleaned)

                overall = int(data.get("overall_match", 0))
                skills_pct = int(data.get("skills_match", 0))
                exp_pct = int(data.get("experience_match", 0))
                ats_pct = int(data.get("ats_readability", 0))

                # --- SMALL PERCENTAGE BOXES ROW ---
                st.subheader("📊 Match Score Breakdown")
                m1, m2, m3, m4 = st.columns(4)
                with m1:
                    st.metric("🎯 Overall Match", f"{overall}%")
                with m2:
                    st.metric("🧠 Skills Match", f"{skills_pct}%")
                with m3:
                    st.metric("💼 Experience Fit", f"{exp_pct}%")
                with m4:
                    st.metric("📄 ATS Readability", f"{ats_pct}%")

                st.progress(max(0, min(100, overall)) / 100)
                if data.get("summary"):
                    st.info(data["summary"])

                st.write("")

                # --- DETAILED BREAKDOWN BELOW ---
                col_a, col_b = st.columns(2, gap="large")
                with col_a:
                    with st.container(border=True):
                        st.subheader("✅ Key Strengths")
                        for s in data.get("strengths", list()):
                            st.markdown(f"- {s}")

                with col_b:
                    with st.container(border=True):
                        st.subheader("⚠️ Missing Skills")
                        missing = data.get("missing_skills", list())
                        if missing:
                            for m in missing:
                                st.markdown(f"- **{m}**")
                        else:
                            st.success("No major missing skills found!")

                st.write("")

                with st.container(border=True):
                    tab1, tab2 = st.tabs(["🛠️ Improvement Suggestions", "💬 5 Tailored Interview Questions"])
                    with tab1:
                        for i, tip in enumerate(data.get("improvements", list()), 1):
                            st.markdown(f"**{i}.** {tip}")
                    with tab2:
                        for i, q in enumerate(data.get("interview_questions", list()), 1):
                            st.markdown(f"**Q{i}.** {q}")

            except Exception:
                # Clean fallback if response is plain text
                with st.container(border=True):
                    st.subheader("📊 Your AI Report")
                    st.markdown(response.text)
    else:
        st.warning("Please provide both Resume and Job Description!")
else:
    with st.container(border=True):
        st.info("👆 Paste a Job Description and upload your PDF Resume above, then click **Analyze My Resume Now** to view your percentage scores and full report.")

# --- FOOTER ---
st.markdown("""
<div class="footer">
    <b>ResumeAI</b> - Built with ❤️ by Ayyoon Mumtaz
</div>
""", unsafe_allow_html=True)
