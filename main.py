import json
import os

if not os.path.exists("s.json"):
    with open("s.json", 'w') as f:
        pass

def add_student(firstname, lastname, grade):
    if not firstname or not lastname:
        print("First name or last name not valid!")
        return
    try:
        with open("s.json", 'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
            new_student = {
            'firstname': firstname.capitalize(),
            'lastname': lastname.capitalize(),
            'grade': float(grade)
            }
            exists = False
            for item in data:
                if item['firstname'].lower() == new_student['firstname'].lower() and item['lastname'].lower() == new_student['lastname'].lower():
                    exists = True
                    print("Student already exists.")
            if not exists:
                data.append(new_student)
                print(f"Student '{firstname.capitalize()} {lastname.capitalize()}' with grade {grade} added successfully")
            with open("s.json", 'w') as f:
                json.dump(data, f, indent=4)
    except Exception as e:
        print(f"\nUnexpected Error: {str(e)}\n")

def list_students():
    try:
        with open("s.json", 'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
            if not data:
                print("No students found.")
            else:
                print("\nList of students:")
                for index, item in enumerate(data, start=1):
                    print(f"{index}- {item['firstname']} {item['lastname']}: {item['grade']}")
    except Exception as e:
        print(f"\nUnexcpected Error: {str(e)}\n")

def update_student(firstname, lastname, grade):
    try:
        with open("s.json", 'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
            found = False
            student = {
            'firstname': firstname.capitalize(),
            'lastname': lastname.capitalize(),
            'grade': float(grade)
                   }
            for item in data:
                if item['firstname'] == student['firstname'] and item['lastname'] == student['lastname']:
                    found = True
                    item['grade'] = grade
                    print(f"Student '{firstname.capitalize()} {lastname.capitalize()}' grade updated to {grade}.")
            if not found:
                print("Student not found.")
        with open("s.json", 'w') as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"\nUnexpected Error: {str(e)}\n")
    
def delete_student(firstname, lastname):
    try:
        with open("s.json", 'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
            found = False
            student = {
                'firstname': firstname.capitalize(),
                'lastname': lastname.capitalize()
                   }
            for item in data:
                if item['firstname'] == student['firstname'] and item['lastname'] == student['lastname']:
                    found = True
                    data.remove(item)
                    print(f"Student '{firstname.capitalize()} {lastname.capitalize()}' deleted successfully.")
            if not found:
                print("Student not found.")
        with open("s.json", 'w') as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"\nUnexpected Error: {str(e)}\n")

while True:
    print("""
_ Choose an option:
- 'a': To add a student.
- 'l': To display students.
- 'u': To update a student's grade.
- 'd': To remove a student.
- 'q': To quit.
""")
    
    choice = input("Option: ").strip().lower()

    while choice not in ['a', 'l', 'u', 'd', 'q']:
        print("Option not valid. Try again...")
        choice = input("Option: ").strip().lower()
    
    if choice == 'a':
        firstname = input("Student's first name: ").strip()
        lastname = input("Student's last name: ").strip()
        while True:
            try:
                grade = float(input(f"{firstname} {lastname}'s grade: "))
                if 0 <= grade <= 20:
                    break
                else:
                    print("\nThe grade should be between 0 and 20. Try again...")
            except ValueError:
                print("\nInvalid input. Try again...")
        add_student(firstname, lastname, grade)
    
    if choice == 'l':
        list_students()

    if choice == 'u':
        firstname = input("Student's first name: ").strip()
        lastname = input("Student's last name: ").strip()
        while True:
            try:
                grade = float(input(f"{firstname} {lastname}'s new grade: "))
                if 0 <= grade <= 20:
                    break
                else:
                    print("\nThe grade should be between 0 and 20.")
            except ValueError:
                print("Invalid input. Try again...")
        update_student(firstname, lastname, grade)
    
    if choice == 'd':
        firstname = input("Student's first name: ").strip()
        lastname = input("Student's last name: ").strip()
        delete_student(firstname, lastname)

    if choice == 'q':
        decision = input("Are you sure you want to quit? (Y/n): ").lower().strip()
        while decision not in ['y', 'n']:
            print("Option not valid. Try again ...")
            decision = input("Are you sure you want to quit? (Y/n): ").lower().strip()
        if decision == 'n':
            continue
        if decision == 'y':
            print("End of session.\n")
            break
