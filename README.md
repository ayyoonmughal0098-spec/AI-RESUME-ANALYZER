# AI Resume Analyzer

[![Streamlit App](https://streamlit.io)](https://ai-resume-analyzer-welrr65nwvnsfmnytjm5sv.streamlit.app/

🚀 **[Live Demo: Open AI Resume Analyzer](https://streamlit.app)**

I built AI Resume Analyzer to help job seekers quickly check how well their resume matches a target job description. Upload your PDF resume and paste a job description to get an instant multi-metric match breakdown, missing skills, improvement tips, and tailored interview questions powered by Google Gemini.

## Features

🚀 **Try it Live:** [Open AI Resume Analyzer](https://ai-resume-analyzer-welrr65nwvnsfmnytjm5sv.streamlit.app/)

- **4-Metric Match Breakdown:** Calculates **Overall Match %**, **Skills Match %**, **Experience Fit %**, and **ATS Readability %** in clean dashboard cards.
- **Strengths & Missing Skills Analysis:** Highlights your key strengths alongside missing keywords from the job post.
- **Actionable Improvements & Interview Prep:** Provides targeted resume edits and **5 tailored interview questions** in organized tabs.
- **Sleek Dark Interface:** Clean, top-to-bottom Streamlit layout designed for fast PDF uploads and instant results.

## Project Files

- `app.py` — Main Streamlit application, PDF text extraction, and Gemini AI analysis logic.
- `requirements.txt` — Python libraries required to run the app.
- `.gitignore` — Excludes local secrets and virtual environments from version control.

## Running It Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com
   cd AI-RESUME-ANALYZER
   ```

2. **Set up a virtual environment**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key**
   Create `.streamlit/secrets.toml` in the project folder and add your Gemini API key:
   ```toml
   GEMINI_API_KEY = "your_api_key_here"
   ```

5. **Run the app**
   ```bash
   python -m streamlit run app.py
   ```

## Author

Built by **Ayyoon Mumtaz**.
