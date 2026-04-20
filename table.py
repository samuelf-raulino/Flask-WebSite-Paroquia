import sqlite3 

conn = sqlite3.connect("usuarios.db")
cursor = conn.cursor()

cursor.execute(""" 
ALTER TABLE Usuarios
ADD COLUMN  VARCHAR(30)
""")

conn.commit()

cursor.close()
conn.close()