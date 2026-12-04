from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional
from datetime import date, datetime


# =====================================
# COMMON CONFIGURATION
# =====================================

class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# =====================================
# 1. STUDENT SCHEMAS
# =====================================

class StudentCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    department: Optional[str] = None
    study_year: Optional[str] = None


class StudentResponse(BaseSchema):
    student_id: int
    full_name: str
    email: EmailStr
    department: Optional[str] = None
    study_year: Optional[str] = None
    created_at: Optional[datetime] = None


# =====================================
# 2. ADMIN SCHEMAS
# =====================================

class AdminCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str


class AdminResponse(BaseSchema):
    admin_id: int
    full_name: str
    email: EmailStr
    created_at: Optional[datetime] = None


# =====================================
# 3. EVENT SCHEMAS
# =====================================

class EventCreate(BaseModel):
    title: str
    category: Optional[str] = None
    description: Optional[str] = None
    event_date: date
    venue: Optional[str] = None
    available_seats: Optional[int] = 0
    created_by: Optional[int] = None


class EventResponse(BaseSchema):
    event_id: int
    title: str
    category: Optional[str] = None
    description: Optional[str] = None
    event_date: date
    venue: Optional[str] = None
    available_seats: Optional[int] = 0
    created_by: Optional[int] = None
    created_at: Optional[datetime] = None


# =====================================
# 4. REGISTRATION SCHEMAS
# =====================================

class RegistrationCreate(BaseModel):
    student_id: int
    event_id: int


class RegistrationResponse(BaseSchema):
    registration_id: int
    student_id: int
    event_id: int
    registration_date: Optional[datetime] = None
    status: Optional[str] = "Registered"


# =====================================
# 5. ATTENDANCE SCHEMAS
# =====================================

class AttendanceCreate(BaseModel):
    registration_id: int
    attendance_status: Optional[str] = "Pending"


class AttendanceResponse(BaseSchema):
    attendance_id: int
    registration_id: int
    attendance_status: Optional[str] = "Pending"
    marked_at: Optional[datetime] = None


# =====================================
# 6. LOGIN SCHEMAS
# =====================================

class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    message: Optional[str] = None