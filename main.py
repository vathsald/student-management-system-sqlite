import sqlite3 as s

connection = s.connect("student.db")
cursor = connection.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name VARCHAR(30),
    course VARCHAR(20),
    semester INTEGER,
    cgpa REAL
)""")
connection.commit()

while True:
    print()
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    try:
        Choice = int(input("Enter your Choice:"))
    except:
        print("Invalid Choice")
        continue
    if Choice == 1:
        std_name = input("Enter the Student name:")
        course = input("Enter the Course name:")
        sem = int(input("Enter your semester:"))
        cgpa = float(input("Enter your CGPA:"))
        cursor.execute(
            "Insert into students(name,course,semester,cgpa) Values(?,?,?,?)",
            (std_name, course, sem, cgpa),
        )
        print("Student added successfully")
        connection.commit()
        continue
    elif Choice == 2:
        cursor.execute("Select * from students")
        rows = cursor.fetchall()
        if rows != []:
            for row in rows:
                print(row)
            continue
        else:
            print("No students found")
    elif Choice == 3:
        print("1.Search by Student name")
        print("2.Search by Student id")
        try:
            option = int(input("Enter your search option:"))
        except:
            print("Invalid Option!")
            continue
        if option == 1:
            search_name = input("Enter Student name to search:")
            cursor.execute("Select * from students where name =?", (search_name,))
            rows = cursor.fetchall()
            if rows != []:
                for row in rows:
                    print(row)
            else:
                print("Student not found")
        elif option == 2:
            try:
                search_id = int(input("Enter Student id to search:"))
            except:
                print("Invalid Student id")
                continue
            cursor.execute("Select * from students where id=?", (search_id,))
            rows = cursor.fetchall()
            if rows != []:
                for row in rows:
                    print(row)
            else:
                print("Student not found")
        else:
            print("Invalid option")
            continue
    elif Choice == 4:
        try:
            upd_id = int(input("Enter student id to update:"))
        except:
            print("Invalid student id")
            continue
        cursor.execute("Select id from students where id=? ", [upd_id])
        checks = cursor.fetchall()
        if checks != []:
            upd_std_name = input("Enter the updated student name:")
            upd_course = input("Enter the updated course name:")
            upd_sem = int(input("Enter your updated semester:"))
            upd_cgpa = float(input("Enter your updated CGPA:"))
            cursor.execute(
                "Update students Set name=?,course=?,semester=?,cgpa=? where id=?",
                (upd_std_name, upd_course, upd_sem, upd_cgpa, upd_id),
            )
            print("Update successfull")
            connection.commit()
        else:
            print("Student id not found")
    elif Choice == 5:
        try:
            del_std_id = int(input("Enter the Student id to delete:"))
        except:
            print("Student id not found")
            continue
        cursor.execute("Select * from students where id = (?) ", [del_std_id])
        rows = cursor.fetchall()
        if rows != []:
            cursor.execute("Delete from students where id =(?)", (del_std_id,))
            connection.commit()
            print("Student  Deleted Successfully")
        else:
            print("No students found")
            continue
    elif Choice == 6:
        print("Exiting...")
        connection.close()
        break
    else:
        print("Invalid Choice!")
        continue
