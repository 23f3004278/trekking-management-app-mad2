from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    user_id = db.Column(db.Integer, primary_key = True)
    email = db.Column(db.String(255), unique = True, nullable = False)
    password = db.Column(db.String(255), nullable = False)
    full_name = db.Column(db.String(150), nullable = False)
    role = db.Column(db.String(70), nullable = False)
    user_status = db.Column(db.String(100), nullable = False)
    assigned_treks = db.relationship("Trek", back_populates="staff")
    user_bookings = db.relationship('Booking', back_populates='user')
    staff_profile = db.relationship('StaffProfile', back_populates='staff' , uselist = False)

class Trek(db.Model):
    trek_id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(120), nullable = False)
    duration = db.Column(db.Integer, nullable = False)
    cost = db.Column(db.Integer, nullable = False)
    available_slots = db.Column(db.Integer, nullable = False)
    staff_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable=False)
    staff = db.relationship('User', back_populates='assigned_treks')
    difficulty_level = db.Column(db.String(50), nullable = False)
    location = db.Column(db.String(200), nullable = False)
    trek_status = db.Column(db.String(100), nullable = False)
    start_date = db.Column(db.Date, nullable = False)
    end_date = db.Column(db.Date, nullable = False)
    trek_bookings = db.relationship('Booking' , back_populates = 'trek')

class Booking(db.Model):
    booking_id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable = False)
    trek_id = db.Column(db.Integer, db.ForeignKey('trek.trek_id'), nullable = False)
    booking_timestamp = db.Column(db.DateTime, nullable = False)
    booking_status = db.Column(db.String(80), nullable = False)
    payment_status = db.Column(db.String(50), nullable=False)
    user = db.relationship('User', back_populates='user_bookings')
    trek = db.relationship('Trek', back_populates='trek_bookings')

class StaffProfile(db.Model):
    profile_id = db.Column(db.Integer , primary_key = True)
    staff_id = db.Column(db.Integer , db.ForeignKey('user.user_id'), unique = True, nullable = False)
    phone = db.Column(db.String(10) , unique = True , nullable = False)
    experience = db.Column(db.Integer , nullable = False)
    bio = db.Column(db.String(500) , nullable =  True)
    staff = db.relationship('User', back_populates ='staff_profile')