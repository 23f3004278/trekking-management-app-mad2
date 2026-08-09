from flask import Flask
from config import Config
from models import db
from database.init_db import initialize_database
from flask_jwt_extended import JWTManager
from api.auth import auth_bp
from api.admin import admin_bp
from api.staff import staff_bp
from api.user import user_bp
from flask_cors import CORS
from flask_mail import Mail


app = Flask(__name__)
app.config.from_object(Config)

mail = Mail(app)

CORS(
    app,
    resources={r"/api/*": {"origins": "http://localhost:5173"}}
)

jwt = JWTManager(app)

db.init_app(app)

with app.app_context():
    initialize_database()

app.register_blueprint(auth_bp, url_prefix="/api")

app.register_blueprint(admin_bp, url_prefix="/api/admin")

app.register_blueprint(staff_bp, url_prefix="/api/staff")

app.register_blueprint(user_bp, url_prefix="/api/user")

@app.route("/")
def home():
    return "Hello MAD2"

@app.route("/admin-dashboard")
def admin_dashboard():
    return "Admin Dashboard"

@app.route("/staff-dashboard")
def staff_dashboard():
    return "Staff Dashboard"

@app.route("/trekker-dashboard")
def trekker_dashboard():
    return "Trekker Dashboard"


if __name__ == "__main__":
    app.run(debug=True)