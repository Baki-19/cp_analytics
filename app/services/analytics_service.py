import statistics

from sqlalchemy.orm import Session

from app.repositories.user_repository import (
    get_user_by_username
)


def calculate_analytics(
    username: str,
    db: Session
):

    user = get_user_by_username(
        db,
        username,
        "codechef"
    )


    if user is None:

        return None


    contests = sorted(
        user.contest_ratings,
        key=lambda contest: contest.date
    )


    # =========================================
    # NO CONTEST DATA
    # =========================================

    if not contests:

        return {

            "platform":
                "codechef",

            "username":
                user.username,

            "current_rating":
                user.current_rating,

            "max_rating":
                user.max_rating,

            "contests_participated":
                0,

            "best_rank":
                None,

            "average_rank":
                None,

            "rating_increases":
                0,

            "rating_decreases":
                0,

            "recent_trend":
                "no data",

            "average_rating":
                None,

            "rating_change_overall":
                None,

            "rating_volatility":
                None,

            "best_contest":
                None,

            "worst_contest":
                None

        }


    # =========================================
    # RANK ANALYSIS
    # =========================================

    ranks = [

        contest.rank

        for contest in contests

        if contest.rank > 0

    ]


    best_rank = (

        min(ranks)

        if ranks

        else None

    )


    average_rank = (

        round(
            sum(ranks) / len(ranks),
            2
        )

        if ranks

        else None

    )


    # =========================================
    # RATING ANALYSIS
    # =========================================

    ratings = [

        contest.rating

        for contest in contests

    ]


    rating_changes = [

        contest.rating_change

        for contest in contests

    ]


    average_rating = (

        round(
            sum(ratings) / len(ratings),
            2
        )

        if ratings

        else None

    )


    rating_increases = sum(

        1

        for change in rating_changes

        if change > 0

    )


    rating_decreases = sum(

        1

        for change in rating_changes

        if change < 0

    )


    # =========================================
    # OVERALL RATING CHANGE
    # =========================================

    if len(ratings) >= 2:

        rating_change_overall = (
            ratings[-1] - ratings[0]
        )

    else:

        rating_change_overall = 0


    # =========================================
    # RATING VOLATILITY
    # =========================================

    non_zero_changes = [

        change

        for change in rating_changes

        if change != 0

    ]


    if len(non_zero_changes) >= 2:

        rating_volatility = round(

            statistics.pstdev(
                non_zero_changes
            ),

            2

        )

    elif len(non_zero_changes) == 1:

        rating_volatility = 0.0

    else:

        rating_volatility = 0.0


    # =========================================
    # RECENT TREND
    # =========================================

    recent_contests = contests[-5:]


    recent_changes = [

        contest.rating_change

        for contest in recent_contests

    ]


    recent_total = sum(
        recent_changes
    )


    if recent_total > 0:

        recent_trend = "improving"

    elif recent_total < 0:

        recent_trend = "declining"

    else:

        recent_trend = "stable"


    # =========================================
    # BEST CONTEST
    # =========================================

    positive_contests = [

        contest

        for contest in contests

        if contest.rating_change > 0

    ]


    if positive_contests:

        best = max(

            positive_contests,

            key=lambda contest:
                contest.rating_change

        )


        best_contest = {

            "name":
                best.contest_name,

            "rank":
                best.rank,

            "rating_change":
                best.rating_change

        }

    else:

        best_contest = None


    # =========================================
    # WORST CONTEST
    # =========================================

    negative_contests = [

        contest

        for contest in contests

        if contest.rating_change < 0

    ]


    if negative_contests:

        worst = min(

            negative_contests,

            key=lambda contest:
                contest.rating_change

        )


        worst_contest = {

            "name":
                worst.contest_name,

            "rank":
                worst.rank,

            "rating_change":
                worst.rating_change

        }

    else:

        worst_contest = None


    # =========================================
    # FINAL RESULT
    # =========================================

    return {

        "platform":
            "codechef",

        "username":
            user.username,

        "current_rating":
            user.current_rating,

        "max_rating":
            user.max_rating,

        "contests_participated":
            user.contests_participated,

        "best_rank":
            best_rank,

        "average_rank":
            average_rank,

        "rating_increases":
            rating_increases,

        "rating_decreases":
            rating_decreases,

        "recent_trend":
            recent_trend,

        "average_rating":
            average_rating,

        "rating_change_overall":
            rating_change_overall,

        "rating_volatility":
            rating_volatility,

        "best_contest":
            best_contest,

        "worst_contest":
            worst_contest

    }