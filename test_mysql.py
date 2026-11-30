import mysql.connector

print("Starting MySQL test...", flush=True)

try:
    print("Attempting connection...", flush=True)

    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="adhil@123",
        connection_timeout=5,
        use_pure=True
    )

    print("Connected to MySQL server!", flush=True)

    cursor = conn.cursor()
    cursor.execute("SELECT VERSION(), DATABASE()")

    print("Server information:", cursor.fetchone())

    cursor.close()
    conn.close()

    print("Connection closed successfully!")

except Exception as e:
    print("ERROR:", repr(e), flush=True)