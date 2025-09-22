from app.database import SessionLocal
from app.models.auth import User
from passlib.hash import bcrypt
db = SessionLocal()
admin = User(
    username="balu", 
    email="balu@gmail.com", 
    password=bcrypt.hash("balu@123"), 
    role="admin",
    points=0
)
db.add(admin)
db.commit()
db.close()
print("✅ Admin created successfully!")