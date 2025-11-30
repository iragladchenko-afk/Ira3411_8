import sqlite3

connection = sqlite3.connect(database="Homework.sl3", timeout=5)

cursor = connection.cursor()

cursor.execute("CREATE TABLE weather(date TEXT,temp integer)")

connection.close()