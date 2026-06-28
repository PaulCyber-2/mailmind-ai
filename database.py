import sqlite3

DB_NAME = "mail_assistant.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_summaries (
            email_id TEXT PRIMARY KEY,
            sender TEXT,
            subject TEXT,
            summary TEXT,
            priority TEXT,
            action TEXT
        )
    """)

    conn.commit()
    conn.close()


def get_cached_summary(email_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT summary, priority, action FROM email_summaries WHERE email_id = ?",
        (email_id,)
    )

    result = cursor.fetchone()
    conn.close()

    return result


def save_summary(email_id, sender, subject, summary, priority, action):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO email_summaries
        (email_id, sender, subject, summary, priority, action)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (email_id, sender, subject, summary, priority, action))

    conn.commit()
    conn.close()