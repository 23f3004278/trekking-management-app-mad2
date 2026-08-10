from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from models import db, Trek, Booking

import json
from cache import redis_client

staff_bp = Blueprint("staff", __name__)

@staff_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():

    claims = get_jwt()

    if claims["role"] != "trek staff":
        return jsonify({"message": "Access denied"}), 403

    staff_id = int(get_jwt_identity())

    cache_key = f"staff_dashboard_{staff_id}"

    cached_data = redis_client.get(cache_key)

    if cached_data:
        print("Returning staff dashboard from Redis cache")
        return jsonify(json.loads(cached_data)), 200

    print("Cache miss - loading staff dashboard from database")

    assigned_treks = Trek.query.filter_by(
        staff_id=staff_id
    ).all()

    total_assigned = len(assigned_treks)

    registered_trekkers = 0
    trek_list = []

    for trek in assigned_treks:

        registered_count = Booking.query.filter(
            Booking.trek_id == trek.trek_id,
            Booking.booking_status != "cancelled"
        ).count()

        registered_trekkers += registered_count

        trek_list.append({
            "trek_id": trek.trek_id,
            "name": trek.name,
            "location": trek.location,
            "available_slots": trek.available_slots,
            "trek_status": trek.trek_status,
            "registered_trekkers": registered_count
        })

    result = {
        "assigned_treks": total_assigned,
        "registered_trekkers": registered_trekkers,
        "treks": trek_list
    }

    redis_client.setex(
        cache_key,
        60,
        json.dumps(result)
    )

    return jsonify(result), 200


@staff_bp.route("/treks/<int:trek_id>/slots", methods=["PUT"])
@jwt_required()
def update_slots(trek_id):
    claims = get_jwt()

    if claims["role"] != "trek staff":
        return jsonify({"message": "Access denied"}), 403

    staff_id = int(get_jwt_identity())

    trek = Trek.query.filter_by(
        trek_id=trek_id,
        staff_id=staff_id
    ).first()

    if trek is None:
        return jsonify({
            "message": "Trek not found or not assigned to you"
        }), 404

    data = request.get_json()

    available_slots = data.get("available_slots")

    if available_slots is None:
        return jsonify({
            "message": "Available slots are required"
        }), 400

    if available_slots < 0:
        return jsonify({
            "message": "Available slots cannot be negative"
        }), 400

    trek.available_slots = available_slots
    db.session.commit()

    redis_client.delete(f"staff_dashboard_{staff_id}")

    return jsonify({
        "message": "Available slots updated successfully"
    }), 200


@staff_bp.route("/treks/<int:trek_id>/participants", methods=["GET"])
@jwt_required()
def get_participants(trek_id):
    claims = get_jwt()

    if claims["role"] != "trek staff":
        return jsonify({"message": "Access denied"}), 403

    staff_id = int(get_jwt_identity())

    trek = Trek.query.filter_by(
        trek_id=trek_id,
        staff_id=staff_id
    ).first()

    if trek is None:
        return jsonify({
            "message": "Trek not found or not assigned to you"
        }), 404

    bookings = Booking.query.filter_by(
        trek_id=trek_id
    ).all()

    participant_list = []

    for booking in bookings:
        participant_list.append({
            "booking_id": booking.booking_id,
            "user_id": booking.user.user_id,
            "full_name": booking.user.full_name,
            "email": booking.user.email,
            "booking_date": str(booking.booking_timestamp),
            "booking_status": booking.booking_status,
            "payment_status": booking.payment_status,
            "trek_status": booking.trek.trek_status
        })

    return jsonify(participant_list), 200


@staff_bp.route("/treks/<int:trek_id>/progress", methods=["PUT"])
@jwt_required()
def update_trek_progress(trek_id):
    claims = get_jwt()

    if claims["role"] != "trek staff":
        return jsonify({"message": "Access denied"}), 403

    staff_id = int(get_jwt_identity())

    trek = Trek.query.filter_by(
        trek_id=trek_id,
        staff_id=staff_id
    ).first()

    if trek is None:
        return jsonify({
            "message": "Trek not found or not assigned to you"
        }), 404

    data = request.get_json()

    trek_status = data.get("trek_status")

    allowed_status = [
        "started",
        "ongoing",
        "completed",
        "open",
        "closed"
        ]

    if trek_status not in allowed_status:
        return jsonify({
            "message": "Invalid trek status"
        }), 400

    trek.trek_status = trek_status

    if trek_status == "completed":
        bookings = Booking.query.filter_by(
            trek_id=trek.trek_id
        ).all()

        for booking in bookings:
            if booking.booking_status != "cancelled":
                booking.booking_status = "completed"

    db.session.commit()

    redis_client.delete(f"staff_dashboard_{staff_id}")

    return jsonify({
        "message": "Trek status updated successfully"
    }), 200


@staff_bp.route("/bookings/<int:booking_id>/status", methods=["PUT"])
@jwt_required()
def update_booking_status(booking_id):

    claims = get_jwt()

    if claims["role"] != "trek staff":
        return jsonify({"message": "Access denied"}), 403

    staff_id = int(get_jwt_identity())

    booking = Booking.query.get(booking_id)

    if booking is None:
        return jsonify({
            "message": "Booking not found"
        }), 404

    if booking.trek.staff_id != staff_id:
        return jsonify({
            "message": "You are not allowed to manage this booking"
        }), 403

    data = request.get_json()

    booking_status = data.get("booking_status")

    if not booking_status:
        return jsonify({
            "message": "Booking status is required"
        }), 400

    allowed_status = [
        "pending",
        "confirmed",
        "cancelled",
        "completed"
    ]

    if booking_status not in allowed_status:
        return jsonify({
            "message": "Invalid booking status"
        }), 400

    booking.booking_status = booking_status

    db.session.commit()

    redis_client.delete(f"staff_dashboard_{staff_id}")

    return jsonify({
        "message": "Booking status updated successfully"
    }), 200

