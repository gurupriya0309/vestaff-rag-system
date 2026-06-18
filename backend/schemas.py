from typing import List

from pydantic import BaseModel


class AskRequest(BaseModel):
    query: str


class AskResponse(BaseModel):
    answer: str
    sources: List[str]
    latency_ms: float


class IngestResponse(BaseModel):
    message: str
    chunks_created: int


class AnalyticsResponse(BaseModel):
    total_queries: int
    average_latency_ms: float
    unanswered_queries: int
    most_frequent_questions: list


class QueryLogResponse(BaseModel):
    id: int
    question: str
    answer: str
    latency_ms: float
    answer_found: bool

    class Config:
        from_attributes = True