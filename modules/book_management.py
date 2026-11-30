import mysql.connector
from mysql.connector import Error, IntegrityError
from database.db_connection import connect_db


# ==========================================
# 1. ADD A NEW BOOK (CREATE)
# ==========================================

def add_book():

    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        print("\n========== ADD NEW BOOK ==========")

        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()
        category = input("Enter Category: ").strip()
        quantity = int(input("Enter Total Quantity: "))

        if not title or not author:
            print("Title and author are required!")
            return

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        query = """
        INSERT INTO books
        (title, author, category, total_quantity, available_quantity)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (title, author, category, quantity, quantity)

        cursor.execute(query, values)
        connection.commit()

        print("\nBook Added Successfully!")
        print("Book ID:", cursor.lastrowid)

    except ValueError:
        print("Please enter a valid number for quantity!")

    except Error as e:
        connection.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()


# ==========================================
# 2. VIEW ALL BOOKS (READ)
# ==========================================

def view_books():

    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:
        print("\n========== ALL BOOKS ==========")

        query = "SELECT * FROM books ORDER BY book_id"

        cursor.execute(query)

        books = cursor.fetchall()

        if not books:
            print("No books found!")
            return

        for book in books:
            print("--------------------------------")
            print("Book ID:", book["book_id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Category:", book["category"])
            print("Total Quantity:", book["total_quantity"])
            print("Available Quantity:", book["available_quantity"])

        print("--------------------------------")

    except Error as e:
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()


# ==========================================
# 3. UPDATE BOOK DETAILS (UPDATE)
# ==========================================

def update_book():

    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor(dictionary=True)

    try:
        print("\n========== UPDATE BOOK ==========")

        book_id = int(input("Enter Book ID to update: "))

        cursor.execute(
            "SELECT * FROM books WHERE book_id = %s",
            (book_id,)
        )

        book = cursor.fetchone()

        if not book:
            print("Book not found!")
            return

        print("\nLeave a field blank to keep its current value.")

        title = input(
            f"New Title [{book['title']}]: "
        ).strip()

        author = input(
            f"New Author [{book['author']}]: "
        ).strip()

        category = input(
            f"New Category [{book['category'] or ''}]: "
        ).strip()

        quantity_input = input(
            f"New Total Quantity [{book['total_quantity']}]: "
        ).strip()

        # Keep existing values when input is blank
        title = title if title else book["title"]
        author = author if author else book["author"]
        category = category if category else book["category"]

        if quantity_input:
            new_total = int(quantity_input)
        else:
            new_total = book["total_quantity"]

        if new_total < 0:
            print("Quantity cannot be negative!")
            return

        # Calculate how many copies are currently issued
        issued_quantity = (
            book["total_quantity"] - book["available_quantity"]
        )

        if new_total < issued_quantity:
            print(
                f"Cannot reduce quantity below {issued_quantity}. "
                "Those copies are currently issued."
            )
            return

        new_available = new_total - issued_quantity

        query = """
        UPDATE books
        SET title = %s,
            author = %s,
            category = %s,
            total_quantity = %s,
            available_quantity = %s
        WHERE book_id = %s
        """

        values = (
            title,
            author,
            category,
            new_total,
            new_available,
            book_id
        )

        cursor.execute(query, values)
        connection.commit()

        print("\nBook Updated Successfully!")

    except ValueError:
        print("Please enter valid numeric values!")

    except Error as e:
        connection.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()


# ==========================================
# 4. DELETE A BOOK (DELETE)
# ==========================================

def delete_book():

    connection = connect_db()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        print("\n========== DELETE BOOK ==========")

        book_id = int(input("Enter Book ID to delete: "))

        cursor.execute(
            "SELECT title FROM books WHERE book_id = %s",
            (book_id,)
        )

        book = cursor.fetchone()

        if not book:
            print("Book not found!")
            return

        print("Book:", book[0])

        confirm = input(
            "Are you sure you want to delete this book? (y/n): "
        ).strip().lower()

        if confirm != "y":
            print("Deletion cancelled.")
            return

        cursor.execute(
            "DELETE FROM books WHERE book_id = %s",
            (book_id,)
        )

        connection.commit()

        print("Book Deleted Successfully!")

    except ValueError:
        print("Please enter a valid Book ID!")

    except IntegrityError:
        connection.rollback()
        print(
            "Cannot delete this book because it has "
            "existing issue records."
        )

    except Error as e:
        connection.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()


# ==========================================
# 5. BOOK MANAGEMENT MENU
# ==========================================

def book_menu():

    while True:

        print("\n================================")
        print("       BOOK MANAGEMENT")
        print("================================")

        print("1. Add New Book")
        print("2. View All Books")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            update_book()

        elif choice == "4":
            delete_book()

        elif choice == "5":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice! Please try again.")


# Run Book Management independently for testing
if __name__ == "__main__":
    book_menu()