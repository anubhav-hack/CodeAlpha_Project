"""
config.py
Library Management System
Stores project configuration settings.
"""

# =====================================
# File Names
# =====================================

BOOK_FILE = "books.txt"
USER_FILE = "users.txt"


# =====================================
# Admin Credentials
# (Intentionally hardcoded for Secure Code Review)
# =====================================

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# =====================================
# Library Settings
# =====================================

LIBRARY_NAME = "Library Management System"
VERSION = "1.0"


# =====================================
# Book Status
# =====================================

AVAILABLE = "Available"
ISSUED = "Issued"


# =====================================
# Validation Rules
# =====================================

MIN_BOOK_TITLE_LENGTH = 2
MIN_AUTHOR_NAME_LENGTH = 3
MIN_PASSWORD_LENGTH = 6
MIN_USERNAME_LENGTH = 4


# =====================================
# Menu Choices
# =====================================

MENU_OPTIONS = [
    "1",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9"
]


# =====================================
# Messages
# =====================================

LOGIN_SUCCESS = "Login Successful!"
LOGIN_FAILED = "Invalid Username or Password."

BOOK_ADDED = "Book Added Successfully!"
BOOK_UPDATED = "Book Updated Successfully!"
BOOK_DELETED = "Book Deleted Successfully!"
BOOK_ISSUED = "Book Issued Successfully!"
BOOK_RETURNED = "Book Returned Successfully!"

BOOK_NOT_FOUND = "Book Not Found."
INVALID_INPUT = "Invalid Input!"
FILE_NOT_FOUND = "books.txt file not found."

EXIT_MESSAGE = "Thank you for using Library Management System."


# =====================================
# Decorative Lines
# =====================================

LINE = "=" * 60
SMALL_LINE = "-" * 60
