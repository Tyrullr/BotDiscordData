import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "data", "discord_stats.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    conn = get_db_connection()
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
    print("Base de donnees initialisee et prete.")

def insert_message(user_id, username, channel_id, timestamp):
    conn = get_db_connection()
    
    conn.execute("INSERT OR IGNORE INTO members (user_id, username) VALUES (?, ?)", (str(user_id), username))
    conn.execute("UPDATE members SET username = ? WHERE user_id = ?", (username, str(user_id)))
    
    conn.execute(
        "INSERT INTO messages (user_id, channel_id, timestamp) VALUES (?, ?, ?)",
        (str(user_id), str(channel_id), timestamp)
    )
    conn.commit()
    conn.close()

def record_voice_join(user_id, channel_id, join_time):
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO voice_sessions (user_id, channel_id, join_time, leave_time) VALUES (?, ?, ?, NULL)",
        (str(user_id), str(channel_id), join_time)
    )
    conn.commit()
    conn.close()

def record_voice_leave(user_id, channel_id, leave_time):
    conn = get_db_connection()
    conn.execute(
        """UPDATE voice_sessions 
           SET leave_time = ? 
           WHERE user_id = ? AND channel_id = ? AND leave_time IS NULL""",
        (leave_time, str(user_id), str(channel_id))
    )
    conn.commit()
    conn.close()

def insert_new_member(user_id, join_time):
    conn = get_db_connection()
    conn.execute(
        "INSERT OR IGNORE INTO members (user_id, join_date) VALUES (?, ?)",
        (str(user_id), join_time)
    )
    conn.commit()
    conn.close()