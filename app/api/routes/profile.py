from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.profile import Profile

from app.services.profile_service import (
    get_or_create_profile
)

from app.services.exceptions import (
    CodeChefUserNotFound,
    CodeChefProfileUnavailable,
    CodeChefRateLimited,
    CodeChefUnavailable
)


router = APIRouter()


@router.get(
    "/api/profile/{username}",
    response_model=Profile
)
def get_profile(
    username: str,
    db: Session = Depends(get_db)
):

    try:

        return get_or_create_profile(
            username,
            db
        )

    except CodeChefUserNotFound as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except CodeChefProfileUnavailable as error:

        raise HTTPException(
            status_code=403,
            detail=str(error)
        )

    except CodeChefRateLimited as error:

        raise HTTPException(
            status_code=429,
            detail=str(error)
        )

    except CodeChefUnavailable as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )