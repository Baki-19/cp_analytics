from sqlalchemy.orm import Session

from app.models.user import User


def get_user_by_username(
    db: Session,
    username: str,
    platform: str = "codechef"
):
    return (
        db.query(User)
        .filter(
            User.username == username,
            User.platform == platform
        )
        .first()
    )


def create_user(
    db: Session,
    username: str,
    current_rating: int,
    max_rating: int,
    contests_participated: int,
    platform: str = "codechef"
):

    user = User(
        username=username,
        platform=platform,
        current_rating=current_rating,
        max_rating=max_rating,
        contests_participated=contests_participated
    )

    db.add(user)

    db.flush()

    return user


def update_user(
    user: User,
    current_rating: int,
    max_rating: int,
    contests_participated: int
):

    user.current_rating = current_rating
    user.max_rating = max_rating
    user.contests_participated = contests_participated

    return user