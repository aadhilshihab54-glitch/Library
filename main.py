from modules.book_management import book_menu
from modules.member_management import member_menu
from modules.issue_book import issue_book
from modules.return_book import return_book
from modules.search_book import search_books
from modules.reports import reports_menu

from database.db_connection import connect_db


def main():

    print("\nConnecting to Library Database...")

    conn = connect_db()

    if conn is None:
        print("Unable to connect to database.")
        return

    conn.close()

    print("Library Database Connected Successfully!")

    while True:

        print("\n")
        print("======================================")
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("======================================")

        print("1. Book Management")
        print("2. Member Management")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. View Reports")
        print("7. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":
            book_menu()

        elif choice == "2":
            member_menu()

        elif choice == "3":
            issue_book()

        elif choice == "4":
            return_book()

        elif choice == "5":
            search_books()

        elif choice == "6":
            reports_menu()

        elif choice == "7":
            print("\nThank you for using Library Management System!")
            print("Application Closed.")
            break

        else:
            print("Invalid Choice! Please select 1-7.")


if __name__ == "__main__":
    main()