from models import db, User
from werkzeug.security import generate_password_hash

def initialize_database():
    db.create_all()
    admin = User.query.filter_by(email ="admin@trekker.com").first()
    
    if admin is None:
            admin = User(
                email="admin@trekker.com",
                password=generate_password_hash("admin123"),
                full_name="Administrator",
                role="admin",
                user_status="active"
            )
    
            db.session.add(admin)
    staff = User.query.filter_by(email ="staff@trekker.com").first()
    
    if staff is None:
            staff = User(
                email="staff@trekker.com",
                password=generate_password_hash("staff123"),
                full_name="Default Trek Staff",
                role="trek staff",
                user_status="active"
            )
    
            db.session.add(staff)
    db.session.commit()
    print("Database initialized successfully.")
    