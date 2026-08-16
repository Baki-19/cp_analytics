from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base


class ContestRating(Base):
    __tablename__ = "contest_ratings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    contest_name = Column(String, nullable=False)
    date = Column(String, nullable=False)
    rating = Column(Integer, nullable=False)
    rating_change = Column(Integer, nullable=False)
    rank = Column(Integer, nullable=False)

    user = relationship(
        "User",
        back_populates="contest_ratings"
    )