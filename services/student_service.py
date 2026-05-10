from app.student import Student
from utils.file_handler import save_data, load_data
from utils.validators import (
    validate_name,
    validate_email,
    validate_age,
    validate_course
)

def add_student(student_id, name, email, age, course):
    students = load_data()

    validated_name = validate_name(name)
    validated_email = validate_email(email)
    validated_age = validate_age(age)
    validated_course = validate_course(course)

    # check if student exits
    for s in students:
        if s['email'] == email:
            raise ValueError('Student already exists')
        
    new_student = Student(str(student_id), validated_name, validated_email, validated_age, validated_course)
    students.append(new_student.to_dict())

    save_data(students)
    return 'Student added successfully'

def get_all_students():
    record = load_data()

    if record == None or len(record) < 1:
        raise ValueError('No record found, please add record ')
    return record

def update_student(student_id, name, email, age, course):

    students = load_data()

    found = False

    for student in students:

        if str(student["student_id"]) == str(student_id):

            student["name"] = validate_name(name)
            student["email"] = validate_email(email)
            student["age"] = validate_age(age)
            student["course"] = validate_course(course)

            found = True
            break

    if not found:
        raise ValueError("Student not found")

    save_data(students)

    return "Student updated successfully"

def get_student(student_id):
    students = load_data()
    for student in students:
        if student['student_id'] == student_id:
            return student
    raise ValueError('Student record not found')

def delete_student(id):
    students = load_data()
    filtered_students= [s for s in students if s['student_id'] != str(id)]
    if len(filtered_students) == len(students):
        raise ValueError("Student not found")
    save_data(filtered_students)
    return 'Record deleted'
