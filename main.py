from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
app=FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]
class Student_schema(BaseModel):
    student_id :int=Field(description='Không được bỏ trống tên')
    courses_id: int=Field(description='Không được bỏ trống tên khóa học')

    



@app.post('/Student')
def add_student(student:Student_schema):
    for i in range(0,len(registrations)):
        if registrations[i]['student_id'] == student.student_id and registrations[i]['course_id']==student.courses_id:
            raise HTTPException(
                status_code=400,
                detail='Một sinh viên không được đăng kí trùng một khóa học'
            )
    
    count=0
    for i in range(0,len(registrations)):
            if student.courses_id == registrations[i]['course_id']:
                count +=1
                
    course=None    
    for i in range(0,len(courses)):
        if student.courses_id == courses[i]['id']:
            course=courses[i]
    
    if count >= course['capacity']:
        raise HTTPException(
            status_code=400,
            detail='Quá số lượng đăng kí'
        )
    
    new_regis={
        'id':len(registrations)+1,
        'student_id':student.student_id,
        'course_id':student.courses_id
    }
    registrations.append(new_regis)
    return{
        'message':'Thêm thành công',
        'data':registrations
    }
    