import bcrypt
import mysql.connector

conn = mysql.connector.connect(
    host = '127.0.0.1',
    port = 3306,
    user = 'root',
    database = 'bankdb'
)
cursor = conn.cursor()

cursor.execute("SELECT id, password FROM users")
rows = cursor.fetchall()

for user_id, plain_password in rows:
    hashed = bcrypt.hashpw(plain_password.encode(), bcrypt.gensalt())
    cursor.execute("UPDATE users SET password = %s WHERE id = %s", (hashed, user_id))

conn.commit()
cursor.close()
conn.close()
print("All passwords hashed successfully.")
