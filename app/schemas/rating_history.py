from datetime import date

from pydantic import BaseModel


class RatingHistoryPoint(BaseModel):
    contest_name: str
    date: date
    rating: int
    rating_change: int
    rank: int