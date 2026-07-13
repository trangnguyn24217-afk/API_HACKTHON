from pydantic import BaseModel
from sqlalchemy import Column, String, Integer


class Teachers(BaseModel):
    __tablename__ = "teachers"
    id = Column(Integer, autoincrement=True, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False) 
    specialization = Column(String(100), nullable=False) # Chuyên môn
    email = Column(String(100), nullable=False)
    experience_years = Column(Integer, nullable=False) # Số năm kinh nghiệm

    