import mysql.connector

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",      # Replace with your MySQL root password
    database="etl_testing"
)

print("Connected to MySQL successfully!")

connection.close()
print("Connection closed.")