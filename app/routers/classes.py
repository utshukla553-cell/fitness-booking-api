
from datetime import timezone, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import FitnessClass, User
from app.schemas import (
    FitnessClassCreate,
    FitnessClassResponse
)
from app.auth import get_current_user


IST = timezone(
    timedelta(hours=5, minutes=30)
)


router = APIRouter(
    tags=["Classes"]
)


@router.post(
    "/classes",
    response_model=FitnessClassResponse
)
def create_class(
    fitness_class: FitnessClassCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    class_time = fitness_class.date_time

    # Convert incoming datetime to IST
    if class_time.tzinfo is None:
        class_time = class_time.replace(
            tzinfo=IST
        )
    else:
        class_time = class_time.astimezone(
            IST
        )

    new_class = FitnessClass(
        name=fitness_class.name,
        instructor=fitness_class.instructor,
        date_time=class_time,
        total_slots=fitness_class.total_slots,
        available_slots=fitness_class.total_slots
    )

    db.add(new_class)
    db.commit()
    db.refresh(new_class)

    return new_class


@router.get(
    "/classes",
    response_model=list[FitnessClassResponse]
)
def get_classes(
    db: Session = Depends(get_db)
):

    classes = db.query(
        FitnessClass
    ).all()

    return classes