from models import Teachers
from schemas import TeachersRequest
from sqlalchemy.orm import Session

def handle_get_all_teachers(db=Session):
    list_teacher_db = db.query(TeachersRequest).all()
    return list_teacher_db

def handle_search_teacher_specialization(search_specialization : str, db: Session):
    seacher_specialization_db = db.query(Teachers).filter(Teachers.specialization == search_specialization).first()
    return seacher_specialization_db

def handle_search_teacher(teacher_id : int, db : Session):
    seacher_teacher_db = db.query(Teachers).filter(Teachers.id == teacher_id).first()
    return seacher_teacher_db

def create_account_service(new_teacher : TeachersRequest ,db: Session):
    new_teacher_db = Teachers(
        full_name = new_teacher.full_name,
        specialization = new_teacher.specialization,
        email = new_teacher.email,
        experience_years = new_teacher.experience_years
    )
    db.add(new_teacher_db)
    db.commit()
    db.refresh(new_teacher_db)
    return new_teacher_db

