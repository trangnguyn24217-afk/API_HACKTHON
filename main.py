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

@app.post("/students", )
    

def create_account_service(new_account : CreateAccountRequest ,db: Session):
    new_account_db = AccountUserModel(
        account=new_account.account,
        password = new_account.password,
        email = new_account.email,
        is_active = new_account.is_active
    )
    db.add(new_account_db)
    db.commit()
    db.refresh(new_account_db)
    return new_account_db

def handle_get_all_account(db: Session):
    list_account_db = db.query(AccountUserModel).all()
    return list_account_db

def update_account_service(account_id : int, update_account : CreateAccountRequest ,db: Session):
    find_account_db = db.query(AccountUserModel).filter(AccountUserModel.id == account_id).first()
    if find_account_db:
        find_account_db.account = update_account.account
        find_account_db.password = update_account.password
        find_account_db.email = update_account.email
        find_account_db.is_active = update_account.is_active
        db.commit()
        db.refresh(find_account_db)
    return find_account_db

def delete_account_service(account_id: int, db: Session):
    find_account_db = db.query(AccountUserModel).filter(AccountUserModel.id == account_id).first()
    if find_account_db:
        db.delete(find_account_db)
        db.commit()
    return find_account_db

def handle_update_account_v2_service(account_id : int, account_update : UpdateAccountV2Request, db : Session):
    find_account_db = db.query(AccountUserModel).filter(AccountUserModel.id == account_id).first()
    
    if find_account_db:
        # Ép kiểu find_account về dict
        account_update_dict = account_update.model_dump(exclude_unset=True)
        for key, value in account_update_dict.items():
            setattr(find_account_db,key, value)
        db.commit()
        db.refresh(find_account_db)
    return find_account_db

# Sắp xếp
def handle_sort_by_id(db: Session):
    list_account = db.query(AccountUserModel).order_by(AccountUserModel.id.desc()).all()
    return list_account