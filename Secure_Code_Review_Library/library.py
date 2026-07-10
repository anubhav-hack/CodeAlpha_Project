"""
library.py
Library Functions
"""

from config import BOOK_FILE

from validation import (
    validate_book_id,
    validate_book_title,
    validate_author,
    validate_quantity,
    validate_search
)

from file_handler import read_books, save_books, append_book


# ==========================
# Add Book
# ==========================

def add_book():

    print("\n========== ADD NEW BOOK ==========")

    book_id = input("Enter Book ID : ").strip()
    title = input("Enter Book Title : ").strip()
    author = input("Enter Author Name : ").strip()
    quantity = input("Enter Quantity : ").strip()

    # ==========================
    # Validation
    # ==========================

    if not validate_book_id(book_id):
        print("\nInvalid Book ID!")
        return

    if not validate_book_title(title):
        print("\nInvalid Book Title!")
        return

    if not validate_author(author):
        print("\nInvalid Author Name!")
        return

    if not validate_quantity(quantity):
        print("\nInvalid Quantity!")
        return

    # Check Duplicate Book ID
    try:
        with open(BOOK_FILE, "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) == 5 and data[0] == book_id:
                    print("\nBook ID already exists!")
                    return
    except FileNotFoundError:
        pass

    # Save Book
    with open(BOOK_FILE, "a") as file:
        file.write(f"{book_id},{title},{author},{quantity},Available\n")

    print("\nBook Added Successfully!")


# ==========================
# View All Books
# ==========================

def view_books():

    print("\n" + "=" * 80)
    print("                      ALL BOOKS")
    print("=" * 80)

    try:

        with open(BOOK_FILE, "r") as file:

            books = file.readlines()

            if not books:
                print("\nNo books available.")
                return

            print("{:<10} {:<25} {:<20} {:<10} {:<15}".format(
                "Book ID",
                "Title",
                "Author",
                "Quantity",
                "Status"
            ))

            print("-" * 80)

            for line in books:

                if not line.strip():
                    continue

                data = line.strip().split(",")

                if len(data) == 5:

                    print("{:<10} {:<25} {:<20} {:<10} {:<15}".format(
                        data[0],
                        data[1],
                        data[2],
                        data[3],
                        data[4]
                    ))

    except FileNotFoundError:
        print("\nbooks.txt file not found.")

    except Exception as e:
        print("\nError:", e)


# ==========================
# Search Book
# ==========================

def search_book():

    print("\n" + "=" * 50)
    print("               SEARCH BOOK")
    print("=" * 50)

    keyword = input("Enter Book ID or Book Title : ").strip().lower()

    if not validate_search(keyword):
        print("\nSearch field cannot be empty!")
        return

    found = False

    try:

        with open(BOOK_FILE, "r") as file:

            for line in file:

                if not line.strip():
                    continue

                data = line.strip().split(",")

                if len(data) != 5:
                    continue

                book_id = data[0]
                title = data[1]
                author = data[2]
                quantity = data[3]
                status = data[4]

                if keyword == book_id.lower() or keyword in title.lower():

                    found = True

                    print("\nBook Found")
                    print("-" * 40)
                    print(f"Book ID  : {book_id}")
                    print(f"Title    : {title}")
                    print(f"Author   : {author}")
                    print(f"Quantity : {quantity}")
                    print(f"Status   : {status}")
                    print("-" * 40)

        if not found:
            print("\nNo matching book found.")

    except FileNotFoundError:
        print("\nbooks.txt file not found.")

    except Exception as e:
        print("\nError:", e)