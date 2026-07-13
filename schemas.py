from pydantic import BaseModel, Field

class TeachersRequest(BaseModel):
    full_name : str = Field(..., min_length=0)
    specialization : str = Field(..., gt=3)
    email : str = Field(..., gt=3)
    experience_years : int = Field(..., gt=0)

class TeachersResponse(BaseModel):
    id : int
    full_name : str = Field(..., min_length=0)
    specialization : str = Field(..., gt=3)
    email : str = Field(..., gt=3)
    experience_years : int = Field(..., gt=0)

class GetAllTeachersResonse(BaseModel):
    message : str
    data : list[TeachersResponse]

class SearchTeacherSpecializationResponse(BaseModel):
    message : str
    data : TeachersResponse

class SearchTeacherIdResponse(BaseModel):
    message : str
    data : TeachersResponse
    
class CreateTeachersResponse(BaseModel):
    message : str
    data : TeachersResponse

