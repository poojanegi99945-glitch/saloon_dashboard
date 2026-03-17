import mysql.connector

try:
    # Establish connection
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="saloon_database",
        port=3306                      
    )

    if conn.is_connected():
        print("Connected to the database")
    else:
        print("Failed to connect to the database")

except mysql.connector.Error as err:
    print(f"Error: {err}")

finally:
    # Close connection safely
    if 'conn' in locals() and conn.is_connected():
        conn.close()
        print("Connection closed")
