from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.analytics import Analytics

from app.services.analytics_service import (
    calculate_analytics
)


router = APIRouter()


@router.get(
    "/api/users/{username}/analytics",
    response_model=Analytics
)
def get_analytics(
    username: str,
    db: Session = Depends(get_db)
):

    analytics = calculate_analytics(
        username,
        db
    )

    if analytics is None:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return analytics