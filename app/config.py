import os

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "fitness_booking_secret_key_2026"
)

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60