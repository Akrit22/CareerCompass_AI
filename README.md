
# 🧭 CareerCompass AI

### AI-Powered Career Guidance & Skill Gap Analyzer

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-FF4B4B?logo=streamlit&logoColor=white)
![MySQL](https://img.shields.io/badge/Database-MySQL%20%7C%20TiDB-4479A1?logo=mysql&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![Status](https://img.shields.io/badge/Status-Live-success)

**CareerCompass AI** is an intelligent career guidance platform designed to help students explore suitable career paths, evaluate their technical skills, identify skill gaps, and plan their professional development.

Built using **Python, Streamlit, NLP, MySQL, and Machine Learning**, the platform provides career recommendations and personalized learning guidance through an interactive dashboard.

---

## 🚀 Live Application

[![Open CareerCompass AI](https://img.shields.io/badge/Launch-CareerCompass%20AI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://careercompassai-4tt25opsnkwpba5gz8xciy.streamlit.app/)

**Live Demo:** [Open CareerCompass AI](https://careercompassai-4tt25opsnkwpba5gz8xciy.streamlit.app/)

---

## ✨ Key Features

### 1. 📊 Interactive Dashboard
- Centralized overview of the platform.
- Easy navigation between different modules.
- User-friendly interface for career exploration.

### 2. 🎯 Career Finder
- Explore career opportunities based on skills and interests.
- Get AI-assisted career recommendations.
- View matching careers based on your profile.

### 3. 📄 Resume Analyzer
- Upload and analyze PDF resumes.
- Extract relevant information and skills from resumes.
- Use extracted information for career and skill analysis.

### 4. 🧠 Skill Gap Analyzer
- Identify skills required for selected career paths.
- Compare existing skills with career requirements.
- Highlight areas where additional learning may be needed.

### 5. 🗺️ Learning Roadmap
- Get structured learning guidance.
- Understand which skills to develop.
- Follow a learning path toward career goals.

### 6. 📈 Career Insights
- Explore career-related information.
- Analyze career trends and skill requirements.
- View interactive visualizations.

### 7. 👤 My Profiles
- Save and view student profiles.
- Store student information in the database.
- Access previously saved profiles.

### 8. ℹ️ About
- Learn about the project, its purpose, and its technology.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning utilities |
| NLP | Resume text processing and skill extraction |
| SQLAlchemy | Database connectivity and ORM toolkit |
| MySQL / TiDB Cloud | Student profile storage |
| PyMySQL | MySQL database connection |
| Plotly | Interactive charts and visualizations |
| PyMuPDF | PDF text extraction |
| OpenPyXL | Excel file handling |

---

## 🏗️ Project Structure

```text
CareerCompass_AI/
│
├── app.py
├── career_engine.py
├── database.py
│
├── career_research_data.csv
├── source_research.xlsx
│
├── requirements.txt
├── .gitignore
├── render.yaml
└── README.md
```

*Note: This is an illustrative structure showing the main project files. Additional files may exist in the repository.*

---

## ⚙️ Installation and Setup

Follow these steps to run CareerCompass AI locally.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd CareerCompass_AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your database configuration:

```env
MYSQL_PASSWORD=your_local_mysql_password
DATABASE_URL=your_database_connection_string
CAREERCOMPASS_ADMIN_PASSWORD=your_admin_password
```

Replace the placeholder values with your own credentials.

**Important:** Never upload your `.env` file or expose database credentials on GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🗄️ Database Configuration

CareerCompass AI uses a MySQL-compatible database for storing student profile information.

- **Local Development:** MySQL
- **Cloud Database:** TiDB Cloud
- **Database Connectivity:** SQLAlchemy and PyMySQL

The database supports student profile storage and retrieval.

---

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

The deployment workflow includes:

1. Hosting the source code on GitHub.
2. Connecting the GitHub repository to Streamlit Community Cloud.
3. Installing project dependencies through `requirements.txt`.
4. Configuring sensitive credentials through Streamlit Secrets.
5. Connecting the application to TiDB Cloud.

---

## 🔮 Future Enhancements

Planned improvements include:

- Advanced ATS Resume Analyzer
- Student Progress Tracker
- Explainable AI Career Recommendations
- AI-Based Interview Preparation
- Career Guidance Chatbot
- Downloadable Career Analysis Reports
- Student Login and Authentication System

---

## 🎯 Project Objectives

The main objectives of CareerCompass AI are:

- To simplify career exploration for students.
- To provide data-driven career recommendations.
- To identify technical skill gaps.
- To guide students through structured learning roadmaps.
- To make career planning more accessible through AI-assisted tools.

---

## 👨‍💻 Developer

**Akrit Pathania**

B.Tech – Computer Science and Engineering (Data Science)

**Project:** CareerCompass AI

---

## 🤝 Contributions

Suggestions, feedback, and contributions are welcome.

If you find this project useful, consider giving the repository a ⭐ on GitHub.

---

## 📜 License

This project is developed for educational and portfolio purposes.
