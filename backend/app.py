from flask import Flask
from config import Config
from models import db
from database.init_db import initialize_database


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    initialize_database()

@app.route("/")
def home():
    return "Hello MAD2"

if __name__ == "__main__":
    app.run(debug=True)