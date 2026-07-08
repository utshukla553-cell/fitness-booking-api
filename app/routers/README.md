Fitness Booking API

A simple backend project made using FastAPI and SQLite for a fictional fitness studio. In this project users can sign up, log in and book fitness classes like Yoga, HIIT and Zumba.

Features
User Signup
User Login using JWT Authentication
Create Fitness Classes
View All Classes
Book Available Classes
View Own Bookings
Prevent Duplicate Booking
Available Slots are reduced after every successful booking
Swagger API Documentation
Tech Stack
Python
FastAPI
SQLite
SQLAlchemy
JWT Authentication
Uvicorn
Project Structure

app/

models.py
schemas.py
auth.py
database.py
config.py
main.py
routers/
auth.py
classes.py
bookings.py
Setup Instructions
Clone the repository

git clone <repository-link>

Create virtual environment

python -m venv venv

Activate virtual environment

Windows:

venv\Scripts\activate

Install dependencies

pip install -r requirements.txt

Run the server

uvicorn app.main --reload

Server will run on:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs

API Endpoints

Authentication

POST /signup
POST /login

Classes

GET /classes
POST /classes

Bookings

GET /bookings/
POST /bookings/

Sample Workflow
Create an account using Signup API.
Login and get JWT token.
Authorize from Swagger using the token.
Create fitness classes.
Book available classes.
View your own bookings.
Additional Functionality
Authentication is required for creating classes and bookings.
Same user cannot book the same class multiple times.
Available slots decrease after every booking.
User can only see his/her own bookings.