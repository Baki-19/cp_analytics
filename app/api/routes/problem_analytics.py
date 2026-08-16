from fastapi import APIRouter, HTTPException

from app.schemas.problem_analytics import ProblemAnalytics

from app.services.problem_analytics_service import (
    normalize_problem_stats
)

from app.services.exceptions import (
    CodeChefUserNotFound,
    CodeChefUnavailable
)


router = APIRouter()


@router.get(
    "/api/users/{username}/problem-analytics",
    response_model=ProblemAnalytics
)
def get_problem_analytics(
    username: str
):

    try:

        return normalize_problem_stats(
            username
        )

    except CodeChefUserNotFound as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except CodeChefUnavailable as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )