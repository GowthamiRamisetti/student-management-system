# Student Management System

class StudentManagement:

    def __init__(self):
        self.students = {}

    # Calculate Grade
    def calculate_grade(self, marks):
        if marks >= 90:
            return "A"
        elif marks >= 75:
            return "B"
        elif marks >= 50:
            return "C"
        else:
            return "Fail"

    # Add Student
    def addStudent(self):

        roll = int(input("Enter Roll Number : "))

        if roll in self.students:
            print("Student already exists!")
            return

        name = input("Enter Student Name : ")
        marks = float(input("Enter Student Marks : "))

        grade = self.calculate_grade(marks)

        self.students[roll] = {
            "name": name,
            "marks": marks,
            "grade": grade
        }

        print("Student Added Successfully!!")

    # Search Student
    def searchStudent(self):

        roll = int(input("Enter Roll Number to Search : "))

        if roll in self.students:

            print("Student Found!")
            print("Name :", self.students[roll]["name"])
            print("Marks :", self.students[roll]["marks"])
            print("Grade :", self.students[roll]["grade"])

        else:
            print("Student Not Found!")

    # Update Marks
    def updateMarks(self):

        roll = int(input("Enter Roll Number : "))

        if roll in self.students:

            newMarks = float(input("Enter New Marks : "))

            self.students[roll]["marks"] = newMarks
            self.students[roll]["grade"] = self.calculate_grade(newMarks)

            print("Marks Updated Successfully!!")

        else:
            print("Student Not Found!")

    # Delete Student
    def deleteStudent(self):

        roll = int(input("Enter Roll Number : "))

        if roll in self.students:

            del self.students[roll]

            print("Student Deleted Successfully!!")

        else:
            print("Student Not Found!")

    # View Students
    def viewStudents(self):

        if not self.students:
            print("No Students Found!")

        else:
            for roll, data in self.students.items():
                print("Roll :", roll)
                print("Name :", data["name"])
                print("Marks :", data["marks"])
                print("Grade :", data["grade"])
                print("------------------")

    # Exit App
    def exitApp(self):

        print("Thank You!")
        exit()


# Main Program

obj = StudentManagement()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. View Students")
    print("6. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        obj.addStudent()

    elif choice == 2:
        obj.searchStudent()

    elif choice == 3:
        obj.updateMarks()

    elif choice == 4:
        obj.deleteStudent()

    elif choice == 5:
        obj.viewStudents()

    elif choice == 6:
        obj.exitApp()

    else:
        print("Invalid Choice!")