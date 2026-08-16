from datetime import datetime

from sqlalchemy.orm import Session

from app.repositories.user_repository import (
    get_user_by_username,
    create_user,
    update_user
)

from app.repositories.contest_repository import (
    create_contest_rating,
    delete_contest_ratings
)

from app.services.platforms.registry import (
    get_platform
)


def normalize_date(date_value):

    if isinstance(
        date_value,
        (int, float)
    ):

        if date_value > 10_000_000_000:

            date_value /= 1000

        return datetime.fromtimestamp(
            date_value
        ).date().isoformat()

    return str(date_value)


def profile_to_dict(user):

    return {

        "platform":
            user.platform,

        "username":
            user.username,

        "current_rating":
            user.current_rating,

        "max_rating":
            user.max_rating,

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


def get_or_create_profile(
    username: str,
    db: Session,
    platform: str = "codechef"
):

    platform_service = get_platform(
        platform
    )


    existing_user = get_user_by_username(
        db,
        username,
        platform
    )

    if existing_user:
        return refresh_profile(
            username,
            db,
            platform
        )


    data = platform_service.normalize_profile(
        username
    )


    user = create_user(

        db=db,

        username=data["username"],

        current_rating=data[
            "current_rating"
        ],

        max_rating=data[
            "max_rating"
        ],

        contests_participated=data[
            "contests_participated"
        ],

        platform=platform
    )


    for contest in data[
        "rating_history"
    ]:

        create_contest_rating(

            db=db,

            user_id=user.id,

            contest_name=contest[
                "contest_name"
            ],

            date=normalize_date(
                contest["date"]
            ),

            rating=contest[
                "rating"
            ],

            rating_change=contest[
                "rating_change"
            ],

            rank=contest[
                "rank"
            ]
        )


    db.commit()


    return profile_to_dict(
        user
    )


def refresh_profile(
    username: str,
    db: Session,
    platform: str = "codechef"
):

    platform_service = get_platform(
        platform
    )


    user = get_user_by_username(
        db,
        username,
        platform
    )


    if user is None:

        return None


    data = platform_service.normalize_profile(
        username
    )


    update_user(

        user=user,

        current_rating=data[
            "current_rating"
        ],

        max_rating=data[
            "max_rating"
        ],

        contests_participated=data[
            "contests_participated"
        ]
    )


    delete_contest_ratings(
        db,
        user.id
    )


    for contest in data[
        "rating_history"
    ]:

        create_contest_rating(

            db=db,

            user_id=user.id,

            contest_name=contest[
                "contest_name"
            ],

            date=normalize_date(
                contest["date"]
            ),

            rating=contest[
                "rating"
            ],

            rating_change=contest[
                "rating_change"
            ],

            rank=contest[
                "rank"
            ]
        )


    db.commit()


    return profile_to_dict(
        user
    )