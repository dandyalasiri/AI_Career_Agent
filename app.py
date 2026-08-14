import os
import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

st.set_page_config(
    page_title="AI Career Agent",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Placement & Career Agent")
st.write("Build your placement-ready career plan using AI.")

# Get API key from environment
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY is not configured.")
    st.stop()

# Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    temperature=0.4,
    google_api_key=api_key
)

career_prompt = ChatPromptTemplate.from_template("""
You are an AI Placement and Career Agent for Computer Science students.

Analyze this student's profile:

Name: {name}
Degree: {degree}
Year: {year}
CGPA: {cgpa}
Programming Languages: {languages}
Technical Skills: {skills}
Projects: {projects}
Certifications: {certifications}
Interests: {interests}
GitHub Profile: {github}

Provide:

1. Current skill analysis
2. Skill gaps
3. Three recommended projects
4. GitHub profile evaluation
5. Technologies to learn
6. Placement preparation roadmap
7. Placement readiness score out of 100

Give a clear and student-friendly answer.
""")

st.header("Enter Your Details")

name = st.text_input("Name")
degree = st.text_input("Degree", "B.Tech CSE")
year = st.text_input("Year", "2nd Year")
cgpa = st.text_input("CGPA")

languages = st.text_input(
    "Programming Languages",
    "Python, Java, C"
)

skills = st.text_area(
    "Technical Skills",
    "DBMS, SQL, HTML, CSS, Machine Learning"
)

projects = st.text_area(
    "Projects",
    "Student Registration System"
)

certifications = st.text_area(
    "Certifications",
    "Introduction to Machine Learning"
)

interests = st.text_input(
    "Career Interests",
    "AI, Machine Learning, Cloud Computing"
)

github = st.text_input(
    "GitHub Profile / Description"
)

if st.button("🚀 Generate Career Report"):

    if not name:
        st.warning("Please enter your name.")
    else:

        with st.spinner("AI Career Agent is analyzing your profile..."):

            response = llm.invoke(
                career_prompt.format_messages(
                    name=name,
                    degree=degree,
                    year=year,
                    cgpa=cgpa,
                    languages=languages,
                    skills=skills,
                    projects=projects,
                    certifications=certifications,
                    interests=interests,
                    github=github
                )
            )

        st.success("Career analysis completed!")

        st.markdown("## 📊 Your AI Career Report")

        st.write(response.content)
