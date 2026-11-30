from mysql.connector import Error
from database.db_connection import connect_db


# 1. ALL BOOKS REPORT

def books_report():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM books ORDER BY book_id"
        )

        books = cursor.fetchall()

        print("\n========== BOOKS REPORT ==========")

        if not books:
            print("No books available.")
            return

        for book in books:
            print("--------------------------------")
            print("ID:", book["book_id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Category:", book["category"])
            print("Total:", book["total_quantity"])
            print("Available:", book["available_quantity"])

    except Error as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


# 2. MEMBERS REPORT

def members_report():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM members ORDER BY member_id"
        )

        members = cursor.fetchall()

        print("\n========== MEMBERS REPORT ==========")

        if not members:
            print("No members found.")
            return

        for member in members:
            print("--------------------------------")
            print("ID:", member["member_id"])
            print("Name:", member["full_name"])
            print("Email:", member["email"])
            print("Phone:", member["phone"])
            print("Join Date:", member["join_date"])

    except Error as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


# 3. CURRENTLY ISSUED BOOKS REPORT

def issued_books_report():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor(dictionary=True)

    try:
        query = """
        SELECT
            ir.issue_id,
            b.title,
            m.full_name,
            ir.issue_date,
            ir.due_date,
            ir.status
        FROM issue_records ir
        JOIN books b
            ON ir.book_id = b.book_id
        JOIN members m
            ON ir.member_id = m.member_id
        WHERE ir.status = 'ISSUED'
        ORDER BY ir.due_date
        """

        cursor.execute(query)

        records = cursor.fetchall()

        print("\n========== CURRENTLY ISSUED BOOKS ==========")

        if not records:
            print("No books are currently issued.")
            return

        for record in records:
            print("--------------------------------")
            print("Issue ID:", record["issue_id"])
            print("Book:", record["title"])
            print("Member:", record["full_name"])
            print("Issue Date:", record["issue_date"])
            print("Due Date:", record["due_date"])
            print("Status:", record["status"])

    except Error as e:
        print("Report Error:", e)

    finally:
        cursor.close()
        conn.close()


# 4. REPORT MENU

def reports_menu():

    while True:
        print("\n========== REPORTS ==========")
        print("1. All Books Report")
        print("2. All Members Report")
        print("3. Currently Issued Books")
        print("4. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            books_report()
        elif choice == "2":
            members_report()
        elif choice == "3":
            issued_books_report()
        elif choice == "4":
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    reports_menu()