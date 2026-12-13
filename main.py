import csv
import json
import os
def load_students(filename):
    if not os.path.exists(filename):
        return []
    if filename.endswith(".csv"):
        with open(filename,newline="") as f:
            return list(csv.DictReader(f))
    else:
        with open(filename) as f:
            try:
             return json.load(f)
            except json.JSONDecodeError:
             return []

def save_students(students, filename):
    if filename.endswith(".csv"):
        with open(filename, "w", newline="") as f:
            fieldnames = ["roll_number", "name", "age", "course", "marks"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(students)

    else:
        with open(filename, "w") as f:
            json.dump(students, f, indent=4)
            
def create_student(students, filename):
    roll_number = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")
    student = {
        "roll_number": roll_number,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }
    students.append(student)
    save_students(students, filename)
def read_students(students):
    if not students:
        print("No student records found!")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print("Roll Number:", student["roll_number"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Marks:", student["marks"])
        print("--------------------------")
def update_student(students, filename):
    roll_number = input("Enter Roll Number of the student to update: ")
    for student in students:
        if student["roll_number"] == roll_number:
            print("Student found. Enter new details:")
            student["name"] = input("Enter Name: ")
            student["age"] = input("Enter Age: ")
            student["course"] = input("Enter Course: ")
            student["marks"] = input("Enter Marks: ")
            print("Student record updated successfully!")
            return
    print("Student with Roll Number", roll_number, "not found.")
def delete_student(students, filename):
    roll_number = input("Enter Roll Number of the student to delete: ")
    for student in students:
        if student["roll_number"] == roll_number:
            students.remove(student)
            print("Student record deleted successfully!")
            return
    print("Student with Roll Number", roll_number, "not found.")
def main():
    print("=====STUDENT  RECORDMANAGEMENT SYSTEM=====")
    print("\nSelect Storage Format:")
    print("1. CSV")
    print("2. JSON")
    choise=input("Enter your choice:\n")
    if choise=="1":
        filename="students.csv"
        print("You have selected CSV format")
    elif choise=="2":
        filename="students.json"
        print("You have selected JSON format")
    else:
        print("Invalid choice. Please select either 1 or 2.")
        return
    students = load_students(filename)
    while True:
        print("\n===== CRUD OPERATIONS =====")
        print("1. Create Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
         create_student(students, filename)
        elif choice == "2":
         read_students(students)
        elif choice == "3":
         update_student(students, filename)
        elif choice == "4":
         delete_student(students, filename)
        elif choice == "5":
         print("Exiting program...")
         break

    else:
        print("Invalid choice! Try again.")
if __name__ == "__main__":
    main()