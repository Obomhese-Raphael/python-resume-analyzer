import streamlit as st
import PyPDF2
import io
import os
from groq import Groq  # 1. Switched from openai to groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📃", layout="centered")

st.title("AI Resume Analyzer")
st.markdown("Upload your resume in PDF format and get insights and suggestions to improve it tailored to the job you're applying for.")

# 2. Update to use GROQ_API_KEY
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
job_role = st.text_input("Enter the job role you're applying for (Optional)")

analyze = st.button("Analyze Resume")


def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text


def extract_text_from_file(file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")


if analyze and uploaded_file is not None:
    try:
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("The uploaded file is empty. Please upload a valid resume.")
            st.stop()

        prompt = f"""
        You are an expert technical recruiter and senior talent acquisition manager specializing in software engineering and modern tech stacks. Your task is to rigorously review the provided resume text and deliver a brutal, constructive, and highly actionable analysis.

        Target Role Context: {job_role if job_role else 'General Full-Stack / Mobile Software Engineer'}

        Analyze the resume against the following structured framework:

        1. IMPACT & METRICS SCORE (0-100)
        - Evaluate if the candidate uses strong action verbs and quantifies achievements (e.g., "reduced latency by 30%", "managed a team of 4").
        - Identify at least 3 bullet points that are weak or passive and rewrite them to be highly impactful using the Google X-Y-Z formula: "Accomplished [X] as measured by [Y], by doing [Z]".

        2. TECH STACK & SKILLS PRESENTATION
        - Cross-reference the skills listed in the summary section with how they are actually demonstrated in the experience descriptions. 
        - Flag any "fluff" or outdated skills. Point out missing keywords critical for a modern {job_role if job_role else 'developer'} role.

        3. ATS (APPLICANT TRACKING SYSTEM) COMPLIANCE
        - Flag potential formatting traps, parsing issues, or overly complex layouts based on the text structure.
        - List the top 5 high-density keywords the candidate must include to pass automated screeners for this specific target role.

        4. TARGETED IMPROVEMENTS FOR THE ROLE
        - Provide a bulleted checklist of exactly what to add, edit, or delete to make this resume irresistibly attractive for a modern {job_role if job_role else 'tech application'}.

        Resume content to analyze:
        \"\"\"
        {file_content}
        \"\"\"

        Format your entire response using clean, professional Markdown with clear headers, bolded key phrases, and a structured, scannable layout. Avoid generic praise; provide specific, tactical edits.
        """

        # 3. Initialize Groq client instead of OpenAI
        client = Groq(api_key=GROQ_API_KEY)

        # 4. Use a Groq-supported model and call chat.completions
        with st.spinner("Analyzing with Groq speed..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # Excellent reasoning model on Groq
                messages=[
                    {"role": "system", "content": "You are an expert technical recruiter and senior talent acquisition manager "
                     "specializing in software engineering and modern tech stacks. Your task is to "
                     "rigorously review resume text and deliver a brutal, constructive, and highly "
                     "actionable analysis using clean, professional Markdown with clear headers."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500  # Bumped up slightly to allow full breakdown
            )

        st.markdown("### Resume Analysis:")
        st.markdown(response.choices[0].message.content)

    except Exception as e:
        st.error(f"An error occurred while processing the resume: {str(e)}")
