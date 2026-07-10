"""
utils.py
Library Management System
Common Utility Functions
"""

import os


# =====================================
# Clear Screen
# =====================================

def clear_screen():

    os.system("cls" if os.name == "nt" else "clear")


# =====================================
# Print Header
# =====================================

def print_header(title):

    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


# =====================================
# Pause Program
# =====================================

def pause():

    input("\nPress Enter to continue...")


# =====================================
# Print Success Message
# =====================================

def success(message):

    print(f"\n[SUCCESS] {message}")


# =====================================
# Print Error Message
# =====================================

def error(message):

    print(f"\n[ERROR] {message}")


# =====================================
# Print Warning Message
# =====================================

def warning(message):

    print(f"\n[WARNING] {message}")


# =====================================
# Print Book Details
# =====================================

def print_book(book):

    if len(book) != 5:
        return

    print("-" * 60)
    print(f"Book ID  : {book[0]}")
    print(f"Title    : {book[1]}")
    print(f"Author   : {book[2]}")
    print(f"Quantity : {book[3]}")
    print(f"Status   : {book[4]}")
    print("-" * 60)


# =====================================
# Print Book Table Header
# =====================================

def print_table_header():

    print("-" * 90)
    print("{:<10} {:<30} {:<20} {:<10} {:<15}".format(
        "Book ID",
        "Title",
        "Author",
        "Qty",
        "Status"
    ))
    print("-" * 90)


# =====================================
# Print One Book Row
# =====================================

def print_book_row(book):

    if len(book) != 5:
        return

    print("{:<10} {:<30} {:<20} {:<10} {:<15}".format(
        book[0],
        book[1],
        book[2],
        book[3],
        book[4]
    ))


# =====================================
# Confirm Action
# =====================================

def confirm(message):

    choice = input(f"{message} (Y/N): ").strip().lower()

    return choice == "y"


# =====================================
# Exit Message
# =====================================

def goodbye():

    print("\n" + "=" * 60)
    print("Thank You For Using Library Management System".center(60))
    print("=" * 60)