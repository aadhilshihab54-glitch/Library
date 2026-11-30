from mysql.connector import Error
from database.db_connection import connect_db


def return_book():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor(dictionary=True)

    try:
        print("\n========== RETURN BOOK ==========")

        issue_id = int(input("Enter Issue ID: "))

        cursor.execute(
            """
            SELECT * FROM issue_records
            WHERE issue_id = %s AND status = 'ISSUED'
            FOR UPDATE
            """,
            (issue_id,)
        )

        record = cursor.fetchone()

        if not record:
            print("Invalid Issue ID or book already returned!")
            return

        # Update issue record
        cursor.execute(
            """
            UPDATE issue_records
            SET status = 'RETURNED',
                return_date = CURDATE()
            WHERE issue_id = %s
            """,
            (issue_id,)
        )

        # Increase available quantity
        cursor.execute(
            """
            UPDATE books
            SET available_quantity = available_quantity + 1
            WHERE book_id = %s
            """,
            (record["book_id"],)
        )

        conn.commit()

        print("\nBook Returned Successfully!")
        print("Issue ID:", issue_id)
        print("Return Date: Today")

    except ValueError:
        conn.rollback()
        print("Enter a valid Issue ID!")

    except Error as e:
        conn.rollback()
        print("Return Error:", e)

    finally:
        cursor.close()
        conn.close()


def return_menu():
    return_book()


if __name__ == "__main__":
    return_menu()