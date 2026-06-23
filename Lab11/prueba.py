import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
)

print("¡Conexión exitosa!")
print(mydb)