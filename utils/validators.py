import re


# def validate_name(name):
#     """
#     Validate student name
#     """

#     name = name.strip()

#     if not name:
#         raise ValueError("Name cannot be empty")

#     if len(name) < 2:
#         raise ValueError("Name must be at least 2 characters")

#     # Only letters and spaces allowed
#     if not re.fullmatch(r"[A-Za-z\s]+", name):
#         raise ValueError(
#             "Name should contain only letters and spaces"
#         )

#     return name

import re


def validate_text_field(value, field_name):
    """
    Generic validator for text fields
    """

    value = " ".join(value.strip().split())

    if not value:
        raise ValueError(f"{field_name} cannot be empty")

    if len(value) < 2:
        raise ValueError(
            f"{field_name} must be at least 2 characters"
        )

    if not re.fullmatch(r"[A-Za-z-$\s]+", value):
        raise ValueError(
            f"{field_name} should contain only letters and spaces"
        )

    return value

def validate_name(name):
    return validate_text_field(name, "Name")


def validate_course(course):
    return validate_text_field(course, "Course")

def validate_email(email):
    """
    Validate email format
    """

    email = email.strip().lower()

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if not re.match(pattern, email):
        raise ValueError("Invalid email format")

    return email

def validate_age(age):
    """
    Validate and convert age
    """

    age = str(age).strip()

    if not age.isdigit():
        raise ValueError("Age must be a number")

    age = int(age)

    if age < 1 or age > 120:
        raise ValueError(
            "Age must be between 1 and 120"
        )

    return age