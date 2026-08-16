from typing import Optional

from pydantic import BaseModel


class ContestSummary(BaseModel):
    name: str
    rank: int
    rating_change: int


class Analytics(BaseModel):

    username: str

    current_rating: int
    max_rating: int
    contests_participated: int

    best_rank: Optional[int]
    average_rank: Optional[float]

    rating_increases: int
    rating_decreases: int

    recent_trend: str

    average_rating: Optional[float]
    rating_change_overall: Optional[int]
    rating_volatility: Optional[float]

    best_contest: Optional[ContestSummary]
    worst_contest: Optional[ContestSummary]