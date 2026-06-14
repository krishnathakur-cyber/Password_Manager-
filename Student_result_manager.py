import sqlite3
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute(""" CREATE TABLE IF NOT EXISTS students (
               name TEXT, marks INTEGER)""")
conn.commit()
while True:
    print("\n -----STUDENT MANAGER APP-----")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check result")    
    print("4. Update Student")
    print("5.Delete Student")
    print("6. exit")
   
    choice = input("choose a number : ")

    # Add student
    if choice == "1":
        name = input("Enter Student Name : ")
        mark = int(input("Enter Marks"))
        cursor.execute("INSERT INTO students (name, marks) VALUES (?, ?)", (name, mark))
        conn.commit()
        print(f"{name} Successfully Added")
    
    # View students
    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        if not records:
            print("No Student Found")
        else:
            for row in records:
                print(row[0], ":", row[1])
        
    #Check Result
    elif choice == "3":
        name = input("Enter Student Name : ")
        cursor.execute("SELECT marks FROM students WHERE name = ?", (name,))
        result = cursor.fetchall()
        if result:
            marks = result[0][0]
      
            if marks >= 40:
                print("Pass")
            else:
                print("Fail")
        else:
            print("Student not Found ")
    #Update Student
    elif choice == "4" :
        name = input("Enter Student Name to Update : ")

        cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
        result = cursor.fetchone()

        if result:
            new_marks = int(input("Enter New Marks: "))
            cursor.execute("UPDATE students SET marks = ? WHERE name = ?", (new_marks, name))
            conn.commit()
            print("Student Updated Successfully")
        else:
            print("Student not found")


    #DELETE STUDENT
    elif choice == "5":
        name = input("Enter Student Name To Delete : ")

        cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
        result = cursor.fetchone()

        if result:
            cursor.execute("DELETE FROM students WHERE name = ?", (name,))
            conn.commit()
            print("Student Deleted Successfully")
        else:
            print("Student not found")
        
    # Exit
    elif choice == "6":
        print("Exiting---")
        break
    else:
        print("invalid input")
conn.close()
