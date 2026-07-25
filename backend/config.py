class Config:
    SECRET_KEY = "mad2-secret-key"
    SQLALCHEMY_DATABASE_URI = "sqlite:///trekker.sqlite3"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = "mad2-jwt-secret-key"