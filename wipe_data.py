import sqlite3

# Apni database file ka naam yahan likho (jaise 'voting.db' ya 'app.db')
db_name = 'database.db'

conn = sqlite3.connect(db_name)
cursor = conn.cursor()

# SLEDGEHAMMER: Yeh command saare users aur unke faces delete kar degi
cursor.execute("DELETE FROM users")
conn.commit()
conn.close()

print("✅ SYSTEM RESET: All facial data and dummy IDs have been permanently wiped!")