students = []
subjects = set()
while True :
     print("....student data organizer....")
     print("1. add student")
     print("2. display student")
     print("3. update student")
     print("4. delate studentg")
     print("5. display subject")
     print("6. exit")

     choice = input("enter your choice")
     if choice == "1":
         gr_id = input("enter your gr_id  :")
         name = input(" enter your name :")
         age = int(input("enter your age:"))
         grade = input("enter your grade:")
         birth_date = input("enter your birth date(YYYY-MM-DD): ")
         sub = input("enter your subjects:").split(",")

         student = {
             "id": (gr_id, birth_date),
             "name": name,
             "age": age,
             "grade": grade,
             "subject": sub
             }
         students.append(student)

         for i in sub:
             subjects.add(i.strip())
             print("student added successfully!")

     elif choice == "2":
         for s in students:
             print("GR ID:", s["id"][0])
             print("Name:", s["name"])
             print("age:", s["age"])
             print("grade:", s["grade"])
             print("birth date:", s["id"][1])
             print("subject:", s["subject"])

     elif choice == "3":
         gr_id = input("Enter GR ID: ")
         for s in students:
          if s["id"][0] == gr_id:
             s["age"] = int(input("Enter New Age: "))
             s["grade"] = input("Enter New Grade: ")
             print("Student Updated Successfully!")

     elif choice == "4":
         gr_id = input("Enter GR ID: ")

         for i in range(len(students)):
            if students[i]["id"][0] == gr_id:
                del students[i]
                print("Student Deleted Successfully!")
                break

     elif choice == "5":
         print("Subjects:")
         for i in subjects:
             print(i)
     elif choice == "6":
         print("Thank You!")
         break
     else:
        print("Invalid Choice")






























