from typing import Any, Dict, List

from pydantic import BaseModel


class TopicStat(BaseModel):

    topic: str

    count: int


class ProblemAnalytics(BaseModel):

    username: str

    total_solved: int

    topics: List[TopicStat]

    difficulty: Dict[str, Any]