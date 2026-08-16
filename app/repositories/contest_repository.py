from sqlalchemy.orm import Session

from app.models.contest import ContestRating


def create_contest_rating(
    db: Session,
    user_id: int,
    contest_name: str,
    date: str,
    rating: int,
    rating_change: int,
    rank: int
):
    contest = ContestRating(
        user_id=user_id,
        contest_name=contest_name,
        date=date,
        rating=rating,
        rating_change=rating_change,
        rank=rank
    )

    db.add(contest)

    return contest
def delete_contest_ratings(db: Session, user_id: int):
    db.query(ContestRating).filter(
        ContestRating.user_id == user_id
    ).delete(synchronize_session=False)