from mysql.connector import Error, IntegrityError
from database.db_connection import connect_db


# 1. REGISTER MEMBER

def add_member():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor()

    try:
        print("\n========== REGISTER MEMBER ==========")

        name = input("Enter Full Name: ").strip()
        email = input("Enter Email: ").strip()
        phone = input("Enter Phone Number: ").strip()

        if not name:
            print("Name is required!")
            return

        if not email or "@" not in email:
            print("Enter a valid email address!")
            return

        if phone and not phone.isdigit():
            print("Phone number must contain digits only!")
            return

        query = """
        INSERT INTO members (full_name, email, phone, join_date)
        VALUES (%s, %s, %s, CURDATE())
        """

        cursor.execute(query, (name, email, phone or None))
        conn.commit()

        print("Member Registered Successfully!")
        print("Member ID:", cursor.lastrowid)

    except IntegrityError:
        conn.rollback()
        print("This email is already registered!")

    except Error as e:
        conn.rollback()
        print("Database Error:", e)

    finally:
        cursor.close()
        conn.close()


# 2. VIEW MEMBERS

def view_members():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM members ORDER BY member_id")
        members = cursor.fetchall()

        print("\n========== ALL MEMBERS ==========")

        if not members:
            print("No members registered!")
            return

        for member in members:
            print("--------------------------------")
            print("Member ID:", member["member_id"])
            print("Name:", member["full_name"])
            print("Email:", member["email"])
            print("Phone:", member["phone"])
            print("Join Date:", member["join_date"])

    except Error as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


# 3. UPDATE MEMBER

def update_member():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor(dictionary=True)

    try:
        member_id = int(input("Enter Member ID: "))

        cursor.execute(
            "SELECT * FROM members WHERE member_id = %s",
            (member_id,)
        )

        member = cursor.fetchone()

        if not member:
            print("Member not found!")
            return

        print("\nLeave fields blank to keep existing details.")

        name = input("New Name: ").strip()
        email = input("New Email: ").strip()
        phone = input("New Phone: ").strip()

        name = name or member["full_name"]
        email = email or member["email"]
        phone = phone or member["phone"]

        if not name:
            print("Name is required!")
            return

        if email and "@" not in email:
            print("Enter a valid email!")
            return

        if phone and not phone.isdigit():
            print("Phone must contain digits only!")
            return

        query = """
        UPDATE members
        SET full_name = %s, email = %s, phone = %s
        WHERE member_id = %s
        """

        cursor.execute(query, (name, email, phone, member_id))
        conn.commit()

        print("Member Updated Successfully!")

    except ValueError:
        print("Enter a valid Member ID!")

    except IntegrityError:
        conn.rollback()
        print("That email is already used by another member!")

    except Error as e:
        conn.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


# 4. DELETE MEMBER

def delete_member():

    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor()

    try:
        member_id = int(input("Enter Member ID: "))

        cursor.execute(
            "SELECT full_name FROM members WHERE member_id = %s",
            (member_id,)
        )

        member = cursor.fetchone()

        if not member:
            print("Member not found!")
            return

        cursor.execute(
            "SELECT COUNT(*) FROM issue_records WHERE member_id = %s",
            (member_id,)
        )

        history = cursor.fetchone()[0]

        if history > 0:
            print("Cannot delete this member because issue history exists.")
            return

        confirm = input("Confirm deletion? (y/n): ").lower()

        if confirm == "y":
            cursor.execute(
                "DELETE FROM members WHERE member_id = %s",
                (member_id,)
            )
            conn.commit()
            print("Member Deleted Successfully!")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Enter a valid Member ID!")

    except Error as e:
        conn.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


# 5. MEMBER MENU

def member_menu():

    while True:
        print("\n========== MEMBER MANAGEMENT ==========")
        print("1. Register Member")
        print("2. View Members")
        print("3. Update Member")
        print("4. Delete Member")
        print("5. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_member()
        elif choice == "2":
            view_members()
        elif choice == "3":
            update_member()
        elif choice == "4":
            delete_member()
        elif choice == "5":
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    member_menu()