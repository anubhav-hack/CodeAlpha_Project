"""
auth.py
Handles Admin Login
"""

import getpass
from config import ADMIN_USERNAME, ADMIN_PASSWORD

# ==========================
# Hardcoded Credentials
# (Intentional vulnerability for Secure Code Review)
# ==========================

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


def admin_login():

    print("\n========== ADMIN LOGIN ==========")

    username = input("Username : ")

    # Password input hidden
    password = getpass.getpass("Password : ")

    # Login Verification
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        print("\nLogin Successful!")
        return True

    print("\nInvalid Username or Password.")
    return False