from pydantic import BaseModel, EmailStr, Field
from typing import Optional
class Student(BaseModel):
    name: str = "Nida"
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0,lt=10, description="A decimal value representing  the cgpa of students.")

#new_student = {"name":"Nida"} one way of using name in new student obj.

new_student ={"age": 20 , "email": "nida@gmail.com", 'cgpa': 9}

Student = Student(**new_student)

# using pydantic to print student details.
print(Student.name, Student.age)


#using dictionary to print student details.
student_dict= dict (Student)
print(student_dict)


#using json print student details.
student_json = Student.model_dump_json()
print(student_json)