"""
Library Management System
Author: Anubhav
Project: Secure Code Review (CodeAlpha Task 3)
"""

from auth import admin_login
from library import (
    add_book,
    view_books,
    search_book,
    issue_book,
    return_book,
    delete_book,
    update_book
)

from config import EXIT_MESSAGE

def display_menu():
    print("\n" + "=" * 50)
    print("        LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Admin Login")
    print("2. Add Book")
    print("3. View All Books")
    print("4. Search Book")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Update Book")
    print("8. Delete Book")
    print("9. Exit")
    print("=" * 50)


def main():

    logged_in = False

    while True:

        display_menu()

        choice = input("Enter your choice: ").strip()

        # ---------------- Login ----------------

        if choice == "1":

            if logged_in:
                print("\nYou are already logged in.")
            else:
                logged_in = admin_login()

        # ---------------- Security Check ----------------

        elif choice in ["2", "3", "4", "5", "6", "7", "8"]:

            if not logged_in:
                print("\nPlease login first!")
                continue

            if choice == "2":
                add_book()

            elif choice == "3":
                view_books()

            elif choice == "4":
                search_book()

            elif choice == "5":
                issue_book()

            elif choice == "6":
                return_book()

            elif choice == "7":
                update_book()

            elif choice == "8":
                delete_book()

        # ---------------- Exit ----------------

        elif choice == "9":

            print("\nThank you for using Library Management System.")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()