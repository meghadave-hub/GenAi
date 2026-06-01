# from fastapi import FASTAPI
# from pydantic import BaseModel

# app = FastAPI()

# class Students(BaseModel):
#     name:str
#     Enrollment:int
#     course:str

# @app.post("/Poststudents/")
# def create_student(student: students):
#     stu.append(student.dict())
#     return{
#         "msg":"Student added successfully",
#         "data": stu
#     }


from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


stu = []

class Students(BaseModel):
    name: str
    Enrollment: int
    course: str

@app.post("/PostStudents/")
def create_student(student: Students):
    stu.append(student.dict())

    return {
        "msg": "Student added successfully",
        "data": stu
    }

@app.get("/getStudents/")
def get_student():
        return{
         "msg":"student data retrive successfully",
         "data" : stu
        }

@app.get("/getStudentsById/{Enrollment}")
def get_student_by_id(Enrollment: int):
    for student in stu:
        if student["Enrollment"] == Enrollment:
            return{
                "msg": "student data retrive successfully",
                "data": student
            }
    return{
        "msg": "student not found"
    }        

@app.put("/updateStudent/{Enrollment}")
def update_student(Enrollment: int, updated_student: Students):  
    for student in stu:
        if student["Enrollment"] == Enrollment:
           student["name"] = updated_student.name
           student["course"] = updated_student.course
           return{
            "msg": "student data updated succesfully",
            "data": student
           }
    return{
        "msg": "Student not found"
    }       


@app.delete("/deleteAllstudents/{Enrollment}")
def delete_student(Enrollment: int):
    for student in stu:
        if student["Enrollment"] == Enrollment:
            stu.remove(student)
            return{
                "msg":"student data deleted successfully",
                "data": stu
            }
    return{
        "msg": "Student not found"
    }        

@app.delete("/SoftDeleteStudent/{Enrollment}")
def soft_delete_student(Enrollment: int):
    for student in stu:
        if student["Enrollment"] == Enrollment:
            student[is_deleted]    