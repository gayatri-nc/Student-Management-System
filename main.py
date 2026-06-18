import database
import sqlite3

def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    try:
        age = int(input("Enter age: "))

        if age <= 0:
            print("Age must be greater than 0!")
            return

    except ValueError:
        print("Please enter a valid number for age!")
        return

    course = input("Enter course: ").strip().upper()

    if not course:
        print("Course cannot be empty!")
        return

    gender = input("Enter gender (M/F): ").strip().upper()

    if gender not in ["M", "F"]:
        print("Please enter M or F only!")
        return

    location = input("Enter location: ").strip().title()

    if not location:
        print("Location cannot be empty!")
        return

    if not location.replace(" ", "").isalpha():
        print("Location should contain only letters!")
        return 

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO students
        (name, age, course, gender, location)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, age, course, gender, location)
    )

    conn.commit()
    conn.close()

    print("Student added successfully!")

def view_students():

    print("\nView Students")
    print("1. Default Order")
    print("2. Sort by Name")
    print("3. Sort by Age")

    choice = input("Enter choice: ")

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    if choice == "1":
        cursor.execute("SELECT * FROM students")

    elif choice == "2":
        cursor.execute("SELECT * FROM students ORDER BY name")

    elif choice == "3":
        cursor.execute("SELECT * FROM students ORDER BY age")

    else:
        print("Invalid choice!")
        conn.close()
        return

    students = cursor.fetchall()

    if not students:
        print("No students found.")

    else:
        print(
            "\n{:<5} {:<20} {:<5} {:<10} {:<10} {:<15}".format(
            "ID",
            "Name",
            "Age",
            "Course",
            "Gender",
            "Location"
            )
        )

        print("-" * 75)


        for student in students:
           print(
            "{:<5} {:<20} {:<5} {:<10} {:<10} {:<15}".format(
            student[0],
            student[1],
            student[2],
            student[3],
            student[4],
            student[5]
            )
        )
        print(f"\nTotal Students: {len(students)}")

    conn.close()


def search_student():

    print("\nSearch Student")
    print("1. Search by ID")
    print("2. Search by Name")

    choice = input("Enter choice: ")

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    if choice == "1":
        try:
            student_id = int(input("Enter Student ID: "))
        except ValueError:
            print("Please enter a valid numeric ID!")
            conn.close()
            return

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        )

    elif choice == "2":
        name = input("Enter student name: ").strip()

        cursor.execute(
            "SELECT * FROM students WHERE name LIKE ?",
            (f"%{name}%",)
        )

    else:
        print("Invalid choice!")
        conn.close()
        return

    students = cursor.fetchall()

    if students:
        print(
            "\n{:<5} {:<20} {:<5} {:<10} {:<10} {:<15}".format(
                "ID",
                "Name",
                "Age",
                "Course",
                "Gender",
                "Location"
            )
        )

        print("-" * 75)

        for student in students:
            print(
             "{:<5} {:<20} {:<5} {:<10} {:<10} {:<15}".format(
                student[0],
                student[1],
                student[2],
                student[3],
                student[4],
                student[5]
             )
            )
    else:
        print("No student found.")

    conn.close()

def update_student():
    try:
        student_id = int(input("Enter Student ID: "))
    except ValueError:
        print("Please enter a valid numeric ID!")
        return
    
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student not found!")
        conn.close()
        return

    print("\nCurrent Details:")
    print(f"Name     : {student[1]}")
    print(f"Age      : {student[2]}")
    print(f"Course   : {student[3]}")
    print(f"Gender   : {student[4]}")
    print(f"Location : {student[5]}")


    print("\nWhat do you want to update?")
    print("1. Name")
    print("2. Age")
    print("3. Course")
    print("4. Gender")
    print("5. Location")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter new name: ").strip()

        if not name:
            print("Name cannot be empty!")
            conn.close()
            return

        cursor.execute(
            "UPDATE students SET name = ? WHERE id = ?",
            (name, student_id)
        )

    elif choice == "2":
        try:
            age = int(input("Enter new age: "))

            if age <= 0:
                print("Age must be greater than 0!")
                conn.close()
                return

        except ValueError:
            print("Please enter a valid age!")
            conn.close()
            return

        cursor.execute(
            "UPDATE students SET age = ? WHERE id = ?",
            (age, student_id)
        )

    elif choice == "3":
        course = input("Enter new course: ").strip().upper()

        if not course:
            print("Course cannot be empty!")
            conn.close()
            return

        cursor.execute(
            "UPDATE students SET course = ? WHERE id = ?",
            (course, student_id)
        )
    elif choice == "4":
        gender = input("Enter new gender (M/F): ").strip().upper()

        if gender not in ["M", "F"]:
            print("Please enter M or F only!")
            conn.close()
            return

        cursor.execute(
            "UPDATE students SET gender = ? WHERE id = ?",
            (gender, student_id)
        )

    elif choice == "5":
        location = input("Enter new location: ").strip().title()

        if not location:
            print("Location cannot be empty!")
            conn.close()
            return

        if not location.replace(" ", "").isalpha():
            print("Location should contain only letters!")
            conn.close()
            return

        cursor.execute(
            "UPDATE students SET location = ? WHERE id = ?",
            (location, student_id)
        )
    else:
        print("Invalid choice!")
        conn.close()
        return

    conn.commit()
    print("Student updated successfully!")

    conn.close()

def delete_all_students():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    confirm = input(
        "Delete ALL students? This cannot be undone! (y/n): "
    ).lower()

    if confirm == "y":
        cursor.execute("DELETE FROM students")

        cursor.execute(
            "DELETE FROM sqlite_sequence WHERE name='students'"
        )

        conn.commit()

        print("All records deleted and ID counter reset!")

    else:
        print("Operation cancelled.")

    conn.close()

def delete_student():
    try:
        student_id = int(input("Enter Student ID: "))
    except ValueError:
        print("Please enter a valid numeric ID!")
        return

    confirm = input(
        "Are you sure you want to delete this student? (y/n): "
    ).lower()

    if confirm != "y":
        print("Deletion cancelled.")
        return

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        cursor.execute("SELECT COUNT(*) FROM students")
        count = cursor.fetchone()[0]

        if count == 0:
            cursor.execute(
                "DELETE FROM sqlite_sequence WHERE name='students'"
            )
            conn.commit()

        print("Student deleted successfully!")
    else:
        print("Student not found!")

    conn.close()


while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Delete All Students")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        delete_all_students()

    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")