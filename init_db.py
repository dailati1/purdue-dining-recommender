import sqlite3

connection = sqlite3.connect("dining.db")
connection.execute("PRAGMA foreign_keys = ON")

schema = open("schema.sql").read()
connection.executescript(schema)

connection.commit()
connection.close()
