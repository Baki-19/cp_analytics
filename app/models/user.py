from sqlalchemy import Column, Integer, String, UniqueConstraint
from sqlalchemy.orm import relationship

from app.database.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    platform = Column(
        String,
        nullable=False,
        default="codechef",
        index=True
    )

    username = Column(
        String,
        nullable=False,
        index=True
    )

    current_rating = Column(Integer, default=0)

    max_rating = Column(Integer, default=0)

    contests_participated = Column(
        Integer,
        default=0
    )

    contest_ratings = relationship(
        "ContestRating",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        UniqueConstraint(
            "platform",
            "username",
            name="uq_platform_username"
        ),
    )