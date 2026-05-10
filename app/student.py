class Student:
    def __init__(self, student_id, name, email, age, course):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.age = age
        self.course = course
    
    def to_dict(self):
         return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
            "age": self.age,
            "course": self.course
        }