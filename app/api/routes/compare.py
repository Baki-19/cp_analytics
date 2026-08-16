from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.services.analytics_service import (
    calculate_analytics
)


router = APIRouter()


@router.get(
    "/api/compare/"
    "{username1}/{username2}"
)
def compare_profiles(
    username1: str,
    username2: str,
    db: Session = Depends(get_db)
):

    user1 = calculate_analytics(
        username1,
        db,
    )


    user2 = calculate_analytics(
        username2,
        db,
    )


    if user1 is None:

        raise HTTPException(
            status_code=404,
            detail=(
                f"Codechef user "
                f"'{username1}' not found"
            )
        )


    if user2 is None:

        raise HTTPException(
            status_code=404,
            detail=(
                f"Codechef user "
                f"'{username2}' not found"
            )
        )


    return {

        "user1": user1,

        "user2": user2

    }