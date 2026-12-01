import io
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import fitz

def normalize_skill(value):
    return re.sub(r"\s+", " ", str(value).strip().lower())

def parse_skills(text):
    if not text:
        return []
    return [s.strip() for s in re.split(r"[,;\n]", text) if s.strip()]

def load_career_data(path="career_research_data.csv"):
    df = pd.read_csv(path)
    required = {"course", "job_title", "skill_required"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")
    df = df.dropna(subset=["job_title", "skill_required"]).copy()
    df["course"] = df["course"].fillna("Not specified").astype(str)
    df["job_title"] = df["job_title"].astype(str)
    df["skill_required"] = df["skill_required"].astype(str)
    df["skills"] = df["skill_required"].apply(lambda x: [s.strip() for s in re.split(r"[,;]", x) if s.strip()])
    return df.reset_index(drop=True)

def recommend_careers(df, user_skills, interests=None, course=None):
    interests = interests or []
    query_parts = list(user_skills) + list(interests)
    if not query_parts and not course:
        return pd.DataFrame()
    corpus = (df["job_title"] + " " + df["course"] + " " + df["skill_required"]).tolist()
    query = " ".join(query_parts + ([course] if course else []))
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    matrix = vectorizer.fit_transform(corpus + [query])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
    result = df.copy()
    result["match"] = scores * 100
    if course:
        exact = result["course"].str.casefold() == course.casefold()
        result.loc[exact, "match"] = result.loc[exact, "match"] + 0.12
    return result.sort_values("match", ascending=False).drop_duplicates("job_title")

def skill_gap(user_skills, required_skills):
    have = {normalize_skill(s) for s in user_skills}
    return [s for s in required_skills if normalize_skill(s) not in have]

def extract_resume_text(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    return "\n".join(page.get_text("text") for page in doc)

def build_roadmap(missing_skills):
    return [
        {"skill": skill, "suggestion": f"Study the fundamentals of {skill}, practise with a small hands-on exercise, and add one portfolio example."}
        for skill in missing_skills
    ]
