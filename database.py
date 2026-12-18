import sqlite3


def create_table():

    conn = sqlite3.connect("project.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            agent TEXT,
            question TEXT,
            score INTEGER
        )
    """)

    conn.commit()

    conn.close()


def save_score(agent, question, score):

    conn = sqlite3.connect("project.db")

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO scores (agent, question, score) VALUES (?, ?, ?)",
        (agent, question, score)
    )

    conn.commit()

    conn.close()


def get_scores():

    conn = sqlite3.connect("project.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM scores")

    data = cursor.fetchall()

    conn.close()

    return data