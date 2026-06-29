def display_menu():
 
 print("\n===== STUDENT MANAGEMENT SYSTEM =====")
 print("1. Add Student")
 print("2. View Students")
 print("3. Search Student")
 print("4. Update Student")
 print("5. Delete Student")
 print("6. Exit")

def add_student():
  print('\n=== Add Student ===')
  roll_no = int(input("Enter Roll Number :"))
  name = (input("Enter name:"))
  age = int(input("Enter Age:"))
  course = (input("Enter Courses:"))
  marks = int(input("Enter Marks:")) 

  with open("1_1_student.txt","a")as  file:
    file.write(f"{roll_no},{name},{age},{course},{marks}\n")
   


  print("\nStudent Added Successfully!")

  print("Roll Number :", roll_no)
  print("Name        :", name)
  print("Age         :", age)
  print("Course      :", course)
  print("Marks       :", marks)


def view_student():

    print("\n===== View Students =====")

    with open("1_1_student.txt", "r") as file:

        for line in file:

            student = line.strip().split(",")

            print("\n----------------------------")
            print("Roll Number :", student[0])
            print("Name        :", student[1])
            print("Age         :", student[2])
            print("Course      :", student[3])
            print("Marks       :", student[4])
            print("----------------------------")

            
def search_student():
  print("\n === Search Student ===")

  search_rollno = int(input("Enter the roll no:"))

  found = False
  
  with open("1_1_student.txt","r")as  file:
       for line in file:
        student = line.strip().split(",") 

        if student[0] == str(search_rollno): #Notice I used str(search_rollno) because student[0] is stored as text in the file.
          print("\n === Student Found === ")
          
          print("Roll Number :", student[0])
          print("Name        :", student[1])
          print("Age         :", student[2])
          print("Course      :", student[3])
          print("Marks       :", student[4])
          


          found = True
          break



  if not found :
         print("\n  Student Not Found")

  
  
def update_student():

    print("\n===== UPDATE STUDENT =====")

    update_rollno = input("Enter Roll Number to Update: ")

    students = []
    found = False

    # Read all records
    with open("1_1_student.txt", "r") as file:


        for line in file:

            student = line.strip().split(",")

            if student[0] == update_rollno:

                print("\nStudent Found!")

                name = input("Enter New Name: ")
                age = input("Enter New Age: ")
                course = input("Enter New Course: ")
                marks = input("Enter New Marks: ")

                students.append(f"{update_rollno},{name},{age},{course},{marks}\n")

                found = True

            else:

                students.append(line)

    # Rewrite the file
    with open("1_1_student.txt", "w") as file:

        file.writelines(students)

    if found:
        print("\n Student Updated Successfully!")

    else:
        print("\n Student Not Found!")





        if found:
            print("\n Student Updated Sucessfully")

        else:
            print("Student Not Found!")  



def delete_student():

    print("\n===== DELETE STUDENT =====")

    delete_rollno = input("Enter Roll Number: ")

    students = []
    found = False

    with open("1_student.txt", "r") as file:

        for line in file:

            student = line.strip().split(",")

            if student[0] == delete_rollno:

                found = True

            else:

                students.append(line)

    with open("1_student.txt", "w") as file:
        file.writelines(students)

    if found:
        print("\n Student Deleted Successfully!")

    else:
        print("\n Student Not Found!")            





  
  
  





while True:
 display_menu()

 

 choice = int(input("enter your choice (1-6):"))

 if (choice == 1):
  print("\n === Add student ===")
  add_student()

 elif (choice == 2):
    print("\n === View Students ===")
    view_student()


 elif (choice == 3):
    print("\n === Search Student ===")
    search_student()

 elif (choice == 4):
    print("Update Student")
    update_student ()
  
 elif (choice == 5):
    print("Delete Student")
    delete_student()

 elif (choice == 6):
   
    print(" Exit")
    break
 else:
   print("Invalid Choice")



  
  

  

  
