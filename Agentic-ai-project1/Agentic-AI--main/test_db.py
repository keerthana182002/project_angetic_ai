import sqlite3
conn = sqlite3.connect('c:/Users/kulasekharreddy/Downloads/Agentic-AI--main/Agentic-AI--main/database/retail_banking.db')
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cursor.fetchall())
conn.close()

