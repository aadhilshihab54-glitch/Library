import mysql.connector
from mysql.connector import Error


def connect_db():
    try:
        connection = mysql.connector.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="adhil@123",
            database="libraryy_db",
            connection_timeout=5,
            use_pure=True
        )

        if connection.is_connected():
            print("Library Database Connected Successfully!")
            return connection

    except Error as e:
        print("Database Connection Error:", e)

    return None


if __name__ == "__main__":

    print("Connecting to Library Database...")

    db = connect_db()

    if db:
        db.close()
        print("Database Connection Closed.")
    else:
        print("Connection Failed!")