from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt
from models import db, User, Trek, Booking
from datetime import datetime

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    total_users = User.query.filter_by(role="trekker").count()
    total_staff = User.query.filter_by(role="trek staff").count()
    total_treks = Trek.query.count()
    total_bookings = Booking.query.count()

    return jsonify({
        "total_users": total_users,
        "total_staff": total_staff,
        "total_treks": total_treks,
        "total_bookings": total_bookings
    }), 200


@admin_bp.route("/treks", methods=["POST"])
@jwt_required()
def create_trek():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    data = request.get_json()

    name = data.get("name")
    duration = data.get("duration")
    cost = data.get("cost")
    available_slots = data.get("available_slots")
    difficulty_level = data.get("difficulty_level")
    location = data.get("location")
    trek_status = data.get("trek_status")
    start_date = data.get("start_date")
    end_date = data.get("end_date")
    staff_id = data.get("staff_id")
    try:
        start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
        end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
    except ValueError:
        return jsonify({"message": "Invalid date format. Use YYYY-MM-DD"}), 400
    if not all([
        name,
        duration,
        cost,
        available_slots,
        difficulty_level,
        location,
        trek_status,
        start_date,
        end_date,
        staff_id
    ]):
        return jsonify({"message": "All fields are required"}), 400
    staff = User.query.filter_by(
        user_id=staff_id,
        role="trek staff",
        user_status="active"
    ).first()

    if staff is None:
        return jsonify({"message": "Invalid trek staff"}), 400
    new_trek = Trek(
        name = name,
        duration = duration,
        cost = cost,
        available_slots = available_slots,
        staff_id = staff_id,
        difficulty_level = difficulty_level,
        location = location,
        trek_status = trek_status,
        start_date = start_date,
        end_date = end_date
    )

    db.session.add(new_trek)
    db.session.commit()

    return jsonify({
        "message": "Trek created successfully"
    }), 201