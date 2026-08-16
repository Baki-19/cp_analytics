from sqlalchemy.orm import Session

from app.repositories.user_repository import (
    get_user_by_username
)


def get_contest_performance(
    username: str,
    db: Session
):

    user = get_user_by_username(
        db,
        username
    )

    if user is None:
        return None


    contests = list(
        user.contest_ratings
    )


    if not contests:

        return {
            "username": username,
            "total_contests": 0,
            "best_rank": None,
            "average_rank": None,
            "best_rating": user.max_rating or 0,
            "highest_rating_gain": None,
            "total_rating_gain": 0,
            "positive_changes": 0,
            "negative_changes": 0,
            "rating_changes": []
        }


    valid_ranks = [
        contest.rank
        for contest in contests
        if contest.rank is not None
    ]


    best_rank = (
        min(valid_ranks)
        if valid_ranks
        else None
    )


    average_rank = (round(
        sum(valid_ranks) / len(valid_ranks))
        if valid_ranks
        else None
    )


    rating_changes = [
        contest.rating_change
        for contest in contests
        if contest.rating_change is not None
    ]


    highest_rating_gain = (
        max(rating_changes)
        if rating_changes
        else None
    )


    total_rating_gain = sum(
        change
        for change in rating_changes
        if change > 0
    )


    positive_changes = sum(
        1
        for change in rating_changes
        if change > 0
    )


    negative_changes = sum(
        1
        for change in rating_changes
        if change < 0
    )


    performance_history = []


    for contest in contests:

        performance_history.append({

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

        })


    return {

        "username":
            username,

        "total_contests":
            len(contests),

        "best_rank":
            best_rank,

        "average_rank":
            round(
                average_rank,
                2
            )
            if average_rank is not None
            else None,

        "best_rating":
            user.max_rating or 0,

        "highest_rating_gain":
            highest_rating_gain,

        "total_rating_gain":
            total_rating_gain,

        "positive_changes":
            positive_changes,

        "negative_changes":
            negative_changes,

        "rating_changes":
            performance_history

    }