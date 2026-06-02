import sqlite3
import os

DB_PATH = "database.db"

# Agar purani database file hai, toh use automatically delete karega
if os.path.exists(DB_PATH):
    try:
        os.remove(DB_PATH)
        print("Success: Purani database.db file ko delete kar diya gaya hai.")
    except Exception as e:
        print(f"Error: Purani file delete nahi ho payi (Shayad server running hai): {e}")

def init_enterprise_db():
    conn = sqlite3.connect(DB_PATH)
    
    # Nayi strict table design hamare advanced logic ke liye
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aadhaar TEXT UNIQUE NOT NULL,
            epic_no TEXT UNIQUE NOT NULL,
            phone_no TEXT UNIQUE NOT NULL,
            email TEXT,
            face_encoding TEXT NOT NULL, 
            voted INTEGER NOT NULL DEFAULT 0,
            party TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS settings (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            voting_active INTEGER NOT NULL DEFAULT 1,
            session_name TEXT
        );

        INSERT INTO settings (id, voting_active, session_name) 
        VALUES (1, 1, 'Initial_Demo_Session');
    """)
    conn.commit()
    conn.close()
    print("Success: Naya Enterprise Database (with Face Encoding & Phone Support) successfully ban gaya!")

if __name__ == "__main__":
    init_enterprise_db()