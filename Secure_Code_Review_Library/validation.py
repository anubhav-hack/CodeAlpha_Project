"""
validation.py
Library Management System
Handles input validation.
"""

import re


# =====================================
# Validate Book ID
# Example: B101, BK205
# =====================================

def validate_book_id(book_id):

    if not book_id:
        return False

    pattern = r"^[A-Za-z0-9]+$"

    return bool(re.fullmatch(pattern, book_id))


# =====================================
# Validate Book Title
# =====================================

def validate_book_title(title):

    title = title.strip()

    if len(title) < 2:
        return False

    return True


# =====================================
# Validate Author Name
# =====================================

def validate_author(author):

    author = author.strip()

    if len(author) < 3:
        return False

    pattern = r"^[A-Za-z ]+$"

    return bool(re.fullmatch(pattern, author))


# =====================================
# Validate Quantity
# =====================================

def validate_quantity(quantity):

    if not quantity.isdigit():
        return False

    quantity = int(quantity)

    if quantity <= 0:
        return False

    return True


# =====================================
# Validate Book Status
# =====================================

def validate_status(status):

    valid_status = ["Available", "Issued"]

    return status in valid_status


# =====================================
# Validate Search Input
# =====================================

def validate_search(search):

    if search.strip() == "":
        return False

    return True


# =====================================
# Validate Username
# =====================================

def validate_username(username):

    username = username.strip()

    if len(username) < 4:
        return False

    pattern = r"^[A-Za-z0-9_]+$"

    return bool(re.fullmatch(pattern, username))


# =====================================
# Validate Password
# =====================================

def validate_password(password):

    if len(password) < 6:
        return False

    return True


# =====================================
# Validate Menu Choice
# =====================================

def validate_menu_choice(choice):

    valid_choices = [
        "1", "2", "3", "4",
        "5", "6", "7", "8", "9"
    ]

    return choice in valid_choices


# =====================================
# Validate Yes/No Input
# =====================================

def validate_yes_no(choice):

    choice = choice.lower()

    return choice in ["y", "n", "yes", "no"]


# =====================================
# Check Empty Field
# =====================================

def is_not_empty(value):

    return value.strip() != ""


# =====================================
# Validate Numeric Value
# =====================================

def is_number(value):

    return value.isdigit()


# =====================================
# Validate Book Record
# =====================================

def validate_book(book_id, title, author, quantity):

    if not validate_book_id(book_id):
        return False

    if not validate_book_title(title):
        return False

    if not validate_author(author):
        return False

    if not validate_quantity(quantity):
        return False

    return True