import sqlite3
conn=sqlite3.connect("example.db")
cursor=conn.cursor()
cursor.execute("""
CREATE TABLE if NOT EXISTS users (
id INTEGER PRIMARY KEY,
name TEXT NOT NULL
)
""")
conn.commit()
conn.close()




import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

users = [
    (1, "Anusha"),
    (2, "John"),
    (3, "Sarah"),
    (4, "David"),
    (5, "Emma"),
    (6, "James"),
    (7, "Sophia"),
    (8, "Daniel"),
    (9, "Olivia"),
    (10, "Michael")
]

cursor.executemany(
    "INSERT INTO users (id, name) VALUES (?, ?)", users
)

conn.commit()
conn.close()

print("Data inserted successfully!")



sql="SELECT * FROM users WHERE name='Anusha'"
cursor.execute(sql)
result=cursor.fetchall()


sql="SELECT * FROM users ORDER BY name ASC"
cursor.execute(sql)
result=cursor.fetchall()
    

