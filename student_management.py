
import sqlite3
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# creating student table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        address TEXT,
        age INTEGER
    )
""")

conn.commit()


# Function to add a student
def add_student():
    name = input("Enter student name: ")
    address = input("Enter address: ")
    age = int(input("Enter age: "))

    cursor.execute(
        "INSERT INTO students (name, address, age) VALUES (?, ?, ?)",
        (name, address, age)
    )

    conn.commit()
    print("Student added successfully.")
    print("Student ID:", cursor.lastrowid)


# Function to search for a student
def search_student():
    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("ID:", student[0])
        print("Name:", student[1])
        print("Address:", student[2])
        print("Age:", student[3])
    else:
        print("Student not found.")


# Function to update a student
def update_student():
    student_id = int(input("Enter student ID: "))
    name = input("Enter new name: ")
    address = input("Enter new address: ")
    age = int(input("Enter new age: "))

    cursor.execute(
        "UPDATE students SET name = ?, address = ?, age = ? WHERE id = ?",
        (name, address, age, student_id)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully.")
    else:
        print("Student not found.")


# Function to delete a student
def delete_student():
    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully.")
    else:
        print("Student not found.")


# Interactive menu
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        search_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Program closed successfully.")
        break

    else:
        print("Invalid choice. Please try again.")


# Close the database connection
cursor.close()
conn.close()
