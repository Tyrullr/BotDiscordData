CREATE TABLE IF NOT EXISTS members (
    user_id TEXT PRIMARY KEY,
    username TEXT,
    join_date TEXT
);

CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    channel_id TEXT,
    timestamp TEXT,
    FOREIGN KEY (user_id) REFERENCES members (user_id)
);

CREATE TABLE IF NOT EXISTS voice_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    channel_id TEXT,
    join_time TEXT,
    leave_time TEXT,
    FOREIGN KEY (user_id) REFERENCES members (user_id)
);