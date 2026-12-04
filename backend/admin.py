from databases import SessionLocal
from models import Admin
from auth import get_password_hash

db = SessionLocal()

try:
    email = "admin@campusconnect.com"

    existing = db.query(Admin).filter(
        Admin.email == email
    ).first()

    if existing:
        print("Admin already exists!")
    else:
        admin = Admin(
            full_name="Campus Admin",
            email=email,
            password_hash=get_password_hash("Admin@12345")
        )

        db.add(admin)
        db.commit()

        print("Admin created successfully!")

finally:
    db.close()