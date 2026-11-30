from mysql.connector import Error
from database.db_connection import connect_db


def search_books():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor(dictionary=True)

    try:
        print("\n========== SEARCH BOOKS ==========")
        print("1. Search by Title")
        print("2. Search by Author")
        print("3. Search by Category")

        choice = input("Enter Choice: ")

        if choice == "1":
            column = "title"
        elif choice == "2":
            column = "author"
        elif choice == "3":
            column = "category"
        else:
            print("Invalid Choice!")
            return

        keyword = input("Enter Search Keyword: ").strip()

        if not keyword:
            print("Search keyword cannot be empty!")
            return

        query = f"""
        SELECT * FROM books
        WHERE {column} LIKE %s
        ORDER BY book_id
        """

        cursor.execute(query, ("%" + keyword + "%",))

        results = cursor.fetchall()

        if not results:
            print("No matching books found!")
            return

        print("\n========== SEARCH RESULTS ==========")

        for book in results:
            print("--------------------------------")
            print("Book ID:", book["book_id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Category:", book["category"])
            print("Total:", book["total_quantity"])
            print("Available:", book["available_quantity"])

    except Error as e:
        print("Search Error:", e)

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    search_books()