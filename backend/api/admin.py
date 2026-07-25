from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from models import User, Trek, Booking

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