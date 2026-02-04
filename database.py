import sqlite3

DB_NAME = "project.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS scores
                   (
                       id
                       INTEGER
                       PRIMARY
                       KEY
                       AUTOINCREMENT,
                       name
                       TEXT,
                       score
                       INTEGER
                   )
                   """)

    conn.commit()
    conn.close()


def save_score(name, score):
    if not name or name.strip() == "":
        print("Fehler: Name darf nicht leer sein.")
        return False

    try:
        score = int(score)
    except (ValueError, TypeError):
        print("Fehler: Score muss eine Zahl sein.")
        return False

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("INSERT INTO scores (name, score) VALUES (?, ?)", (name.strip(), score))

    conn.commit()
    conn.close()
    return True


def load_scores(limit=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    if limit:
        cursor.execute("SELECT name, score FROM scores ORDER BY score DESC LIMIT ?", (limit,))
    else:
        cursor.execute("SELECT name, score FROM scores ORDER BY score DESC")

    rows = cursor.fetchall()

    conn.close()
    return rows


def delete_score(name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM scores WHERE name = ?", (name,))
    conn.commit()
    conn.close()
