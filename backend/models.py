from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Date,
    DateTime,
    ForeignKey,
    text
)
from sqlalchemy.orm import relationship
from databases import Base


# =====================================
# 1. STUDENT MODEL
# =====================================

class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    department = Column(String(50), nullable=True)
    study_year = Column(String(20), nullable=True)
    created_at = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    registrations = relationship(
        "Registration",
        back_populates="student"
    )


# =====================================
# 2. ADMIN MODEL
# =====================================

class Admin(Base):
    __tablename__ = "admins"

    admin_id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    events = relationship(
        "Event",
        back_populates="admin"
    )


# =====================================
# 3. EVENT MODEL
# =====================================

class Event(Base):
    __tablename__ = "events"

    event_id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(150), nullable=False)
    category = Column(String(50), nullable=True)
    description = Column(Text, nullable=True)
    event_date = Column(Date, nullable=False)
    venue = Column(String(150), nullable=True)
    available_seats = Column(Integer, server_default=text("0"))
    created_by = Column(
        Integer,
        ForeignKey("admins.admin_id"),
        nullable=True
    )
    created_at = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    admin = relationship(
        "Admin",
        back_populates="events"
    )

    registrations = relationship(
        "Registration",
        back_populates="event"
    )


# =====================================
# 4. REGISTRATION MODEL
# =====================================

class Registration(Base):
    __tablename__ = "registrations"

    registration_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    student_id = Column(
        Integer,
        ForeignKey("students.student_id"),
        nullable=False
    )

    event_id = Column(
        Integer,
        ForeignKey("events.event_id"),
        nullable=False
    )

    registration_date = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    status = Column(
        String(30),
        server_default=text("'Registered'")
    )

    student = relationship(
        "Student",
        back_populates="registrations"
    )

    event = relationship(
        "Event",
        back_populates="registrations"
    )

    attendance = relationship(
        "Attendance",
        back_populates="registration",
        uselist=False
    )


# =====================================
# 5. ATTENDANCE MODEL
# =====================================

class Attendance(Base):
    __tablename__ = "attendance"

    attendance_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    registration_id = Column(
        Integer,
        ForeignKey("registrations.registration_id"),
        unique=True,
        nullable=False
    )

    attendance_status = Column(
        String(30),
        server_default=text("'Pending'")
    )

    marked_at = Column(
        DateTime,
        nullable=True
    )

    registration = relationship(
        "Registration",
        back_populates="attendance"
    )