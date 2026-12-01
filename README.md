# CareerCompass AI — Career Guidance & Skill Gap Analyzer

A Streamlit major-project starter built from the supplied career research spreadsheet (304 rows, 4 columns).

## Features
- Career recommendations using TF-IDF + cosine similarity.
- PDF resume text extraction and keyword-based skill detection.
- Skill gap comparison for a selected career.
- Rule-based learning sequence for missing skills.
- Plotly career and skill analytics.
- Optional MySQL persistence; SQLite is used by default for local runs.

> Match scores are similarity scores, not hiring probabilities. The supplied research file does not include salary, company, location, or hiring outcomes, so the project does not fabricate those predictions.

## Run locally
Recommended: Python 3.11.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit.

## Configure MySQL
Create a database in your MySQL server, then set `DATABASE_URL`.

Linux/macOS:
```bash
export DATABASE_URL="mysql+pymysql://username:password@hostname:3306/database_name"
```

Windows PowerShell:
```powershell
$env:DATABASE_URL="mysql+pymysql://username:password@hostname:3306/database_name"
```

Then run the app. SQLAlchemy creates the `student_profiles` table automatically. Career research is loaded from `career_research_data.csv` at startup.

For hosted deployment, use a managed MySQL provider and add `DATABASE_URL` as a secret environment variable. Do not commit credentials to GitHub.

## Deploy on Render
1. Push this folder to a GitHub repository.
2. In Render, create a new **Web Service** from the repository.
3. Render can use `render.yaml`, or set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
4. Add `DATABASE_URL` in Render environment variables if using MySQL.
5. Deploy.

The app can also run on Streamlit Community Cloud. For Streamlit Cloud, add the repository, select `app.py`, and add `DATABASE_URL` under app secrets/environment configuration if MySQL is required. Without it, the app uses SQLite, but hosted local storage may not be persistent across restarts.

## Project structure
```
.
├── app.py
├── career_engine.py
├── database.py
├── career_research_data.csv
├── requirements.txt
├── render.yaml
└── README.md
```

## Current data fields
- `serial_no`
- `course`
- `job_title`
- `skill_required`

## Future work
- Add role-based admin login and editable career records.
- Add synonym-aware skill taxonomy (e.g. JS = JavaScript) and proficiency weighting.
- Add curated learning-resource links with source verification.
- Add tests, logging, and a production-grade database migration system.
- Add OCR for scanned resumes only if needed.

## Academic note
This project uses the provided spreadsheet as its research dataset. Validate spelling, duplicates, and skill naming before presenting analytical conclusions. Do not interpret a similarity score as a probability of employment.
