import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Resume Tailor", page_icon="📄", layout="wide")

st.title("AI Resume Tailor")
st.markdown("Paste your resume and a job description. Get a tailored resume instantly.")

api_key = st.sidebar.text_input("Gemini API Key", type="password", placeholder="Paste your Gemini API key here")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Your Master Resume")
    resume = st.text_area(label="resume", placeholder="Paste your full resume here...", height=400, label_visibility="collapsed")

with col2:
    st.subheader("Job Description")
    jd = st.text_area(label="jd", placeholder="Paste the job description here...", height=400, label_visibility="collapsed")

if st.button("Tailor My Resume", type="primary", use_container_width=True):
    if not api_key:
        st.error("Please enter your Gemini API key in the sidebar.")
    elif not resume:
        st.error("Please paste your resume.")
    elif not jd:
        st.error("Please paste the job description.")
    else:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""You are an expert resume writer and career coach with 15 years of experience helping candidates land roles at top companies.

Your task is to tailor the candidate resume for the specific job description provided.

MASTER RESUME:
{resume}

JOB DESCRIPTION:
{jd}

YOUR TASKS:

1. TAILORED RESUME
- Rewrite the resume to match the job description
- Mirror keywords and phrases from the JD naturally
- Quantify achievements wherever possible
- Keep the same experience and education - do not invent anything
- Reorder bullet points so most relevant ones appear first
- Keep it to one page worth of content

2. COVER LETTER
- Write a 3 paragraph cover letter for this role
- Paragraph 1: Hook - why you want this specific role
- Paragraph 2: Your top 2-3 most relevant experiences
- Paragraph 3: Close with enthusiasm and call to action

3. MATCH ANALYSIS
- Score the resume match from 0-100
- List top 5 keywords from JD that are now in the resume
- List top 3 gaps - skills in JD that are missing from resume

Format your response with clear headers:
## TAILORED RESUME
## COVER LETTER
## MATCH ANALYSIS
"""

        with st.spinner("Tailoring your resume... (this takes about 15-30 seconds)"):
            response = model.generate_content(prompt)

        st.success("Done! Your tailored resume is ready.")
        st.markdown("---")
        st.markdown(response.text)