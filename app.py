from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3
import random

app = Flask(__name__)
app.secret_key = "exam_secret"

def get_db():
    return sqlite3.connect("database.db")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form["role"]
        username = request.form["username"]
        password = request.form["password"]

        if role == "admin" and username == "admin" and password == "admin":
            session["admin"] = True
            return redirect("/admin")

        if role == "student":
            session["student"] = username
            return redirect("/student")

    return render_template("login.html")

@app.route("/admin")
def admin():
    return render_template("admin_dashboard.html")

@app.route("/add_question", methods=["POST"])
def add_question():
    q = request.form["question"]
    a = request.form["a"]
    b = request.form["b"]
    c = request.form["c"]
    d = request.form["d"]
    correct = request.form["correct"]

    db = get_db()
    db.execute("INSERT INTO questions VALUES (NULL,?,?,?,?,?,?)",
               (q,a,b,c,d,correct))
    db.commit()
    return redirect("/admin")

@app.route("/student")
def student():
    return render_template("student_dashboard.html")

@app.route("/exam")
def exam():
    db = get_db()
    questions = db.execute("SELECT * FROM questions").fetchall()
    random.shuffle(questions)
    return render_template("exam.html", questions=questions[:5])

@app.route("/submit", methods=["POST"])
def submit():
    score = 0
    db = get_db()
    questions = db.execute("SELECT * FROM questions").fetchall()

    for q in questions:
        ans = request.form.get(str(q[0]))
        if ans == q[6]:
            score += 1

    return render_template("result.html", score=score)

if __name__ == "__main__":
    app.run(debug=True)
