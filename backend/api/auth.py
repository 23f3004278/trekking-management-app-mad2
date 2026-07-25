from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash , check_password_hash
from models import db, User
from flask_jwt_extended import create_access_token , jwt_required, get_jwt ,  get_jwt_identity

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    email = data.get("email")
    password = data.get("password")
    full_name = data.get("full_name")

    if not email or not password or not full_name:
        return jsonify({"message": "All fields are required"}), 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({"message": "Email already exists"}), 409

    new_user = User(
        email=email,
        password=generate_password_hash(password),
        full_name=full_name,
        role="trekker",
        user_status="active"
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "Registration successful"}), 201

@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    user = User.query.filter_by(email=email).first()

    if user is None:
        return jsonify({"message": "Invalid email or password"}), 401

    if not check_password_hash(user.password, password):
        return jsonify({"message": "Invalid email or password"}), 401

    if user.user_status != "active":
        return jsonify({"message": "Your account is inactive. Please contact the administrator."}), 403

    access_token = create_access_token(
        identity=str(user.user_id),
        additional_claims={"role": user.role}
    )

    if user.role == "admin":
        dashboard = "/admin-dashboard"
    elif user.role == "trek staff":
        dashboard = "/staff-dashboard"
    else:
        dashboard = "/trekker-dashboard"

    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "role": user.role,
        "dashboard": dashboard
    }), 200

@auth_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():

    claims = get_jwt()
    user_id = get_jwt_identity()

    return jsonify({
        "message": "Protected route accessed successfully",
        "user_id": user_id,
        "role": claims["role"]
    }), 200

@auth_bp.route("/admin", methods=["GET"])
@jwt_required()
def admin_dashboard():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    return jsonify({"message": "Welcome Admin"}), 200

@auth_bp.route("/staff", methods=["GET"])
@jwt_required()
def staff_dashboard():

    claims = get_jwt()

    if claims["role"] != "trek staff":
        return jsonify({"message": "Access denied"}), 403

    return jsonify({"message": "Welcome Trek Staff"}), 200


@auth_bp.route("/trekker", methods=["GET"])
@jwt_required()
def trekker_dashboard():

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    return jsonify({"message": "Welcome Trekker"}), 200