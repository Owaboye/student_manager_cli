from services.student_service import add_student, get_all_students, get_student, delete_student, update_student
from uuid import uuid7
def menu():
    print("\nStudent Manager")
    print("1. Add Student")
    print("2. View Students")
    print("3. Get student by ID")
    print("4. Delete student by ID")
    print("5. Update student")
    print("6. Exit")
   

def main():
    while True:
        menu()
        choice = input('Enter your choice ')

        if choice == '1':
            student_id =  str(uuid7())
            name = input("Name: ")
            email = input("email: ")
            age = input("Age: ")
            course = input("Course: ")

            try:
                result = add_student(student_id, name, email, age, course)
                print(result)
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == '2':
           try:
                students = get_all_students()
                for s in students:
                    print(s)
           except ValueError as e:
               print(f'Error {e}')
        elif choice == '3':
            try:
                id = input('Enter ID: ')
                result = get_student(id)
                print(result)
            except ValueError as e:
                print(f'Error: {e}')
        elif choice == '4':
            id = input('Enter ID: ')
            res = delete_student(id)
            print(res)
        elif choice == '5':
            student_id = input("Enter Student ID: ")
            name = input("New name: ")
            email = input("New email: ")
            course = input("New course: ")
            age = input("New age: ")

            try:
                result = update_student(
                    student_id,
                    name,
                    email,
                    age,
                    course
                )

                print(result)

            except ValueError as e:
                print(f"Error: {e}")
        
        elif choice == '6':
            print('Good Bye')
            break
        else:
            print('Invalid Selection')


if __name__ == '__main__':
    main()
