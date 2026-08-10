# Trekking Management Application

A web-based trekking management system developed as part of the IIT Madras Modern Application Development II (MAD2) project.

The application provides separate functionality for **Administrators, Trek Staff, and Trekkers**. It supports trek management, trek bookings, staff management, booking management, Redis caching, Celery background tasks, email notifications, CSV exports, and report generation.

---

## 1. Project Overview

The application follows a:

**Flask REST API + Vue.js frontend** architecture.

### Backend

The Flask backend provides:

* REST APIs
* JWT authentication
* Role-based authorization
* Database management using SQLAlchemy
* Redis caching
* Celery background task processing
* Email notification functionality
* Report generation
* CSV export

### Frontend

The Vue.js frontend provides separate interfaces for:

* Admin
* Trek Staff
* Trekker

The frontend communicates with the Flask backend using REST APIs.

---

## 2. Main Features

### Authentication and Authorization

* User registration
* User login
* JWT-based authentication
* Role-based access control
* Separate dashboards for Admin, Trek Staff, and Trekker

### Admin

* View dashboard statistics
* Create, update, search, and delete treks
* Assign treks to trek staff
* Create and manage trek staff
* Activate/deactivate staff accounts
* View and manage trekker accounts
* Activate/deactivate trekker accounts
* Search treks, staff, users, and bookings
* View bookings
* Update payment status
* Generate monthly reports

### Trek Staff

* View assigned treks
* View registered trekkers
* Update available trek slots
* Update trek progress/status
* View trek participants
* Update booking status

### Trekker

* View available treks
* Search and filter treks
* Book a trek
* View bookings
* Cancel bookings
* Rebook a previously cancelled trek
* View completed trekking history
* Export trekking history as CSV
* Update profile information

### Background Processing

* Monthly report generation using Celery
* Trekking history CSV export using Celery
* Scheduled upcoming trek reminders using Celery Beat
* Email notifications through MailHog during development

### Caching

Redis is used to cache frequently requested data such as:

* Available treks
* Trek staff dashboard information

---

## 3. Technologies Used

| Technology / Library | Purpose                                        |
| -------------------- | ---------------------------------------------- |
| Python               | Backend programming language                   |
| Flask                | Backend web framework and REST API development |
| Flask-JWT-Extended   | JWT authentication and authorization           |
| SQLAlchemy           | ORM and database interaction                   |
| SQLite               | Relational database                            |
| Vue.js               | Frontend framework                             |
| JavaScript           | Frontend logic and API interaction             |
| CSS                  | Frontend styling                               |
| Axios                | Communication between Vue and Flask APIs       |
| Redis                | Application caching and Celery message broker  |
| Celery               | Background/asynchronous task processing        |
| Celery Beat          | Scheduled background tasks                     |
| MailHog              | Local email testing                            |
| Werkzeug             | Password hashing and security utilities        |

---

# 4. Project Structure

```text
trekking-management-app-mad2/
│
├── backend/
│   ├── api/
│   ├── workers/
│   ├── models.py
│   ├── app.py
│   ├── config.py
│   ├── cache.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── package-lock.json
│
├── .gitignore
└── README.md
```

---

# 5. Requirements

The following software should be installed before running the project:

* Python
* Node.js and npm
* Redis
* MailHog

The project uses a Python virtual environment for backend dependencies.

---

# 6. First-Time Backend Setup

Open **PowerShell** in the project folder.

### Create the virtual environment

```powershell
py -m venv venv
```

### Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Python dependencies

```powershell
pip install -r backend\requirements.txt
```

The virtual environment only needs to be created once.

---

# 7. Running the Backend

Every time you start working on the project, activate the existing virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Then start Flask:

```powershell
cd backend
python app.py
```

---

# 8. Running the Frontend

Open a separate terminal.

Navigate to the frontend:

```powershell
cd frontend
```

Install frontend dependencies if required:

```powershell
npm install
```

Start the Vue development server:

```powershell
npm run dev
```

---

# 9. Redis

Redis is used for:

1. Application caching
2. Communication between Flask/Celery and background workers

If Redis is installed through Ubuntu/WSL, start it using:

```bash
sudo service redis-server start
```

Check whether Redis is running:

```bash
redis-cli ping
```

Expected output:

```text
PONG
```

Redis does not need to be reinstalled every day.

---

# 10. Celery Worker

The Celery worker executes background tasks such as:

* Monthly report generation
* Trekking history CSV export
* Other asynchronous tasks

First activate the Python virtual environment and navigate to the backend:

```powershell
.\venv\Scripts\Activate.ps1
cd backend
```

Start the Celery worker:

```powershell
celery -A workers.celery_app:celery worker --loglevel=info --pool=solo
```

Keep this terminal running while background tasks are being executed.

---

# 11. Celery Beat

Celery Beat is used for scheduled tasks, such as upcoming trek reminders.

Open another terminal and run:

```powershell
.\venv\Scripts\Activate.ps1
cd backend
```

Then start Celery Beat:

```powershell
celery -A workers.celery_app:celery beat --loglevel=info
```

Keep this terminal running when scheduled tasks are required.

---

# 12. MailHog

MailHog is used for testing emails locally without sending real emails.

Start MailHog from the environment where it is installed.

For the current setup:

```bash
~/go/bin/MailHog
```

MailHog provides a web interface at:

```text
http://localhost:8025
```

Open the address in a browser to view emails generated by the application.

---

# 13. Recommended Development Setup

For the complete application, several terminals may be required.

### Terminal 1 — Redis

```bash
sudo service redis-server start
```

### Terminal 2 — MailHog

```bash
~/go/bin/MailHog
```

### Terminal 3 — Celery Worker

```powershell
.\venv\Scripts\Activate.ps1
cd backend
celery -A workers.celery_app:celery worker --loglevel=info --pool=solo
```

### Terminal 4 — Celery Beat

```powershell
.\venv\Scripts\Activate.ps1
cd backend
celery -A workers.celery_app:celery beat --loglevel=info
```

### Terminal 5 — Flask Backend

```powershell
.\venv\Scripts\Activate.ps1
cd backend
python app.py
```

### Terminal 6 — Vue Frontend

```powershell
cd frontend
npm run dev
```

---

# 14. Manually Triggering Trek Reminders

The upcoming trek reminder task can also be triggered manually for testing.

From the backend environment:

```python
from workers.tasks import send_upcoming_trek_reminders

send_upcoming_trek_reminders()
```

This can be useful when testing email notifications without waiting for the scheduled execution time.

---

# 15. Important Daily Workflow

The virtual environment does **not** need to be recreated every day.

Do **not** run:

```powershell
py -m venv venv
```

again unless the virtual environment has been deleted or needs to be recreated.

Similarly, Python packages and Redis do not normally need to be installed again every day.

Usually, the workflow is:

1. Activate the existing virtual environment.
2. Start Redis.
3. Start MailHog when email testing is required.
4. Start the Flask backend.
5. Start the Vue frontend.
6. Start the Celery worker when background tasks are required.
7. Start Celery Beat when scheduled tasks are required.

---

# 16. API Architecture

The application exposes REST APIs under the `/api` prefix.

Major API groups include:

```text
/api/register
/api/login

/api/admin/...
/api/staff/...
/api/user/...
```

JWT authentication is used to protect authenticated endpoints, while role-based authorization ensures that users can access only the functionality appropriate to their role.

---

# 17. Background Task Architecture

The application uses the following flow for background tasks:

```text
Vue.js Frontend
       │
       ▼
Flask REST API
       │
       ▼
Celery Task
       │
       ▼
Redis Message Broker
       │
       ▼
Celery Worker
       │
       ▼
Task Execution
```

For scheduled tasks:

```text
Celery Beat
     │
     ▼
Redis
     │
     ▼
Celery Worker
     │
     ▼
Scheduled Task
```

---

# 18. Caching Architecture

Redis is also used as an application cache.

For example:

```text
Vue.js
   │
   ▼
Flask API
   │
   ▼
Check Redis Cache
   │
   ├── Cache Hit ──► Return cached data
   │
   └── Cache Miss
           │
           ▼
       Query SQLite
           │
           ▼
       Store in Redis
           │
           ▼
       Return data
```

This reduces repeated database queries for frequently accessed information.

---

# 19. Database

The application uses SQLite with SQLAlchemy.

Main database entities include:

* User
* Trek
* Booking
* StaffProfile

Important relationships include:

* One User can have many Bookings.
* One Trek can have many Bookings.
* One trek staff member can be assigned multiple Treks.
* A StaffProfile belongs to one staff User.

---

# 20. Security

The application uses:

* Password hashing using Werkzeug
* JWT access tokens
* Role-based authorization
* Protected API endpoints
* Account activation/deactivation
* Input validation

Passwords are stored as password hashes rather than plain-text passwords.

---

# 21. AI/LLM Declaration

AI was used for brainstorming application architecture, debugging errors, reviewing implementation approaches, and receiving code suggestions.

The final application was personally implemented, tested, integrated, and verified.

---

# 22. Project Objective

The primary objective of this project is to understand and implement a complete web application using a REST API backend and modern frontend framework, while also learning concepts such as:

* REST APIs
* JWT authentication
* Role-based authorization
* ORM and database relationships
* Frontend-backend communication
* Redis caching
* Asynchronous processing
* Celery workers
* Scheduled tasks
* Email notifications
* Report generation
* CSV export

---
