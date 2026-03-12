import subprocess

while True:
    print("\n1 Add Book")
    print("2 View Books")
    print("3 Delete Book")
    print("4 Update Book")
    print("5 Issue Book")
    print("6 Return Book")
    print("7 View Issued Books")
    print("8 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        subprocess.run(["python", "add_book.py"])

    elif choice == "2":
        subprocess.run(["python", "view_books.py"])

    elif choice == "3":
        subprocess.run(["python", "delete_book.py"])

    elif choice == "4":
        subprocess.run(["python", "update_book.py"])

    elif choice == "5":
        subprocess.run(["python", "issue_book.py"])

    elif choice == "6":
        subprocess.run(["python", "issue_return.py"])

    elif choice == "7":
        subprocess.run(["python", "view_issue.py"])

    elif choice == "8":
        break
