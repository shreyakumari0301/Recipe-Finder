import sqlite3

conn = sqlite3.connect('data.db')
cursor = conn.cursor()

cursor.execute('SELECT COUNT(*) FROM recipes')
count = cursor.fetchone()[0]

print(f'Total rows in recipes table: {count}')

conn.close()

