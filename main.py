import streamlit as st
import PyPDF2
import io
import os
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="ResumeIQ",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ── Clean Professional Styling ──
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap');

    /* Base */
    html, body, [data-testid="stAppViewContainer"] {
        background: #0F0F12 !important;
        color: #EDEDF0 !important;
    }

    [data-testid="stMain"] {
        background: #0F0F12 !important;
    }

    section[data-testid="stSidebar"] { display: none; }

    .block-container {
        max-width: 720px !important;
        padding: 2.5rem 1.5rem 4rem !important;
        font-family: 'Inter', sans-serif !important;
    }

    /* Header / Title */
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2.8rem;
        font-weight: 700;
        line-height: 1.1;
        color: #FFFFFF;
        margin-bottom: 0.75rem;
    }

    .hero-subtitle {
        font-size: 1.05rem;
        color: #A3A3B0;
        max-width: 480px;
        margin: 0 auto 2.5rem;
        line-height: 1.6;
    }

    /* Upload Area */
    [data-testid="stFileUploader"] {
        background: #1A1A21 !important;
        border: 2px dashed #3A3A44 !important;
        border-radius: 12px !important;
        padding: 2rem !important;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: #6366F1 !important;
    }

    /* Inputs */
    [data-testid="stTextInput"] input {
        background: #1A1A21 !important;
        border: 1px solid #2F2F38 !important;
        border-radius: 10px !important;
        color: #EDEDF0 !important;
        font-size: 1rem !important;
    }

    /* Button */
    [data-testid="stButton"] > button {
        width: 100% !important;
        background: #4F46E5 !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.85rem !important;
        font-weight: 600 !important;
        font-size: 1.02rem !important;
        transition: all 0.2s;
    }

    [data-testid="stButton"] > button:hover {
        background: #4338CA !important;
        transform: translateY(-1px);
    }

    /* Metric */
    [data-testid="stMetric"] {
        background: #1A1A21 !important;
        border: 1px solid #2F2F38 !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.85rem !important;
        color: #8B8B96 !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 2.4rem !important;
        font-weight: 700 !important;
        color: #C4C4FF !important;
    }

    /* Markdown */
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        font-family: 'Space Grotesk', sans-serif;
        color: #EDEDF0;
    }

    .stMarkdown p, .stMarkdown li {
        color: #B3B3BD;
        line-height: 1.75;
    }

    /* Footer */
    .footer {
        text-align: center;
        margin-top: 4rem;
        padding-top: 2rem;
        border-top: 1px solid #24242E;
        color: #6B6B78;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

# ── App Title ──
st.markdown("""
    <h1 class="hero-title">ResumeIQ</h1>
    <p class="hero-subtitle">
        Get a professional, detailed analysis of your resume from an AI recruiter.
    </p>
""", unsafe_allow_html=True)

# ── API Setup ──
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    st.error("GROQ_API_KEY not found in .env file.")
    st.stop()

client = Groq(api_key=GROQ_API_KEY)

# ── Inputs ──
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type="pdf",
    help="Only PDF files are supported"
)

job_role = st.text_input(
    "Target Role",
    placeholder="e.g. Senior Full-Stack Engineer, ML Engineer, Product Manager"
)

analyze_btn = st.button(
    "Analyze Resume", disabled=not uploaded_file, type="primary")

# ── Helper Functions ──


def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text


# ── Analysis Logic ──
if analyze_btn and uploaded_file is not None:
    try:
        with st.spinner("Analyzing your resume..."):
            # Extract text
            resume_text = extract_text_from_pdf(
                io.BytesIO(uploaded_file.read()))

            if not resume_text.strip():
                st.error(
                    "Could not extract text from the PDF. Please try another file.")
                st.stop()

            # Improved Prompt with forced score format
            prompt = f"""
You are an expert technical recruiter with 15+ years of experience.

Target Role: {job_role if job_role else "General Software Engineering role"}

Analyze the following resume and provide a detailed, constructive review.

**REQUIREMENT**: Start your response with this exact line:
**IMPACT_SCORE:** XX/100

Where XX is a number between 0 and 100.

Then provide a full professional analysis covering:
1. Overall Impact & Metrics Score (with explanation)
2. Strengths
3. Areas for Improvement
4. Specific bullet point rewrites (use X-Y-Z formula where possible)
5. ATS Optimization suggestions
6. Missing keywords for the target role

Resume:
\"\"\"{resume_text}\"\"\"

Be honest, constructive, and specific.
"""

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a senior technical recruiter providing high-quality resume analysis."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.6,
                max_tokens=4000
            )

            analysis = response.choices[0].message.content

            # Extract score
            score_match = re.search(
                r'\*\*IMPACT_SCORE:\*\*\s*(\d{1,3})/100', analysis)
            score = score_match.group(1) if score_match else "—"

            # Display score
            st.metric(
                label="Impact & Metrics Score",
                value=f"{score}/100",
                delta="Based on quantifiable achievements and clarity"
            )

            # Display analysis
            st.markdown("### Full Analysis")
            st.markdown(analysis)

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")

# ── Footer ──
st.markdown('<div class="footer">ResumeIQ • Powered by Groq • LLaMA 3.3 70B</div>',
            unsafe_allow_html=True)
