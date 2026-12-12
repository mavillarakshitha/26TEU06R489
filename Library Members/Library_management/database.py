
import sqlite3

DB_NAME = "library.db"


# Connect to database
def connect():
    return sqlite3.connect(DB_NAME)


# Create tables
def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS members (
            member_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            member_id INTEGER,
            book_id INTEGER,
            issue_date TEXT DEFAULT CURRENT_TIMESTAMP,
            return_date TEXT,
            FOREIGN KEY(member_id) REFERENCES members(member_id),
            FOREIGN KEY(book_id) REFERENCES books(book_id)
        )
    """)

    # A book can have only one active issue
    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        one_active_issue_per_book
        ON issues(book_id)
        WHERE return_date IS NULL
    """)

    conn.commit()
    conn.close()


# Add member
def add_member(name):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO members(name) VALUES (?)",
        (name,)
    )

    conn.commit()
    conn.close()
    print("Member added successfully!")


# Add book
def add_book(title, author):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO books(title, author) VALUES (?, ?)",
        (title, author)
    )

    conn.commit()
    conn.close()
    print("Book added successfully!")


# Issue book
def issue_book(member_id, book_id):
    conn = connect()
    cursor = conn.cursor()

    try:
        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute(
            "SELECT * FROM members WHERE member_id=?",
            (member_id,)
        )

        if cursor.fetchone() is None:
            raise ValueError("Member not found!")

        cursor.execute(
            "SELECT * FROM books WHERE book_id=?",
            (book_id,)
        )

        if cursor.fetchone() is None:
            raise ValueError("Book not found!")

        cursor.execute("""
            SELECT COUNT(*) FROM issues
            WHERE member_id=? AND return_date IS NULL
        """, (member_id,))

        count = cursor.fetchone()[0]

        if count >= 3:
            raise ValueError("A member can issue only 3 books!")

        cursor.execute("""
            SELECT * FROM issues
            WHERE book_id=? AND return_date IS NULL
        """, (book_id,))

        if cursor.fetchone():
            raise ValueError("This book is already issued!")

        cursor.execute("""
            INSERT INTO issues(member_id, book_id)
            VALUES (?, ?)
        """, (member_id, book_id))

        conn.commit()
        print("Book issued successfully!")

    except (ValueError, sqlite3.IntegrityError) as e:
        conn.rollback()
        print("Error:", e)

    finally:
        conn.close()


# Return book
def return_book(book_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE issues
        SET return_date = CURRENT_TIMESTAMP
        WHERE book_id=? AND return_date IS NULL
    """, (book_id,))

    if cursor.rowcount > 0:
        conn.commit()
        print("Book returned successfully!")
    else:
        conn.rollback()
        print("This book is not currently issued.")

    conn.close()


# View issued books
def view_issued_books():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT members.name, books.title,
               issues.issue_date
        FROM issues
        JOIN members
        ON issues.member_id = members.member_id
        JOIN books
        ON issues.book_id = books.book_id
        WHERE issues.return_date IS NULL
    """)

    records = cursor.fetchall()

    print("\n--- ISSUED BOOKS ---")

    if not records:
        print("No books are currently issued.")

    for record in records:
        print("Member:", record[0])
        print("Book:", record[1])
        print("Issue Date:", record[2])
        print("-------------------")

    conn.close()


# View all books
def view_books():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")

    for book in cursor.fetchall():
        print(book)

    conn.close()


# View all members
def view_members():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM members")

    for member in cursor.fetchall():
        print(member)

    conn.close()
