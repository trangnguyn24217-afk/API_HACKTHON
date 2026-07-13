from fastapi import FastAPI, HTTPException, status, Depends
from database import Base, engine, get_database
from sqlalchemy.orm import Session
from schemas import TeachersRequest, GetAllTeachersResonse, SearchTeacherSpecializationResponse, SearchTeacherIdResponse
from service import handle_get_all_teachers, handle_search_teacher_specialization, handle_search_teacher
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Chương trình chạy thành công"
    }

@app.get("/teacher", response_model=GetAllTeachersResonse, status_code=status.HTTP_200_OK)
def get_all_teachers(db : Session = Depends(get_database)):
    list_teacher_db = handle_get_all_teachers(db=db)
    if list_teacher_db == "":
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Lỗi Server đã bị sập")
    return {
        "message" : "Đã lấy thành công danh sách",
        "data": list_teacher_db
    }

@app.get("/teacher/search?specialization={specialization_search}", response_model=SearchTeacherSpecializationResponse, status_code=status.HTTP_200_OK)
def search_teacher_specialization(specialization_search : str, db : Session = Depends(get_database)):
    search_teacher_db = handle_search_teacher_specialization(specialization_search=specialization_search, db=db)
    if not search_teacher_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tồn tại giáo viên có chuyên môn này")
    return {
        "message": "Đã tìm thấy tất cả các giáo viên có chuyên môn này",
        "data": search_teacher_db
    }

@app.get("/teacher/{teacher_id}", response_model=SearchTeacherIdResponse, status_code=status.HTTP_200_OK)
def search_teacher_id(teacher_id : int, db : Session = Depends(get_database)):
    search_teacher_db = handle_search_teacher(teacher_id=teacher_id, db=db)
    if not search_teacher_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy dữ liệu")
    return {
        "message": "Đã tìm thấy dữ liệu",
        "data": search_teacher_db
    }
