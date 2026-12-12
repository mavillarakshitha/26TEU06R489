
import database

# Create database tables
database.create_tables()


def menu():
    while True:

        print("\n================================")
        print("     LIBRARY MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Member")
        print("2. Add Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. View Issued Books")
        print("6. View All Books")
        print("7. View All Members")
        print("8. Exit")

        choice = input("Enter your choice: ")

        try:

            if choice == "1":
                name = input("Enter member name: ")

                if not name.strip():
                    print("Name cannot be empty!")
                else:
                    database.add_member(name)

            elif choice == "2":
                title = input("Enter book title: ")
                author = input("Enter author name: ")

                if not title.strip() or not author.strip():
                    print("Book title and author are required!")
                else:
                    database.add_book(title, author)

            elif choice == "3":
                member_id = int(input("Enter member ID: "))
                book_id = int(input("Enter book ID: "))

                database.issue_book(member_id, book_id)

            elif choice == "4":
                book_id = int(input("Enter book ID: "))

                database.return_book(book_id)

            elif choice == "5":
                database.view_issued_books()

            elif choice == "6":
                print("\n--- ALL BOOKS ---")
                database.view_books()

            elif choice == "7":
                print("\n--- ALL MEMBERS ---")
                database.view_members()

            elif choice == "8":
                print("Thank you for using Library Management System!")
                break

            else:
                print("Invalid choice! Try again.")

        except ValueError:
            print("Please enter a valid number or input!")


if __name__ == "__main__":
    menu()
