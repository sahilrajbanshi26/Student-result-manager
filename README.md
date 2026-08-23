# 🎓 Student Result System

A full-stack web application built with **Flask** (backend) + **SQLite** (database) + **HTML/JS** (frontend).

---

## 📁 Project Structure

```
student_app/
├── app.py               ← Flask backend + REST API
├── requirements.txt     ← Dependencies
├── students.db          ← SQLite database (auto-created on first run)
└── templates/
    └── index.html       ← Frontend UI
```

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the server
```bash
python app.py
```

### 3. Open in browser
```
http://localhost:5000
```

---

## 🔌 API Endpoints

| Method | URL                          | Description              |
|--------|------------------------------|--------------------------|
| GET    | `/api/students`              | Get all students         |
| POST   | `/api/students`              | Add or update a student  |
| GET    | `/api/students/<name>/result`| Get pass/fail result     |
| DELETE | `/api/students/<name>`       | Delete a student         |

### Example — Add a student
```bash
curl -X POST http://localhost:5000/api/students \
  -H "Content-Type: application/json" \
  -d '{"name": "Rahul", "marks": 78}'
```

---

## ✅ Features

- Add students and marks (duplicates auto-update)
- View all students in a searchable table
- Pass / Fail result with grade (A+ to F)
- Delete students
- Live stats: Total, Passed, Failed, Average marks
- Pass threshold: **40 marks**
