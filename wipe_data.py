import sqlite3


db_name = 'database.db'

conn = sqlite3.connect(db_name)
cursor = conn.cursor()


cursor.execute("DELETE FROM users")
conn.commit()
conn.close()

print("✅ SYSTEM RESET: All facial data and dummy IDs have been permanently wiped!")
