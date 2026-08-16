from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.contest_performance import (
    ContestPerformance
)

from app.services.contest_performance_service import (
    get_contest_performance
)


router = APIRouter()


@router.get(
    "/api/users/{username}/contest-performance",
    response_model=ContestPerformance
)
def contest_performance(
    username: str,
    db: Session = Depends(get_db)
):

    result = get_contest_performance(
        username,
        db
    )


    if result is None:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )


    return result