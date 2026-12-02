import sqlite3

# connect to a database file (created if it doesn't exist)
conn = sqlite3.connect("people.db")
cur = conn.cursor()

# make a table (like the CSV columns). Run-safe if it already exists.
cur.execute("CREATE TABLE IF NOT EXISTS people (name TEXT, city TEXT, age INTEGER)")

# clear old rows so re-running doesn't pile up duplicates
cur.execute("DELETE FROM people")

# add some rows
people = [("Giresh", "Hyderabad", 25), ("Sai", "Chennai", 30), ("Ravi", "Delhi", 28)]
cur.executemany("INSERT INTO people VALUES (?, ?, ?)", people)
conn.commit()   # save changes to the file

# THE QUESTION:
for row in cur.execute("SELECT name, city FROM people WHERE city = 'Delhi'"):
    print(row)

conn.close()