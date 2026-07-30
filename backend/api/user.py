from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from werkzeug.security import generate_password_hash

from models import db, User, Trek, Booking

user_bp = Blueprint("user", __name__)


@user_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    if user is None:
        return jsonify({
            "message": "User not found"
        }), 404

    total_bookings = Booking.query.filter_by(
        user_id=user_id
    ).count()

    completed_treks = (
        Booking.query.join(Trek)
        .filter(
            Booking.user_id == user_id,
            Trek.trek_status == "Completed"
        )
        .count()
    )

    upcoming_treks = (
        Booking.query.join(Trek)
        .filter(
            Booking.user_id == user_id,
            Trek.trek_status.in_(["Open", "Started", "Ongoing"])
        )
        .count()
    )

    return jsonify({
        "user_id": user.user_id,
        "full_name": user.full_name,
        "email": user.email,
        "total_bookings": total_bookings,
        "completed_treks": completed_treks,
        "upcoming_treks": upcoming_treks
    }), 200


@user_bp.route("/treks", methods=["GET"])
@jwt_required()
def get_available_treks():

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    treks = Trek.query.filter_by(
        trek_status="Open"
    ).filter(
        Trek.available_slots > 0
    ).all()

    trek_list = []

    for trek in treks:
        trek_list.append({
            "trek_id": trek.trek_id,
            "name": trek.name,
            "location": trek.location,
            "duration": trek.duration,
            "difficulty_level": trek.difficulty_level,
            "cost": trek.cost,
            "available_slots": trek.available_slots,
            "start_date": str(trek.start_date),
            "end_date": str(trek.end_date)
        })

    return jsonify(trek_list), 200


@user_bp.route("/treks/search", methods=["GET"])
@jwt_required()
def search_treks():

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    keyword = request.args.get("keyword")
    difficulty = request.args.get("difficulty")
    location = request.args.get("location")
    duration = request.args.get("duration")

    query = Trek.query.filter(
        Trek.trek_status == "Open",
        Trek.available_slots > 0
    )

    if keyword:
        query = query.filter(
            Trek.name.ilike(f"%{keyword}%")
        )

    if difficulty:
        query = query.filter(
            Trek.difficulty_level.ilike(f"%{difficulty}%")
        )

    if location:
        query = query.filter(
            Trek.location.ilike(f"%{location}%")
        )

    if duration:
        if duration.isdigit():
            query = query.filter(
                Trek.duration == int(duration)
            )
        else:
            return jsonify({
                "message": "Duration must be a number"
            }), 400

    treks = query.all()

    trek_list = []

    for trek in treks:
        trek_list.append({
            "trek_id": trek.trek_id,
            "name": trek.name,
            "location": trek.location,
            "duration": trek.duration,
            "difficulty_level": trek.difficulty_level,
            "cost": trek.cost,
            "available_slots": trek.available_slots,
            "start_date": str(trek.start_date),
            "end_date": str(trek.end_date)
        })

    return jsonify(trek_list), 200