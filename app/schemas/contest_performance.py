from typing import List, Optional

from pydantic import BaseModel


class ContestPerformancePoint(BaseModel):

    contest_name: str

    date: str

    rating: float

    rating_change: Optional[float]

    rank: Optional[int]


class ContestPerformance(BaseModel):

    username: str

    total_contests: int

    best_rank: Optional[int]

    average_rank: Optional[float]

    best_rating: float

    highest_rating_gain: Optional[float]

    total_rating_gain: float

    positive_changes: int

    negative_changes: int

    rating_changes: List[
        ContestPerformancePoint
    ]