import csv
import os
from datetime import date, timedelta

from workers.celery_app import celery
from models import db, Trek, Booking, User
from flask_mail import Message
from app import app, mail


@celery.task
def send_upcoming_trek_reminders():
    with app.app_context():
        tomorrow = date.today() + timedelta(days=1)

        treks = Trek.query.filter_by(start_date=tomorrow).all()

        reminders = []

        for trek in treks:
            bookings = Booking.query.filter_by(
                trek_id=trek.trek_id,
                booking_status="confirmed"
            ).all()

            for booking in bookings:
                user = User.query.get(booking.user_id)

                if user:
                    msg = Message(
                        subject="Upcoming Trek Reminder",
                        recipients=[user.email]
                    )

                    msg.body = f"""
Hello {user.full_name},

This is a reminder that your trek "{trek.name}" is scheduled for {trek.start_date}.

Please be prepared for your trek.

Thank you,
MAD2 Trekking Management
"""

                    mail.send(msg)

                    reminders.append({
                        "email": user.email,
                        "trek": trek.name,
                        "date": str(trek.start_date)
                    })

        return reminders

@celery.task
def generate_monthly_report():
    with app.app_context():
        today = date.today()
        first_day = today.replace(day=1)

        if first_day.month == 1:
            previous_month = 12
            year = first_day.year - 1
        else:
            previous_month = first_day.month - 1
            year = first_day.year

        previous_month_start = date(year, previous_month, 1)

        treks = Trek.query.filter(
            Trek.start_date >= previous_month_start,
            Trek.start_date < first_day
        ).all()

        number_of_participants = 0
        trek_counts = []

        for trek in treks:
            participant_count = Booking.query.filter_by(
                trek_id=trek.trek_id,
                booking_status="confirmed"
            ).count()

            number_of_participants += participant_count

            trek_counts.append({
                "trek": trek.name,
                "participants": participant_count
            })

        trek_counts.sort(
            key=lambda x: x["participants"],
            reverse=True
        )

        popular_treks = trek_counts[:5]

        reports_directory = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "reports"
        )

        os.makedirs(reports_directory, exist_ok=True)

        filename = f"monthly_report_{year}_{previous_month:02d}.html"
        filepath = os.path.join(reports_directory, filename)

        with open(filepath, "w", encoding="utf-8") as html_file:

            html_file.write(f"""
<!DOCTYPE html>
<html>
<head>
    <title>Monthly Trekking Report</title>
</head>

<body>

    <h1>Monthly Trekking Activity Report</h1>

    <p>
        <strong>Month:</strong> {previous_month}/{year}
    </p>

    <h2>Summary</h2>

    <p>
        <strong>Number of treks conducted:</strong>
        {len(treks)}
    </p>

    <p>
        <strong>Number of participants:</strong>
        {number_of_participants}
    </p>

    <h2>Popular Treks</h2>

    <table border="1">
        <tr>
            <th>Trek</th>
            <th>Participants</th>
        </tr>
""")

            for trek in popular_treks:
                html_file.write(f"""
        <tr>
            <td>{trek["trek"]}</td>
            <td>{trek["participants"]}</td>
        </tr>
""")

            html_file.write("""
    </table>

</body>
</html>
""")

        return filepath


@celery.task
def export_trekking_history(user_id):
    with app.app_context():

        bookings = Booking.query.filter_by(
            user_id=user_id
        ).all()

        user = User.query.get(user_id)

        if user is None:
            return {
                "message": "User not found"
            }

        export_directory = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "exports"
        )

        os.makedirs(export_directory, exist_ok=True)

        filename = f"trekking_history_{user_id}.csv"
        filepath = os.path.join(export_directory, filename)

        # Create CSV
        with open(
            filepath,
            "w",
            newline="",
            encoding="utf-8"
        ) as csv_file:

            writer = csv.writer(csv_file)

            writer.writerow([
                "Booking ID",
                "Trek Name",
                "Location",
                "Start Date",
                "End Date",
                "Booking Status",
                "Payment Status"
            ])

            for booking in bookings:
                trek = booking.trek

                writer.writerow([
                    booking.booking_id,
                    trek.name,
                    trek.location,
                    trek.start_date,
                    trek.end_date,
                    booking.booking_status,
                    booking.payment_status
                ])

        # Send completion email
        msg = Message(
            subject="Your Trekking History Export is Ready",
            recipients=[user.email]
        )

        msg.body = f"""
Hello {user.full_name},

Your trekking history CSV export has been generated successfully.

Your export file is:

{filename}

Thank you,
MAD2 Trekking Management
"""

        mail.send(msg)

        return filepath