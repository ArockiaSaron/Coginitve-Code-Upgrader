# 🚀 Cognitive Code Upgrader

An AI-powered platform for analyzing, modernizing, and upgrading codebases.

---

## 🔥 Features

- 📊 Code analysis (complexity, risk, tech debt)
- 🤖 AI-based code modernization
- 📦 Download upgraded code as ZIP (full project structure)
- 📄 Export detailed reports as PDF
- 🔄 Background job processing (async execution)

---

## 🏗️ Project Structure

```
Cognitive Code Upgrader/
│
├── backend/   # FastAPI backend
├── frontend/  # Frontend application
├── images/    # Screenshots (optional)
├── README.md
└── .gitignore
```

---

## ⚙️ Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
```

---

## 🌐 Frontend Setup

```bash
cd frontend

npm install
npm start
```

---

## 📥 Important API Endpoints

| Endpoint | Description |
|----------|------------|
| `/analysis` | Run code analysis |
| `/upgrade` | Run code upgrade |
| `/export/download-upgraded-code/{run_id}` | Download upgraded code (ZIP) |
| `/pdf/download?project_id=&analysis_id=&run_id=` | Download full report as PDF |

---

## 🧠 Tech Stack

- ⚡ FastAPI
- 🗄️ SQLAlchemy
- 🎨 Frontend (React or your framework)
- 📄 ReportLab (PDF generation)
- 🤖 AI Integration

---

## 📸 Screenshots

### Landing Page
![Landing](images/landing.png)

### Dashboard
![Dashboard](images/dashboard.png)

### Analysis
![Analysis](images/analysis.png)

### Upgrade
![Upgrade](images/upgrade.png)

### Report
![Report](images/report.png)

---

## 📌 Future Improvements

- 🎨 UI enhancements
- 📊 Advanced PDF formatting (tables, styling)
- ☁️ Cloud deployment (Docker / AWS / Render)
- 🔍 Code diff viewer

---

## 💡 About

This project was built as part of an MCA project to demonstrate:

- AI-powered code analysis
- Automated code modernization
- Full-stack system design

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
