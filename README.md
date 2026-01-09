# Student Performance Predictor

A Machine Learning web application that predicts a student's **Performance Index** based on their study habits and past academic records. This project is containerized using **Docker** and built with a **FastAPI** backend.

## Features
- **Accurate Predictions:** Uses a Linear Regression model trained on student data.
- **FastAPI Backend:** High-performance, easy-to-use API.
- **Interactive UI:** Clean HTML/JS frontend for user input.
- **Dockerized:** Fully containerized for easy deployment anywhere.
- **Lightweight:** Optimized for speed and efficiency.

## 🛠️ Tech Stack
- **Language:** Python 3.12
- **Machine Learning:** Scikit-Learn, Pandas, NumPy
- **Backend Framework:** FastAPI, Uvicorn
- **Frontend:** HTML, JavaScript
- **Containerization:** Docker

---

## 📂 Project Structure
```text
StudentPerformanceApp/
├──NoetBook
|     └──student-academic-performance.ipynb
|
├──Save_Model
|   └── student_performance.pkl                 # Trained Machine Learning Model
├── main.py                   # FastAPI Backend Application
├── Dockerfile                # Docker Configuration
├── requirements.txt          # Python Dependencies
├── .gitignore                # Files to ignore (venv, etc.)
│
└── static/                   # Frontend Files
    ├── index.html            # User Interface
    └── script.js             # Logic & API Calls
