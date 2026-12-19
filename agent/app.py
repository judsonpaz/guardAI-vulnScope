import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (username TEXT, password TEXT)")
db.execute("INSERT INTO users VALUES ('admin', 'segredo123'), ('maria', 'abc')")

user = input("Usuario: ")
pwd = input("Senha: ")

query = f"SELECT * FROM users WHERE username = '{user}' AND password = '{pwd}'"
print("Query:", query)

print("Login OK!" if db.execute(query).fetchone() else "Login invalido.")

