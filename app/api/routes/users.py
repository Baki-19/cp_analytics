from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.repositories.user_repository import (
    get_user_by_username
)

from app.services.profile_service import (
    refresh_profile
)


router = APIRouter()


@router.get(
    "/api/users/{username}"
)
def get_user(
    username: str,
    db: Session = Depends(get_db)
):

    user = get_user_by_username(
        db,
        username
    )

    if user is None:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "username": user.username,
        "current_rating": user.current_rating,
        "max_rating": user.max_rating,
        "contests_participated":
            user.contests_participated,

        "rating_history": [
            {
                "contest_name":
                    contest.contest_name,

                "date":
                    contest.date,

                "rating":
                    contest.rating,

                "rating_change":
                    contest.rating_change,

                "rank":
                    contest.rank
            }

            for contest
            in user.contest_ratings
        ]
    }


@router.post(
    "/api/users/{username}/refresh"
)
def refresh_user(
    username: str,
    db: Session = Depends(get_db)
):

    data = refresh_profile(
        username,
        db
    )

    if data is None:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return data