import sqlite3

# Connect to database (creates file automatically)
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Create questions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT NOT NULL,
    a TEXT NOT NULL,
    b TEXT NOT NULL,
    c TEXT NOT NULL,
    d TEXT NOT NULL,
    correct TEXT NOT NULL
)
""")

# Insert sample questions
questions = [
    ("What does HTML stand for?",
     "Hyper Text Markup Language",
     "High Text Machine Language",
     "Hyperlinks and Text Markup Language",
     "Home Tool Markup Language",
     "a"),

    ("Which language is used for styling web pages?",
     "HTML",
     "JQuery",
     "CSS",
     "XML",
     "c"),

    ("Which of the following is a Python framework?",
     "Django",
     "Laravel",
     "React",
     "Bootstrap",
     "a"),

    ("Which HTTP method is used to send data securely?",
     "GET",
     "POST",
     "FETCH",
     "SEND",
     "b"),

    ("Which database is used in this project?",
     "MySQL",
     "PostgreSQL",
     "MongoDB",
     "SQLite",
     "d")
]

cursor.executemany("""
INSERT INTO questions (question, a, b, c, d, correct)
VALUES (?, ?, ?, ?, ?, ?)
""", questions)

conn.commit()
conn.close()

print(" Database created successfully with questions!")
