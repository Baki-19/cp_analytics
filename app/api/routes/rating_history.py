from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.rating_history import (
    RatingHistoryPoint
)

from app.services.rating_history_service import (
    get_rating_history
)


router = APIRouter()


@router.get(
    "/api/users/{username}/rating-history",
    response_model=list[RatingHistoryPoint]
)
def rating_history(
    username: str,
    db: Session = Depends(get_db)
):

    history = get_rating_history(
        username,
        db
    )

    if history is None:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return history