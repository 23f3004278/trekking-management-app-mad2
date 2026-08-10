from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt
from models import db, User, Trek, Booking
from datetime import datetime
from werkzeug.security import generate_password_hash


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

@admin_bp.route("/treks/all", methods=["GET"])
@jwt_required()
def get_all_treks():
    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403
    
    treks = Trek.query.all()

    trek_list = []

    for trek in treks:
        trek_list.append({
            "trek_id": trek.trek_id,
            "name": trek.name,
            "duration": trek.duration,
            "cost": trek.cost,
            "available_slots": trek.available_slots,
            "difficulty_level": trek.difficulty_level,
            "location": trek.location,
            "trek_status": trek.trek_status,
            "start_date": str(trek.start_date),
            "end_date": str(trek.end_date),
            "staff_id": trek.staff_id
        })

    return jsonify(trek_list), 200


@admin_bp.route("/treks/<int:trek_id>", methods=["PUT"])
@jwt_required()
def update_trek(trek_id):

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    trek = Trek.query.get(trek_id)

    if trek is None:
        return jsonify({"message": "Trek not found"}), 404

    data = request.get_json()

    trek.name = data.get("name", trek.name)
    trek.duration = data.get("duration", trek.duration)
    trek.cost = data.get("cost", trek.cost)
    trek.available_slots = data.get("available_slots", trek.available_slots)
    trek.difficulty_level = data.get("difficulty_level", trek.difficulty_level)
    trek.location = data.get("location", trek.location)
    trek.trek_status = data.get("trek_status", trek.trek_status)

    if "start_date" in data:
        trek.start_date = datetime.strptime(
            data["start_date"], "%Y-%m-%d"
        ).date()

    if "end_date" in data:
        trek.end_date = datetime.strptime(
        data["end_date"], "%Y-%m-%d"
        ).date()

    if "staff_id" in data:

        staff = User.query.filter_by(
        user_id=data["staff_id"],
        role="trek staff",
        user_status="active"
        ).first()

        if staff is None:
            return jsonify({"message": "Invalid trek staff"}), 400

        trek.staff_id = data["staff_id"]
    db.session.commit()

    return jsonify({
        "message": "Trek updated successfully"
    }), 200

@admin_bp.route("/treks/<int:trek_id>", methods=["DELETE"])
@jwt_required()
def delete_trek(trek_id):
    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    trek = Trek.query.get(trek_id)

    if trek is None:
        return jsonify({"message": "Trek not found"}), 404

    db.session.delete(trek)
    db.session.commit()

    return jsonify({
        "message": "Trek deleted successfully"
    }), 200

@admin_bp.route("/staff", methods=["GET"])
@jwt_required()
def get_all_staff():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    staff_members = User.query.filter_by(role="trek staff").all()

    staff_list = []

    for staff in staff_members:
        staff_list.append({
            "user_id": staff.user_id,
            "full_name": staff.full_name,
            "email": staff.email,
            "user_status": staff.user_status
        })

    return jsonify(staff_list), 200

@admin_bp.route("/staff", methods=["POST"])
@jwt_required()
def create_staff():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    data = request.get_json()

    full_name = data.get("full_name")
    email = data.get("email")
    password = data.get("password")

    if not full_name or not email or not password:
        return jsonify({"message": "All fields are required"}), 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({"message": "Email already exists"}), 409

    new_staff = User(
        full_name=full_name,
        email=email,
        password=generate_password_hash(password),
        role="trek staff",
        user_status="active"
    )

    db.session.add(new_staff)
    db.session.commit()

    return jsonify({
        "message": "Staff created successfully"
    }), 201

@admin_bp.route("/staff/<int:user_id>", methods=["PUT"])
@jwt_required()
def update_staff(user_id):

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    staff = User.query.filter_by(
        user_id=user_id,
        role="trek staff"
    ).first()

    if staff is None:
        return jsonify({"message": "Staff not found"}), 404

    data = request.get_json()

    staff.full_name = data.get("full_name", staff.full_name)
    staff.email = data.get("email", staff.email)

    db.session.commit()

    return jsonify({
        "message": "Staff updated successfully"
    }), 200


@admin_bp.route("/staff/<int:user_id>/deactivate", methods=["PUT"])
@jwt_required()
def deactivate_staff(user_id):

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    staff = User.query.filter_by(
        user_id=user_id,
        role="trek staff"
    ).first()

    if staff is None:
        return jsonify({"message": "Staff not found"}), 404

    staff.user_status = "inactive"

    db.session.commit()

    return jsonify({
        "message": "Staff deactivated successfully"
    }), 200


@admin_bp.route("/staff/<int:user_id>/activate", methods=["PUT"])
@jwt_required()
def activate_staff(user_id):

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    staff = User.query.filter_by(
        user_id=user_id,
        role="trek staff"
    ).first()

    if staff is None:
        return jsonify({"message": "Staff not found"}), 404

    staff.user_status = "active"

    db.session.commit()

    return jsonify({
        "message": "Staff activated successfully"
    }), 200

@admin_bp.route("/users", methods=["GET"])
@jwt_required()
def get_all_users():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    users = User.query.filter_by(role="trekker").all()

    user_list = []

    for user in users:
        user_list.append({
            "user_id": user.user_id,
            "full_name": user.full_name,
            "email": user.email,
            "user_status": user.user_status
        })

    return jsonify(user_list), 200


@admin_bp.route("/users/<int:user_id>/deactivate", methods=["PUT"])
@jwt_required()
def deactivate_user(user_id):

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    user = User.query.filter_by(
        user_id=user_id,
        role="trekker"
    ).first()

    if user is None:
        return jsonify({"message": "User not found"}), 404

    user.user_status = "inactive"

    db.session.commit()

    return jsonify({
        "message": "User deactivated successfully"
    }), 200

@admin_bp.route("/users/<int:user_id>/activate", methods=["PUT"])
@jwt_required()
def activate_user(user_id):

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    user = User.query.filter_by(
        user_id=user_id,
        role="trekker"
    ).first()

    if user is None:
        return jsonify({"message": "User not found"}), 404

    user.user_status = "active"

    db.session.commit()

    return jsonify({
        "message": "User activated successfully"
    }), 200


@admin_bp.route("/treks/search", methods=["GET"])
@jwt_required()
def search_treks():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    keyword = request.args.get("keyword")

    if not keyword:
        return jsonify({"message": "Keyword is required"}), 400

    query = Trek.query
    
    if keyword.isdigit():
            query = query.filter(Trek.trek_id == int(keyword))
    else:
        query = query.filter(
                Trek.name.ilike(f"%{keyword}%")
            )
    
    treks = query.all()
    
    trek_list = []

    for trek in treks:
        trek_list.append({
            "trek_id": trek.trek_id,
            "name": trek.name,
            "location": trek.location,
            "difficulty_level": trek.difficulty_level,
            "trek_status": trek.trek_status
        })

    return jsonify(trek_list), 200

@admin_bp.route("/staff/search", methods=["GET"])
@jwt_required()
def search_staff():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    keyword = request.args.get("keyword")

    if not keyword:
        return jsonify({"message": "Keyword is required"}), 400
    
    query = User.query.filter_by(role = "trek staff")
    
    if keyword.isdigit():
        query = query.filter(User.user_id == int(keyword))
    else:
        query = query.filter(
                User.full_name.ilike(f"%{keyword}%")
            )
    
    staff_members = query.all()

    staff_list = []

    for staff in staff_members:
        staff_list.append({
            "user_id": staff.user_id,
            "full_name": staff.full_name,
            "email": staff.email,
            "user_status": staff.user_status
        })

    return jsonify(staff_list), 200

@admin_bp.route("/users/search", methods=["GET"])
@jwt_required()
def search_users():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    keyword = request.args.get("keyword")

    if not keyword:
        return jsonify({"message": "Keyword is required"}), 400

    query = User.query.filter_by(role = "trekker")

    if keyword.isdigit():
        query = query.filter(User.user_id == int(keyword))
    else:
        query = query.filter(
            User.full_name.ilike(f"%{keyword}%")
        )

    users = query.all()

    user_list = []

    for user in users:
        user_list.append({
            "user_id": user.user_id,
            "full_name": user.full_name,
            "email": user.email,
            "user_status": user.user_status
        })

    return jsonify(user_list), 200


@admin_bp.route("/bookings", methods=["GET"])
@jwt_required()
def get_all_bookings():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    bookings = Booking.query.all()

    booking_list = []

    for booking in bookings:

        booking_list.append({
            "booking_id": booking.booking_id,
            "user_id": booking.user.user_id,
            "trekker_name": booking.user.full_name,
            "trek_id": booking.trek.trek_id,
            "trek_name": booking.trek.name,
            "booking_date": str(booking.booking_timestamp),
            "booking_status": booking.booking_status,
            "payment_status": booking.payment_status,
            "trek_status": booking.trek.trek_status
        })

    return jsonify(booking_list), 200


@admin_bp.route("/bookings/search", methods=["GET"])
@jwt_required()
def search_bookings():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    keyword = request.args.get("keyword")

    if not keyword:
        return jsonify({"message": "Keyword is required"}), 400

    query = Booking.query.join(User).join(Trek)

    if keyword.isdigit():
        number = int(keyword)

        query = query.filter(
            (Booking.booking_id == number) |
            (Booking.user_id == number) |
            (Booking.trek_id == number)
        )

    else:
        query = query.filter(
            (User.full_name.ilike(f"%{keyword}%")) |
            (Trek.name.ilike(f"%{keyword}%")) |
            (Booking.booking_status.ilike(f"%{keyword}%")) |
            (Booking.payment_status.ilike(f"%{keyword}%"))
        )

    bookings = query.all()

    booking_list = []

    for booking in bookings:
        booking_list.append({
            "booking_id": booking.booking_id,
            "user_id": booking.user.user_id,
            "full_name": booking.user.full_name,
            "trek_id": booking.trek.trek_id,
            "trek_name": booking.trek.name,
            "booking_date": str(booking.booking_timestamp),
            "booking_status": booking.booking_status,
            "payment_status": booking.payment_status,
            "trek_status": booking.trek.trek_status
        })

    return jsonify(booking_list), 200

@admin_bp.route("/reports", methods=["GET"])
@jwt_required()
def get_reports():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    total_treks = Trek.query.count()

    open_treks = Trek.query.filter_by(
        trek_status="open"
    ).count()

    closed_treks = Trek.query.filter_by(
        trek_status="closed"
    ).count()

    total_users = User.query.filter_by(
        role="trekker"
    ).count()

    active_users = User.query.filter_by(
        role="trekker",
        user_status="active"
    ).count()

    inactive_users = User.query.filter_by(
        role="trekker",
        user_status="inactive"
    ).count()

    total_staff = User.query.filter_by(
        role="trek staff"
    ).count()

    active_staff = User.query.filter_by(
        role="trek staff",
        user_status="active"
    ).count()

    inactive_staff = User.query.filter_by(
        role="trek staff",
        user_status="inactive"
    ).count()

    total_bookings = Booking.query.count()

    return jsonify({
        "total_treks": total_treks,
        "open_treks": open_treks,
        "closed_treks": closed_treks,
        "total_users": total_users,
        "active_users": active_users,
        "inactive_users": inactive_users,
        "total_staff": total_staff,
        "active_staff": active_staff,
        "inactive_staff": inactive_staff,
        "total_bookings": total_bookings
    }), 200

@admin_bp.route("/reports/monthly", methods=["POST"])
@jwt_required()
def generate_monthly_report():

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({
            "message": "Access denied"
        }), 403

    from workers.tasks import generate_monthly_report as monthly_report_task

    task = monthly_report_task.delay()

    return jsonify({
        "message": "Monthly report generation started",
        "task_id": task.id
    }), 202


@admin_bp.route("/bookings/<int:booking_id>/payment", methods=["PUT"])
@jwt_required()
def update_payment_status(booking_id):

    claims = get_jwt()

    if claims["role"] != "admin":
        return jsonify({"message": "Access denied"}), 403

    booking = Booking.query.get(booking_id)

    if booking is None:
        return jsonify({
            "message": "Booking not found"
        }), 404

    if booking.payment_status == "paid":
        return jsonify({
            "message": "Payment is already marked as paid"
        }), 400

    booking.payment_status = "paid"

    db.session.commit()

    return jsonify({
        "message": "Payment marked as paid successfully"
    }), 200