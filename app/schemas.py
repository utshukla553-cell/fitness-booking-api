from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
   


class FitnessClassCreate(BaseModel):
    name: str
    instructor: str
    date_time: datetime
    total_slots: int


class FitnessClassResponse(BaseModel):
    id: int
    name: str
    instructor: str
    date_time: datetime
    total_slots: int
    available_slots: int

    class Config:
        from_attributes = True


class BookingCreate(BaseModel):
    class_id: int


class BookingResponse(BaseModel):
    id: int
    class_id: int

    class Config:
        from_attributes = True
    class BookingCreate(BaseModel):
     class_id: int


class BookingDetailResponse(BaseModel):
    id: int
    user_id: int
    class_id: int

class Config:
    from_attributes = True