from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routers import auth, classes, bookings


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Fitness Booking API",
    description="Backend Developer Intern Assignment",
    version="1.0.0"
)


# Routers
app.include_router(auth.router)
app.include_router(classes.router)
app.include_router(bookings.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Fitness Booking API",
        "developer": "Uttam Shukla",
        "status": "Running Successfully"
    }