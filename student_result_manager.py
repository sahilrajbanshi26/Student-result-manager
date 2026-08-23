from flask import Flask, request, jsonify, render_template
import sqlite3
import os

app = Flask(__name__)
DB_PATH = "students.db"

# ── Database setup ──────────────────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                name    TEXT    NOT NULL UNIQUE,
                marks   INTEGER NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

# ── Frontend ─────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

# ── API Routes ────────────────────────────────────────────────────────────────

@app.route("/api/students", methods=["GET"])
def get_students():
    """Return all students."""
    with get_db() as conn:
        rows = conn.execute(
            "SELECT name, marks FROM students ORDER BY name"
        ).fetchall()
    students = [{"name": r["name"], "marks": r["marks"]} for r in rows]
    return jsonify(students)


@app.route("/api/students", methods=["POST"])
def add_student():
    """Add or update a student."""
    data = request.get_json()
    name  = (data.get("name") or "").strip()
    marks = data.get("marks")

    if not name:
        return jsonify({"error": "Name is required."}), 400
    if marks is None or not str(marks).lstrip("-").isdigit():
        return jsonify({"error": "Marks must be a number."}), 400

    marks = int(marks)
    if marks < 0 or marks > 100:
        return jsonify({"error": "Marks must be between 0 and 100."}), 400

    with get_db() as conn:
        try:
            conn.execute(
                "INSERT INTO students (name, marks) VALUES (?, ?)", (name, marks)
            )
            conn.commit()
            return jsonify({"message": f"'{name}' added successfully.", "action": "added"}), 201
        except sqlite3.IntegrityError:
            # Name already exists — update instead
            conn.execute(
                "UPDATE students SET marks = ? WHERE name = ?", (marks, name)
            )
            conn.commit()
            return jsonify({"message": f"'{name}' marks updated to {marks}.", "action": "updated"})


@app.route("/api/students/<name>/result", methods=["GET"])
def get_result(name):
    """Return pass/fail result for a student."""
    with get_db() as conn:
        row = conn.execute(
            "SELECT name, marks FROM students WHERE name = ?", (name,)
        ).fetchone()

    if not row:
        return jsonify({"error": f"Student '{name}' not found."}), 404

    marks  = row["marks"]
    passed = marks >= 40
    grade  = get_grade(marks)
    return jsonify({
        "name":   row["name"],
        "marks":  marks,
        "passed": passed,
        "result": "Pass" if passed else "Fail",
        "grade":  grade,
    })


@app.route("/api/students/<name>", methods=["DELETE"])
def delete_student(name):
    """Delete a student by name."""
    with get_db() as conn:
        cur = conn.execute("DELETE FROM students WHERE name = ?", (name,))
        conn.commit()
    if cur.rowcount == 0:
        return jsonify({"error": f"Student '{name}' not found."}), 404
    return jsonify({"message": f"'{name}' deleted successfully."})


# ── Helpers ───────────────────────────────────────────────────────────────────

def get_grade(marks):
    if marks >= 90: return "A+"
    if marks >= 80: return "A"
    if marks >= 70: return "B"
    if marks >= 60: return "C"
    if marks >= 50: return "D"
    if marks >= 40: return "E"
    return "F"


# ── Run ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
