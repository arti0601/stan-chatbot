import sqlite3

def init_db():
    conn = sqlite3.connect("memory.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_memory (
        user_id TEXT PRIMARY KEY,
        name TEXT,
        preferences TEXT
    )
    """)

    conn.commit()
    conn.close()


def get_memory(user_id):
    conn = sqlite3.connect("memory.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name, preferences FROM user_memory WHERE user_id = ?",
        (user_id,)
    )

    row = cursor.fetchone()
    conn.close()

    if row:
        return {"name": row[0], "preferences": row[1]}
    return {"name": None, "preferences": None}


def save_memory(user_id, name=None, preferences=None):
    conn = sqlite3.connect("memory.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO user_memory (user_id, name, preferences)
    VALUES (?, ?, ?)
    ON CONFLICT(user_id) DO UPDATE SET
        name = COALESCE(?, name),
        preferences = COALESCE(?, preferences)
    """, (user_id, name, preferences, name, preferences))

    conn.commit()
    conn.close()
