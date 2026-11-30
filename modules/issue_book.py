from mysql.connector import Error
from database.db_connection import connect_db


def issue_book():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor(dictionary=True)

    try:
        print("\n========== ISSUE BOOK ==========")

        book_id = int(input("Enter Book ID: "))
        member_id = int(input("Enter Member ID: "))

        # Check book availability
        cursor.execute(
            "SELECT * FROM books WHERE book_id = %s FOR UPDATE",
            (book_id,)
        )

        book = cursor.fetchone()

        if not book:
            print("Book not found!")
            return

        if book["available_quantity"] <= 0:
            print("Sorry! This book is not available.")
            return

        # Check member
        cursor.execute(
            "SELECT * FROM members WHERE member_id = %s",
            (member_id,)
        )

        member = cursor.fetchone()

        if not member:
            print("Member not found!")
            return

        # Create issue record
        query = """
        INSERT INTO issue_records
        (book_id, member_id, issue_date, due_date, status)
        VALUES (%s, %s, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 14 DAY), 'ISSUED')
        """

        cursor.execute(query, (book_id, member_id))

        # Reduce available quantity
        cursor.execute(
            """
            UPDATE books
            SET available_quantity = available_quantity - 1
            WHERE book_id = %s
            """,
            (book_id,)
        )

        conn.commit()

        print("\nBook Issued Successfully!")
        print("Issue ID:", cursor.lastrowid)
        print("Book:", book["title"])
        print("Member:", member["full_name"])
        print("Due Date: 14 days from today")

    except ValueError:
        conn.rollback()
        print("Enter valid numeric IDs!")

    except Error as e:
        conn.rollback()
        print("Issue Error:", e)

    finally:
        cursor.close()
        conn.close()


def issue_menu():
    issue_book()


if __name__ == "__main__":
    issue_menu()