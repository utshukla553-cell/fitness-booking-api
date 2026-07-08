from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Booking, FitnessClass, User
from app.schemas import BookingCreate, BookingDetailResponse
from app.auth import get_current_user


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


@router.post(
    "/",
    response_model=BookingDetailResponse
)
def create_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    fitness_class = db.query(FitnessClass).filter(
        FitnessClass.id == booking.class_id
    ).first()


    if not fitness_class:
        raise HTTPException(
            status_code=404,
            detail="Class not found"
        )


    if fitness_class.available_slots <= 0:
        raise HTTPException(
            status_code=400,
            detail="No slots available"
        )


    # Prevent duplicate booking
    existing_booking = db.query(Booking).filter(
        Booking.user_id == current_user.id,
        Booking.class_id == booking.class_id
    ).first()


    if existing_booking:
        raise HTTPException(
            status_code=400,
            detail="Already booked this class"
        )


    new_booking = Booking(
        class_id=booking.class_id,
        user_id=current_user.id
    )


    # Reduce available slots
    fitness_class.available_slots -= 1


    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)


    return new_booking



@router.get(
    "/",
    response_model=list[BookingDetailResponse]
)
def get_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id
    ).all()


    return bookings