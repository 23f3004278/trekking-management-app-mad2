from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from werkzeug.security import generate_password_hash
from datetime import datetime
import json
from cache import redis_client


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
            Trek.trek_status == "completed"
        )
        .count()
    )

    upcoming_treks = (
        Booking.query.join(Trek)
        .filter(
            Booking.user_id == user_id,
            Trek.trek_status.in_(["open", "started", "ongoing"])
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

    cache_key = "available_treks"

    cached_treks = redis_client.get(cache_key)

    if cached_treks:
        print("Returning treks from Redis cache")

        return jsonify(
            json.loads(cached_treks)
        ), 200

    print("Cache miss - loading treks from database")

    treks = Trek.query.filter_by(
        trek_status="open"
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

    redis_client.setex(
        cache_key,
        60,
        json.dumps(trek_list)
    )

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
        Trek.trek_status == "open",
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


@user_bp.route("/bookings", methods=["POST"])
@jwt_required()
def book_trek():

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    user_id = int(get_jwt_identity())

    data = request.get_json()

    trek_id = data.get("trek_id")

    if trek_id is None:
        return jsonify({
            "message": "Trek ID is required"
        }), 400

    trek = Trek.query.get(trek_id)

    if trek is None:
        return jsonify({
            "message": "Trek not found"
        }), 404

    if trek.trek_status != "open":
        return jsonify({
            "message": "This trek is not open for booking"
        }), 400

    if trek.available_slots <= 0:
        return jsonify({
            "message": "No slots available"
        }), 400

    existing_booking = Booking.query.filter(
        Booking.user_id== user_id,
        Booking.trek_id== trek_id,
        Booking.booking_status != "cancelled"
    ).first()

    if existing_booking:
        return jsonify({
            "message": "You have already booked this trek"
        }), 400

    new_booking = Booking(
        user_id=user_id,
        trek_id=trek_id,
        booking_timestamp=datetime.utcnow(),
        booking_status="confirmed",
        payment_status="pending"
    )

    trek.available_slots -= 1

    db.session.add(new_booking)
    db.session.commit()

    return jsonify({
        "message": "Trek booked successfully",
        "booking_id": new_booking.booking_id
    }), 201


@user_bp.route("/bookings", methods=["GET"])
@jwt_required()
def get_bookings():

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    user_id = int(get_jwt_identity())

    bookings = Booking.query.filter_by(
        user_id=user_id
    ).all()

    booking_list = []

    for booking in bookings:

        booking_list.append({
            "booking_id": booking.booking_id,
            "trek_id": booking.trek.trek_id,
            "trek_name": booking.trek.name,
            "location": booking.trek.location,
            "start_date": str(booking.trek.start_date),
            "end_date": str(booking.trek.end_date),
            "trek_status": booking.trek.trek_status,
            "booking_status": booking.booking_status,
            "payment_status": booking.payment_status
        })

    return jsonify(booking_list), 200


@user_bp.route("/history", methods=["GET"])
@jwt_required()
def trekking_history():

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    user_id = int(get_jwt_identity())

    bookings = (
        Booking.query
        .join(Trek)
        .filter(
            Booking.user_id == user_id,
            Trek.trek_status == "completed"
        )
        .all()
    )

    history = []

    for booking in bookings:
        history.append({
            "booking_id": booking.booking_id,
            "trek_id": booking.trek.trek_id,
            "trek_name": booking.trek.name,
            "location": booking.trek.location,
            "start_date": str(booking.trek.start_date),
            "end_date": str(booking.trek.end_date),
            "booking_status": booking.booking_status,
            "payment_status": booking.payment_status
        })

    return jsonify(history), 200

@user_bp.route("/profile", methods=["PUT"])
@jwt_required()
def update_profile():

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    if user is None:
        return jsonify({
            "message": "User not found"
        }), 404

    data = request.get_json()

    new_name = data.get("full_name")
    new_email = data.get("email")
    new_password = data.get("password")

    if new_name:
        user.full_name = new_name

    if new_email:

        existing_user = User.query.filter(
            User.email == new_email,
            User.user_id != user_id
        ).first()

        if existing_user:
            return jsonify({
                "message": "Email already exists"
            }), 400

        user.email = new_email

    if new_password:
        user.password = generate_password_hash(new_password)

    db.session.commit()

    return jsonify({
        "message": "Profile updated successfully"
    }), 200

@user_bp.route("/bookings/<int:booking_id>", methods=["DELETE"])
@jwt_required()
def cancel_booking(booking_id):

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({"message": "Access denied"}), 403

    user_id = int(get_jwt_identity())

    booking = Booking.query.filter_by(
        booking_id=booking_id,
        user_id=user_id
    ).first()

    if booking is None:
        return jsonify({
            "message": "Booking not found"
        }), 404

    if booking.booking_status == "cancelled":
        return jsonify({
            "message": "Booking is already cancelled"
        }), 400

    if booking.trek.trek_status == "completed":
        return jsonify({
            "message": "completed treks cannot be cancelled"
        }), 400

    booking.booking_status = "cancelled"
    booking.payment_status = "refunded"

    booking.trek.available_slots += 1

    db.session.commit()

    return jsonify({
        "message": "Booking cancelled successfully"
    }), 200

@user_bp.route("/history/export", methods=["POST"])
@jwt_required()
def export_history():

    from workers.tasks import export_trekking_history

    claims = get_jwt()

    if claims["role"] != "trekker":
        return jsonify({
            "message": "Access denied"
        }), 403

    user_id = int(get_jwt_identity())

    task = export_trekking_history.delay(user_id)

    return jsonify({
        "message": "Trekking history export started",
        "task_id": task.id
    }), 202