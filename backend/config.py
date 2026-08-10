from datetime import timedelta

class Config:
    SECRET_KEY = "mad2-secret-key"
    SQLALCHEMY_DATABASE_URI = "sqlite:///trekker.sqlite3"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = "mad2-jwt-secret-key"
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)

    CELERY_BROKER_URL = "redis://localhost:6379/0"
    CELERY_RESULT_BACKEND = "redis://localhost:6379/0"

    REDIS_URL = "redis://localhost:6379/0"

    MAIL_SERVER = "localhost"
    MAIL_PORT = 1025
    MAIL_USE_TLS = False
    MAIL_USE_SSL = False
    MAIL_USERNAME = None
    MAIL_PASSWORD = None
    MAIL_DEFAULT_SENDER = "mad2@localhost"

    