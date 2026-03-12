# Library Management System (Python + MySQL)

This is a simple **Library Management System** built using **Python and MySQL**.
The main goal of this project is to manage books in a library and keep track of issued books.

The system works through a **command-line menu**, where a user can add books, view books, issue books, return books, and manage library records easily.

---

## Features

* Add new books to the library
* View all available books
* Update book details
* Delete books from the library
* Issue books to students
* Return issued books
* View all issued books

---

## Technologies Used

* Python
* MySQL
* mysql-connector-python

---

## Project Structure

```
project_01/
│
├── main.py              # Main menu program
├── add_book.py          # Add new book
├── view_books.py        # View all books
├── update_book.py       # Update book details
├── delete_book.py       # Delete book
│
├── issue_book.py        # Issue book to student
├── return_book.py       # Return issued book
├── view_issue_book.py   # View issued books
│
├── db_config.py         # Database configuration
├── db_connect.py        # Database connection function
└── README.md
```

---

## Database

Database Name: **library**

Tables used:

### Books Table

* id
* name
* quantity
* author

### Issues Table

* issue_id
* student_id
* issue_date
* book_id
* return_date

---

## How to Run the Project

1. Install mysql connector

```
pip install mysql-connector-python
```

2. Create database in MySQL

```
CREATE DATABASE library;
```

3. Run the main file

```
python main.py
```

---

## About the Project

This project was created as a **practice project to understand Python database connectivity and basic CRUD operations**.
It helps in learning how Python programs interact with MySQL databases.

---

## Author

Kapil Prajapat
BCA Student
