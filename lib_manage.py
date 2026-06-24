import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kannik@2205",
    database="library_management"
)

cursor = con.cursor()

print("Database Connected Successfully!")
cursor.execute("SELECT DATABASE();")
print(cursor.fetchone())


def add_book():
    title = input("Enter Book Name: ")
    author = input("Enter Author Name: ")
    quantity = int(input("Enter Book Quantity: "))

    sql = "INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)"
    cursor.execute(sql, (title, author, quantity))
    con.commit()

    print("Book Added Successfully")


def view_books():
    cursor.execute("SELECT * FROM books")
    data = cursor.fetchall()
    print("\nID\tTitle\tAuthor\tQuantity")
    print("-" * 40)
    for row in data:
        print(row[0], "\t", row[1], "\t", row[2], "\t", row[3])


def search_book():
    name = input("Enter Book Name to Search: ")
    sql = "SELECT * FROM books WHERE title LIKE %s"
    cursor.execute(sql, (f"%{name}%",))
    data = cursor.fetchall()
    if data:
        for row in data:
            print(row)
    else:
        print("Book Not Found")


def issue_book():
    name = input("Enter Book Name: ")
    student = input("Enter Student Name: ")
    cursor.execute("SELECT quantity FROM books WHERE title=%s", (name,))
    result = cursor.fetchone()
    if result and result[0] > 0:
        cursor.execute(
            "INSERT INTO issued_books (title, student) VALUES (%s, %s)",
            (name, student)
        )
        cursor.execute(
            "UPDATE books SET quantity = quantity - 1 WHERE title=%s",
            (name,)
        )
        con.commit()
        print("Book Issued Successfully")

    else:
        print("Book Not Available")


def return_book():
    name = input("Enter Book Name: ")
    student = input("Enter Student Name: ")
    cursor.execute(
