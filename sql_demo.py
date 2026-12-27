import sqlite3

db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE users(name TEXT,password TEXT)")
db.execute("INSERT INTO users VALUES('madhuka','secret123')")

name=input("Username : ")
pw=input("Password : ")

#query = "SELECT * FROM users WHERE name = '" + name + "' AND password = '" + pw + "'"
#print("Query : ",query)

#result = db.execute(query).fetchall()
result = db.execute("SELECT * FROM users WHERE name=? AND password=?",(name,pw)).fetchall()
print("Result : ",result)