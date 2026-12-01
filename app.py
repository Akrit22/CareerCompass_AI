import os
import re
from collections import Counter

import pandas as pd
import plotly.express as px
import streamlit as st

from career_engine import (
    load_career_data,
    parse_skills,
    recommend_careers,
    skill_gap,
    extract_resume_text,
    build_roadmap,
)
from database import (
    init_db,
    save_profile,
    load_profiles,
    get_database_status,
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# CUSTOM DESIGN
# =========================================================

st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
    }

    .main-title {
        font-size: 38px;
        font-weight: 800;
        color: #60a5fa;
        margin-bottom: 0;
    }

    .subtitle {
        color: #a1a1aa;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 23px;
        font-weight: 700;
        color: #e5e7eb;
        margin-top: 12px;
    }

    .info-card {
        background: #1e293b;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    .small-label {
        color: #94a3b8;
        font-size: 13px;
    }

    .small-value {
        color: #f8fafc;
        font-size: 25px;
        font-weight: 700;
    }

    div[data-testid="stMetric"] {
        background: #1e293b;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    .stButton button {
        border-radius: 9px;
        font-weight: 600;
    }

    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<p class="main-title">🧭 CareerCompass AI</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">'
    'Your intelligent companion for career discovery, '
    'skill development and professional growth.'
    '</p>',
    unsafe_allow_html=True
)


# =========================================================
# DATA AND DATABASE
# =========================================================

@st.cache_data
def get_data():
    return load_career_data()


try:
    df = get_data()
except Exception as exc:
    st.error(f"Unable to load career dataset: {exc}")
    st.stop()

if df.empty:
    st.error(
        "No career data found. "
        "Please add career_research_data.csv to your project root."
    )
    st.stop()

try:
    init_db()
    db_status = get_database_status()
    db_connected = True
except Exception as exc:
    db_status = "Disconnected"
    db_connected = False
    db_error = str(exc)

# =========================================================
# HELPER FUNCTIONS
# =========================================================

def safe_list(value):
    """Return a clean list of skills."""
    if isinstance(value, list):
        return [str(x) for x in value if str(x).strip()]
    return []


def detect_resume_skills(resume_text):
    """Detect dataset skills inside resume text."""
    detected = []
    full_text = resume_text.lower()

    all_skills = sorted({
        skill
        for skills in df["skills"]
        for skill in safe_list(skills)
    })

    for skill in all_skills:
        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill.lower())
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, full_text):
            detected.append(skill)

    return detected


def show_career_cards(results, user_skills):
    """Display career recommendations."""

    for _, row in results.head(10).iterrows():

        with st.container(border=True):

            left, right = st.columns([4, 1])

            with left:
                st.markdown(f"### 💼 {row['job_title']}")

                st.caption(f"Education: {row['course']}")

                required = safe_list(row["skills"])

                st.write("**Required skills**")
                st.write(", ".join(required))

                missing = skill_gap(user_skills, required)

                if missing:
                    st.write("**Skills to improve**")
                    st.write(", ".join(missing))
                else:
                    st.success("You cover all listed skills.")

            with right:
                st.metric(
                    "Match score",
                    f"{row['match']:.0f}%"
                )


def save_student_profile(name, skills, course):

    if not db_connected:
        st.error("Database is currently unavailable.")
        return

    try:
        save_profile(name, skills, course)
        st.success("Your profile was saved successfully!")

    except Exception as exc:
        st.error(f"Profile could not be saved: {exc}")


# =========================================================
# SESSION STATE
# =========================================================

if "career_results" not in st.session_state:
    st.session_state.career_results = None

if "resume_results" not in st.session_state:
    st.session_state.resume_results = None


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================
pages = [
    "Dashboard",
    "Career Finder",
    "Resume Analyzer",
    "Skill Gap Analyzer",
    "Learning Roadmap",
    "Career Insights",
    "Profiles",
    "About"
]

default_page = st.session_state.pop("selected_page", "Dashboard")

with st.sidebar:

    st.markdown("## 🧭 CareerCompass")
    st.caption("AI Career Guidance Platform")
    st.divider()

    page = st.radio(
        "MAIN MENU",
        pages,
        index=pages.index(default_page) if default_page in pages else 0,
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### System Status")
    st.caption(f"📊 Career records: {len(df)}")

    if db_connected:
        st.success(f"Database: {db_status}")
    else:
        st.error("Database: Disconnected")
        with st.expander("View database error"):
            st.code(db_error)

    st.divider()

    st.caption("Built with Python | Streamlit | NLP | MySQL")
# =========================================================
# 1. DASHBOARD
# =========================================================

if page == "Dashboard":

    st.markdown("## 👋 Welcome to CareerCompass")

    st.write(
        "Discover career opportunities, identify skill gaps "
        "and create a roadmap towards your professional goals."
    )

    total_careers = len(df)
    total_jobs = df["job_title"].nunique()
    total_courses = df["course"].nunique()

    all_skills = [
        skill
        for skills in df["skills"]
        for skill in safe_list(skills)
    ]

    total_skills = len(set(all_skills))

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Career Records", total_careers)
    c2.metric("Job Roles", total_jobs)
    c3.metric("Education Paths", total_courses)
    c4.metric("Unique Skills", total_skills)

    st.divider()

    st.markdown("### 🚀 Explore your career")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):
            st.markdown("### 🎯 Career Finder")
            st.write(
                "Discover career roles based on your education, "
                "interests and technical skills."
            )

            if st.button("Explore careers", key="dash_career"):
                st.session_state.selected_page = "Career Finder"
                st.rerun()

        with st.container(border=True):
            st.markdown("### 📄 Resume Analyzer")
            st.write(
                "Extract skills from your resume and discover "
                "career opportunities."
            )

            if st.button("Analyze resume", key="dash_resume"):
                st.session_state.selected_page = "Resume Analyzer"
                st.rerun()

    with col2:

        with st.container(border=True):
            st.markdown("### 📈 Skill Gap Analyzer")
            st.write(
                "Compare your current skills with the requirements "
                "of your target career."
            )

            if st.button("Analyze skills", key="dash_gap"):
                st.session_state.selected_page = "Skill Gap Analyzer"
                st.rerun()

        with st.container(border=True):
            st.markdown("### 🗺️ Learning Roadmap")
            st.write(
                "Build a structured learning plan to improve "
                "your professional skills."
            )

            if st.button("View roadmap", key="dash_roadmap"):
                st.session_state.selected_page = "Learning Roadmap"
                st.rerun()

    st.divider()

    st.markdown("### 🔥 Most demanded skills in dataset")

    skill_counts = Counter(all_skills)

    top_skills = pd.DataFrame(
        skill_counts.most_common(10),
        columns=["Skill", "Records"]
    )

    if not top_skills.empty:

        fig = px.bar(
            top_skills,
            x="Records",
            y="Skill",
            orientation="h",
            title="Top 10 skills",
            template="plotly_dark",
        )

        fig.update_layout(
            yaxis={"categoryorder": "total ascending"},
            height=400,
        )

        st.plotly_chart(fig, use_container_width=True)


# =========================================================
# 2. CAREER FINDER
# =========================================================

elif page == "Career Finder":

    st.markdown("## 🎯 Find your ideal career")

    st.write(
        "Enter your profile details to discover suitable career paths."
    )

    with st.form("career_form"):

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input("Full name")

            course_options = (
                ["Any"]
                + sorted(
                    df["course"].dropna().astype(str).unique().tolist()
                )
            )

            course = st.selectbox(
                "Education / Course",
                course_options
            )

        with col2:

            interest_text = st.text_input(
                "Career interests",
                placeholder="AI, Data Science, Web Development"
            )

            proficiency = st.selectbox(
                "Current proficiency",
                ["Beginner", "Intermediate", "Advanced"]
            )

        skills_text = st.text_area(
            "Your technical skills",
            placeholder="Python, SQL, Pandas, Machine Learning"
        )

        submitted = st.form_submit_button(
            "🔍 Find Matching Careers",
            type="primary",
            use_container_width=True
        )

    if submitted:

        skills = parse_skills(skills_text)
        interests = parse_skills(interest_text)

        if not skills and not interests and course == "Any":
            st.warning(
                "Please enter at least one skill, interest "
                "or education course."
            )

        else:

            try:

                results = recommend_careers(
                    df,
                    skills,
                    interests,
                    course if course != "Any" else None
                )

                st.session_state.career_results = {
                    "results": results,
                    "skills": skills,
                    "name": name,
                    "course": course,
                    "proficiency": proficiency,
                }

            except Exception as exc:
                st.error(f"Career recommendation failed: {exc}")

    saved_result = st.session_state.career_results

    if saved_result is not None:

        results = saved_result["results"]
        skills = saved_result["skills"]

        if results.empty:
            st.info("No close matches found. Try adding more skills.")

        else:

            st.success("Career recommendations generated!")

            st.markdown("### Your career matches")

            show_career_cards(results, skills)

            st.divider()

            st.markdown("### 💾 Save your profile")

            if st.button(
                "Save profile",
                type="primary",
                key="save_career_profile"
            ):

                if not saved_result["name"].strip():
                    st.warning("Please enter your name to save your profile.")

                else:

                    save_student_profile(
                        saved_result["name"],
                        skills,
                        (
                            saved_result["course"]
                            if saved_result["course"] != "Any"
                            else ""
                        )
                    )


# =========================================================
# 3. RESUME ANALYZER
# =========================================================

elif page == "Resume Analyzer":

    st.markdown("## 📄 AI Resume Analyzer")

    st.write(
        "Upload your PDF resume to identify technical skills "
        "and discover matching career opportunities."
    )

    uploaded = st.file_uploader(
        "Upload your resume",
        type=["pdf"]
    )

    if uploaded:

        if st.button("Analyze My Resume", type="primary"):

            try:

                resume_text = extract_resume_text(
                    uploaded.getvalue()
                )

                if not resume_text.strip():

                    st.warning(
                        "No selectable text found. "
                        "Scanned PDFs may require OCR."
                    )

                else:

                    detected = detect_resume_skills(resume_text)

                    st.session_state.resume_results = {
                        "skills": detected,
                        "text": resume_text,
                    }

            except Exception as exc:
                st.error(f"Resume analysis failed: {exc}")

    resume_data = st.session_state.resume_results

    if resume_data is not None:

        detected = resume_data["skills"]

        st.divider()

        st.markdown("### 📊 Resume Analysis Results")

        c1, c2 = st.columns(2)

        c1.metric("Skills Detected", len(detected))

        c2.metric(
            "Resume Characters",
            len(resume_data["text"])
        )

        if detected:

            st.success("Technical skills detected successfully!")

            st.write(", ".join(detected))

            st.markdown("### 🎯 Recommended Careers")

            try:

                matches = recommend_careers(
                    df,
                    detected,
                    []
                )

                if not matches.empty:

                    st.dataframe(
                        matches[["job_title", "course", "match"]]
                        .head(10),
                        use_container_width=True,
                        hide_index=True
                    )

            except Exception as exc:
                st.error(f"Career matching failed: {exc}")

        else:

            st.warning(
                "No exact skills were detected. "
                "Try adding your skills manually."
            )

        with st.expander("View extracted resume text"):
            st.text_area(
                "Resume preview",
                resume_data["text"][:5000],
                height=200,
                disabled=True
            )


# =========================================================
# 4. SKILL GAP ANALYZER
# =========================================================

elif page == "Skill Gap Analyzer":

    st.markdown("## 📈 Skill Gap Analysis")

    st.write(
        "Compare your current skills with a selected career "
        "and understand what you need to learn."
    )

    jobs = sorted(
        df["job_title"].dropna().unique().tolist()
    )

    target = st.selectbox(
        "Select your target career",
        jobs
    )

    user_skills_text = st.text_area(
        "Enter your existing skills",
        placeholder="Python, SQL, Excel, Pandas"
    )

    if st.button("Analyze Skill Gap", type="primary"):

        current = parse_skills(user_skills_text)

        row = df[df["job_title"] == target].iloc[0]

        required = safe_list(row["skills"])

        missing = skill_gap(current, required)

        match = (
            100 * (len(required) - len(missing))
            / max(len(required), 1)
        )

        st.session_state.gap_results = {
            "target": target,
            "current": current,
            "required": required,
            "missing": missing,
            "match": match,
        }

    gap_data = st.session_state.get("gap_results")

    if gap_data:

        st.divider()

        st.markdown(f"### Results for {gap_data['target']}")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Skill Coverage",
            f"{gap_data['match']:.0f}%"
        )

        c2.metric(
            "Required Skills",
            len(gap_data["required"])
        )

        c3.metric(
            "Skills to Learn",
            len(gap_data["missing"])
        )

        st.progress(int(gap_data["match"]))

        st.markdown("### Skill comparison")

        col1, col2 = st.columns(2)

        with col1:
            st.success("Skills you have")
            st.write(
                ", ".join(gap_data["current"])
                if gap_data["current"]
                else "No skills entered"
            )

        with col2:
            st.warning("Skills you need")
            st.write(
                ", ".join(gap_data["missing"])
                if gap_data["missing"]
                else "No missing skills"
            )


# =========================================================
# 5. LEARNING ROADMAP
# =========================================================

elif page == "Learning Roadmap":

    st.markdown("## 🗺️ Personalized Learning Roadmap")

    st.write(
        "Create a learning sequence based on your target career "
        "and current skill level."
    )

    jobs = sorted(
        df["job_title"].dropna().unique().tolist()
    )

    target = st.selectbox(
        "Choose your target career",
        jobs,
        key="roadmap_target"
    )

    skills_text = st.text_area(
        "Enter the skills you already know",
        placeholder="Python, SQL, Excel"
    )

    if st.button("Generate Learning Roadmap", type="primary"):

        current = parse_skills(skills_text)

        row = df[df["job_title"] == target].iloc[0]

        missing = skill_gap(
            current,
            safe_list(row["skills"])
        )

        roadmap = build_roadmap(missing)

        st.session_state.roadmap_results = {
            "target": target,
            "roadmap": roadmap,
        }

    roadmap_data = st.session_state.get("roadmap_results")

    if roadmap_data:

        st.divider()

        st.markdown(
            f"### Your roadmap for {roadmap_data['target']}"
        )

        roadmap = roadmap_data["roadmap"]

        if roadmap:

            for index, item in enumerate(roadmap, 1):

                with st.container(border=True):

                    st.markdown(
                        f"### Step {index}: {item['skill']}"
                    )

                    st.write(item["suggestion"])

        else:

            st.success(
                "You already cover all the skills listed "
                "for this career!"
            )


# =========================================================
# 6. CAREER INSIGHTS
# =========================================================

elif page == "Career Insights":

    st.markdown("## 📊 Career Research & Insights")

    all_skills = [
        skill
        for skills in df["skills"]
        for skill in safe_list(skills)
    ]

    skill_counts = Counter(all_skills)

    c1, c2, c3 = st.columns(3)

    c1.metric("Career Records", len(df))
    c2.metric("Unique Job Roles", df["job_title"].nunique())
    c3.metric("Unique Skills", len(set(all_skills)))

    st.divider()

    top_skills = pd.DataFrame(
        skill_counts.most_common(15),
        columns=["Skill", "Records"]
    )

    job_counts = (
        df["course"]
        .value_counts()
        .reset_index()
    )

    job_counts.columns = ["Course", "Career Records"]

    left, right = st.columns(2)

    with left:

        st.markdown("### 🔥 Most Popular Skills")

        fig = px.bar(
            top_skills,
            x="Records",
            y="Skill",
            orientation="h",
            template="plotly_dark"
        )

        fig.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.markdown("### 🎓 Careers by Education")

        fig = px.pie(
            job_counts,
            names="Course",
            values="Career Records",
            hole=0.45,
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.markdown("### Browse Career Dataset")

    search = st.text_input(
        "Search career or course"
    )

    filtered = df.copy()

    if search:

        filtered = filtered[
            filtered["job_title"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
            |
            filtered["course"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.dataframe(
        filtered[["course", "job_title", "skill_required"]],
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# 7. PROFILES
# =========================================================


elif page == "Profiles":

    st.markdown("## 🔐 Protected Student Profiles")

    if "profiles_authenticated" not in st.session_state:
        st.session_state.profiles_authenticated = False

    if not st.session_state.profiles_authenticated:

        st.info("Admin authentication required to view student profiles.")

        password = st.text_input(
            "Enter Admin Password",
            type="password",
            key="admin_password_input"
        )

        if st.button("Unlock Profiles", type="primary"):

            admin_password = os.getenv(
                "CAREERCOMPASS_ADMIN_PASSWORD"
            )

            if admin_password and password == admin_password:
                st.session_state.profiles_authenticated = True
                st.rerun()
            else:
                st.error("Incorrect password. Access denied.")

    else:

        st.success("Admin access granted!")

        if st.button("🔒 Lock Profiles"):
            st.session_state.profiles_authenticated = False
            st.rerun()

        if not db_connected:
            st.error("MySQL database is unavailable.")

        else:
            try:
                profiles = load_profiles()

                if profiles:

                    profile_df = pd.DataFrame(
                        [dict(profile) for profile in profiles]
                    )

                    st.metric(
                        "Total Saved Profiles",
                        len(profile_df)
                    )

                    st.dataframe(
                        profile_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    csv = profile_df.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        "Download Profile Records",
                        data=csv,
                        file_name="careercompass_profiles.csv",
                        mime="text/csv"
                    )

                else:
                    st.info("No saved student profiles found.")

            except Exception as exc:
                st.error(f"Unable to retrieve profiles: {exc}")



# =========================================================
# 8. ABOUT
# =========================================================

else:

    st.markdown("## 🧭 About CareerCompass AI")

    st.markdown("""
    CareerCompass AI is an intelligent career guidance and
    skill-gap analysis platform designed to help students
    explore career opportunities and plan their professional growth.

    ### Core Technologies

    - **Python:** Application logic and data processing
    - **Streamlit:** Interactive web application
    - **NLP:** Skill extraction and text processing
    - **Pandas:** Dataset analysis
    - **Plotly:** Interactive data visualization
    - **MySQL:** Student profile persistence
    - **SQLAlchemy:** Database connectivity

    ### Key Features

    1. Career recommendations based on skills and interests.
    2. Resume analysis and skill detection.
    3. Career-specific skill-gap analysis.
    4. Personalized learning roadmaps.
    5. Career research and analytics.
    6. MySQL-based student profile management.

    ### Important Disclaimer

    Career match scores are similarity indicators based on
    the available career dataset. They are not probabilities
    of employment or guaranteed hiring outcomes.
    """)

    st.divider()

    


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#94a3b8; padding:10px;">
        🧭 <b>CareerCompass AI</b><br>
        Discover Your Potential. Navigate Your Future.<br>
        Built with Python, NLP, Streamlit and MySQL.
    </div>
    """,
    unsafe_allow_html=True
)
