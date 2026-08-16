from sqlalchemy.orm import Session

from app.repositories.user_repository import (
    get_user_by_username
)


def get_rating_history(
    username: str,
    db: Session,
    platform: str = "codechef"
):

    user = get_user_by_username(
        db,
        username,
        platform
    )


    if user is None:

        return None


    contests = sorted(
        user.contest_ratings,
        key=lambda contest:
            contest.date
    )


    return [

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
        in contests

    ]