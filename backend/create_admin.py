import os
from datetime import datetime, timezone
from getpass import getpass

from flask import Flask
from flask_pymongo import PyMongo
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config["MONGO_URI"] = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017/SwiftWash"
)

mongo = PyMongo(app)
bcrypt = Bcrypt(app)


def create_admin():
    email = "admin@swiftwash.com"

    existing_admin = mongo.db.users.find_one({"email": email})

    if existing_admin:
        print("Admin account already exists.")
        return

    password = getpass("Enter admin password: ")
    confirm_password = getpass("Confirm admin password: ")

    if not password:
        print("Password cannot be empty.")
        return

    if password != confirm_password:
        print("Passwords do not match.")
        return

    now = datetime.now(timezone.utc)

    admin = {
        "role": "admin",
        "name": "SwiftWash Admin",
        "email": email,
        "passwordHash": bcrypt.generate_password_hash(
            password
        ).decode("utf-8"),
        "isActive": True,
        "createdAt": now,
        "updatedAt": now
    }

    mongo.db.users.insert_one(admin)

    print("Admin account created successfully!")
    print("Email:", email)


if __name__ == "__main__":
    with app.app_context():
        create_admin()