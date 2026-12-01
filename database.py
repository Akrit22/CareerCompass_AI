import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL:
    if DATABASE_URL.startswith("mysql://"):
        DATABASE_URL = DATABASE_URL.replace(
            "mysql://", "mysql+pymysql://", 1
        )
    engine = create_engine(
        DATABASE_URL, pool_pre_ping=True, future=True
    )
else:
    engine = create_engine(
        URL.create(
            drivername="mysql+pymysql",
            username="root",
            password=os.getenv("MYSQL_PASSWORD"),
            host="127.0.0.1",
            port=3306,
            database="careercompass"
        ),
        pool_pre_ping=True,
        future=True
    )

def init_db():
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INTEGER PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(150) NOT NULL,
                skills TEXT,
                course VARCHAR(150),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """ if engine.dialect.name == "mysql" else """
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                skills TEXT,
                course TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))

def save_profile(name, skills, course):
    with engine.begin() as conn:
        conn.execute(
            text("""
                INSERT INTO student_profiles
                (name, skills, course)
                VALUES (:name, :skills, :course)
            """),
            {
                "name": name,
                "skills": ", ".join(skills),
                "course": course
            }
        )

def load_profiles():
    with engine.connect() as conn:
        return conn.execute(
            text("SELECT * FROM student_profiles ORDER BY created_at DESC")
        ).mappings().all()

def get_database_status():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))

    return f"Connected ({engine.dialect.name})"
