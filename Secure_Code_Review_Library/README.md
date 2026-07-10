# 📚 Library Management System

##  Secure Coding Review

### Project Overview

This project is a simple **Library Management System** developed in **Python**. It is a command-line application that allows an administrator to manage books in a library.

The project was created for the **CodeAlpha Secure Coding Review** task. Along with developing the application, a security review was performed to identify common coding vulnerabilities and recommend improvements.

---

## Features

- Admin Login
- Add New Book
- View All Books
- Search Book
- Update Book
- Delete Book
- Issue Book
- Return Book
- File-Based Data Storage
- Input Validation

---

## Technologies Used

- Python 3
- File Handling
- Regular Expressions (Regex)
- Command Line Interface (CLI)

---

## How to Run

### Step 1

Clone the repository

```bash
git clone https://github.com/anubhav-hack/CodeAlpha_Project/tree/main/Secure_Code_Review_Library
```

### Step 2

Open the project folder

```bash
cd Library_Management_System
```

### Step 3

Run the application

```bash
python main.py
```

---

## Default Admin Credentials

Username

```
admin
```

Password

```
admin123
```

---

## Sample Book Record

```
B101,Python Programming,Guido van Rossum,5,Available
```

---

## Secure Coding Review

The following security issues were identified during the review.

- Hardcoded admin username and password
- Plain text credential storage
- Weak password policy
- No account lockout after failed login
- No logging mechanism
- No encryption
- Limited input validation
- File-based storage instead of a secure database

---

## Security Recommendations

- Store passwords using password hashing (bcrypt).
- Move credentials to environment variables.
- Add logging for authentication events.
- Implement account lockout after repeated failed logins.
- Improve input validation and sanitization.
- Use SQLite or MySQL instead of text files.
- Implement role-based access control.

---

## Future Improvements

- SQLite Database Integration
- Password Hashing
- User Registration
- GUI Interface
- Book Categories
- Report Generation
- Search Filters

---

## Author

**Anubhav Kumar**

B.Tech Student

---

## License

This project is developed for educational purposes as part of the **CodeAlpha Secure Coding Review Internship Task**.