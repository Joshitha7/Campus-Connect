from typing import List

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from databases import engine, Base, get_db
from models import Student, Admin, Event, Registration, Attendance
from schemas import (
    StudentCreate,
    StudentResponse,
    AdminCreate,
    AdminResponse,
    EventCreate,
    EventResponse,
    RegistrationCreate,
    RegistrationResponse,
    AttendanceCreate,
    AttendanceResponse,
    LoginRequest,
    LoginResponse,
)
from auth import (
    get_password_hash,
    authenticate_user,
    create_access_token,
    verify_access_token,
)
bearer_scheme = HTTPBearer()


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

Base.metadata.create_all(bind=engine)


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="Campus Connect API",
    description="College Event Management System",
    version="1.0.0"
)


# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# JWT AUTHENTICATION
# ==========================================


def get_current_identity(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    payload = verify_access_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    email = payload.get("sub")
    role = payload.get("role")

    if not email or role not in ["student", "admin"]:
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication credentials"
        )

    if role == "student":
        user = db.query(Student).filter(
            Student.email == email
        ).first()
    else:
        user = db.query(Admin).filter(
            Admin.email == email
        ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return {"user": user, "role": role}


def get_current_student(
    identity: dict = Depends(get_current_identity)
):
    if identity["role"] != "student":
        raise HTTPException(
            status_code=403,
            detail="Student access required"
        )

    return identity["user"]


def get_current_admin(
    identity: dict = Depends(get_current_identity)
):
    if identity["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return identity["user"]


# ==========================================
# HOME ROUTE
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Welcome to Campus Connect API!",
        "status": "Running"
    }


# ==========================================
# DATABASE HEALTH CHECK
# ==========================================

@app.get("/api/health")
def database_health(db: Session = Depends(get_db)):

    try:
        from sqlalchemy import text

        db.execute(text("SELECT 1"))

        return {
            "status": "success",
            "message": "MySQL connected successfully!"
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# ==========================================
# STUDENT REGISTRATION
# ==========================================

@app.post(
    "/api/register/student",
    response_model=StudentResponse,
    status_code=201
)
def register_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    existing_student = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_student = Student(
        full_name=student.full_name,
        email=student.email,
        password_hash=get_password_hash(student.password),
        department=student.department,
        study_year=student.study_year
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# ==========================================
# STUDENT LOGIN
# ==========================================

@app.post(
    "/api/login/student",
    response_model=LoginResponse
)
def student_login(
    credentials: LoginRequest,
    db: Session = Depends(get_db)
):

    user = authenticate_user(
        db,
        credentials.email,
        credentials.password,
        "student"
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid student email or password"
        )

    access_token = create_access_token({
        "sub": user.email,
        "role": "student"
    })

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "message": "Student login successful"
    }


# ==========================================
# ADMIN LOGIN
# ==========================================

@app.post(
    "/api/login/admin",
    response_model=LoginResponse
)
def admin_login(
    credentials: LoginRequest,
    db: Session = Depends(get_db)
):

    user = authenticate_user(
        db,
        credentials.email,
        credentials.password,
        "admin"
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid admin email or password"
        )

    access_token = create_access_token({
        "sub": user.email,
        "role": "admin"
    })

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "message": "Admin login successful"
    }


# ==========================================
# GET LOGGED-IN STUDENT PROFILE
# ==========================================

@app.get(
    "/api/student/profile",
    response_model=StudentResponse
)
def student_profile(
    student: Student = Depends(get_current_student)
):
    return student


# ==========================================
# GET ALL STUDENTS (ADMIN ONLY)
# ==========================================

@app.get(
    "/api/students",
    response_model=List[StudentResponse]
)
def get_students(
    db: Session = Depends(get_db),
    admin: Admin = Depends(get_current_admin)
):

    return db.query(Student).all()


# ==========================================
# CREATE EVENT (ADMIN ONLY)
# ==========================================

@app.post(
    "/api/events",
    response_model=EventResponse,
    status_code=201
)
def create_event(
    event: EventCreate,
    db: Session = Depends(get_db),
    admin: Admin = Depends(get_current_admin)
):

    new_event = Event(
        title=event.title,
        category=event.category,
        description=event.description,
        event_date=event.event_date,
        venue=event.venue,
        available_seats=event.available_seats,
        created_by=admin.admin_id
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


# ==========================================
# GET ALL EVENTS
# ==========================================

@app.get(
    "/api/events",
    response_model=List[EventResponse]
)
def get_events(
    db: Session = Depends(get_db)
):

    return db.query(Event).order_by(
        Event.event_date.asc()
    ).all()


# ==========================================
# GET SINGLE EVENT
# ==========================================

@app.get(
    "/api/events/{event_id}",
    response_model=EventResponse
)
def get_event(
    event_id: int,
    db: Session = Depends(get_db)
):

    event = db.query(Event).filter(
        Event.event_id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return event


# ==========================================
# UPDATE EVENT (ADMIN ONLY)
# ==========================================

@app.put(
    "/api/events/{event_id}",
    response_model=EventResponse
)
def update_event(
    event_id: int,
    event_data: EventCreate,
    db: Session = Depends(get_db),
    admin: Admin = Depends(get_current_admin)
):

    event = db.query(Event).filter(
        Event.event_id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    event.title = event_data.title
    event.category = event_data.category
    event.description = event_data.description
    event.event_date = event_data.event_date
    event.venue = event_data.venue
    event.available_seats = event_data.available_seats

    db.commit()
    db.refresh(event)

    return event


# ==========================================
# DELETE EVENT (ADMIN ONLY)
# ==========================================

@app.delete("/api/events/{event_id}")
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    admin: Admin = Depends(get_current_admin)
):

    event = db.query(Event).filter(
        Event.event_id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    existing_registration = db.query(Registration).filter(
        Registration.event_id == event_id
    ).first()

    if existing_registration:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete an event with registrations"
        )

    db.delete(event)
    db.commit()

    return {"message": "Event deleted successfully"}


# ==========================================
# REGISTER FOR EVENT (STUDENT ONLY)
# ==========================================

@app.post(
    "/api/registrations",
    response_model=RegistrationResponse,
    status_code=201
)
def register_for_event(
    registration: RegistrationCreate,
    db: Session = Depends(get_db),
    student: Student = Depends(get_current_student)
):

    event = db.query(Event).filter(
        Event.event_id == registration.event_id
    ).with_for_update().first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    if event.available_seats <= 0:
        raise HTTPException(
            status_code=400,
            detail="No seats available"
        )

    existing_registration = db.query(Registration).filter(
        Registration.student_id == student.student_id,
        Registration.event_id == registration.event_id
    ).first()

    if existing_registration:
        raise HTTPException(
            status_code=400,
            detail="Already registered for this event"
        )

    new_registration = Registration(
        student_id=student.student_id,
        event_id=registration.event_id,
        status="Registered"
    )

    event.available_seats -= 1

    db.add(new_registration)
    db.commit()
    db.refresh(new_registration)

    return new_registration


# ==========================================
# GET ALL REGISTRATIONS (ADMIN ONLY)
# ==========================================

@app.get(
    "/api/registrations",
    response_model=List[RegistrationResponse]
)
def get_registrations(
    db: Session = Depends(get_db),
    admin: Admin = Depends(get_current_admin)
):

    return db.query(Registration).all()


# ==========================================
# GET STUDENT REGISTRATIONS
# ==========================================

@app.get(
    "/api/student/registrations",
    response_model=List[RegistrationResponse]
)
def get_my_registrations(
    db: Session = Depends(get_db),
    student: Student = Depends(get_current_student)
):

    return db.query(Registration).filter(
        Registration.student_id == student.student_id
    ).all()


# ==========================================
# MARK ATTENDANCE (ADMIN ONLY)
# ==========================================

@app.post(
    "/api/attendance",
    response_model=AttendanceResponse,
    status_code=201
)
def mark_attendance(
    attendance: AttendanceCreate,
    db: Session = Depends(get_db),
    admin: Admin = Depends(get_current_admin)
):

    registration = db.query(Registration).filter(
        Registration.registration_id == attendance.registration_id
    ).first()

    if not registration:
        raise HTTPException(
            status_code=404,
            detail="Registration not found"
        )

    existing_attendance = db.query(Attendance).filter(
        Attendance.registration_id == attendance.registration_id
    ).first()

    if existing_attendance:
        raise HTTPException(
            status_code=400,
            detail="Attendance already marked"
        )

    new_attendance = Attendance(
        registration_id=attendance.registration_id,
        attendance_status=attendance.attendance_status
    )

    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)

    return new_attendance


# ==========================================
# GET ALL ATTENDANCE RECORDS (ADMIN ONLY)
# ==========================================

@app.get(
    "/api/attendance",
    response_model=List[AttendanceResponse]
)
def get_attendance(
    db: Session = Depends(get_db),
    admin: Admin = Depends(get_current_admin)
):

    return db.query(Attendance).all()


# ==========================================
# SERVER START
# ==========================================

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )