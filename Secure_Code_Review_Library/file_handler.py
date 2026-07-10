"""
file_handler.py
Library Management System
Handles all file operations.
"""

BOOK_FILE = "books.txt"


# =====================================
# Create books.txt if it does not exist
# =====================================

def create_file():

    try:
        with open(BOOK_FILE, "a"):
            pass

    except Exception as e:
        print("Error creating file:", e)


# =====================================
# Read all books
# =====================================

def read_books():

    books = []

    try:

        with open(BOOK_FILE, "r") as file:

            for line in file:

                line = line.strip()

                if line == "":
                    continue

                data = line.split(",")

                if len(data) == 5:
                    books.append(data)

    except FileNotFoundError:

        create_file()

    except Exception as e:

        print("Error reading file:", e)

    return books


# =====================================
# Save all books
# =====================================

def save_books(book_list):

    try:

        with open(BOOK_FILE, "w") as file:

            for book in book_list:

                file.write(",".join(book) + "\n")

    except Exception as e:

        print("Error saving file:", e)


# =====================================
# Append one new book
# =====================================

def append_book(book):

    try:

        with open(BOOK_FILE, "a") as file:

            file.write(",".join(book) + "\n")

    except Exception as e:

        print("Error adding book:", e)


# =====================================
# Check if Book ID already exists
# =====================================

def book_exists(book_id):

    books = read_books()

    for book in books:

        if book[0] == book_id:
            return True

    return False


# =====================================
# Find Book by ID
# =====================================

def find_book(book_id):

    books = read_books()

    for book in books:

        if book[0] == book_id:
            return book

    return None


# =====================================
# Delete Book by ID
# =====================================

def delete_book_record(book_id):

    books = read_books()

    updated_books = []

    deleted = False

    for book in books:

        if book[0] != book_id:

            updated_books.append(book)

        else:

            deleted = True

    save_books(updated_books)

    return deleted


# =====================================
# Update Book Details
# =====================================

def update_book_record(book_id, new_book):

    books = read_books()

    updated = False

    for i in range(len(books)):

        if books[i][0] == book_id:

            books[i] = new_book
            updated = True
            break

    save_books(books)

    return updated