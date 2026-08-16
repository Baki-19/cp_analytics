from typing import List

from pydantic import BaseModel


class ContestRating(BaseModel):

    contest_name: str
    date: str
    rating: int
    rating_change: int
    rank: int


class Profile(BaseModel):

    platform: str

    username: str

    current_rating: int

    max_rating: int

    contests_participated: int

    rating_history: List[ContestRating]