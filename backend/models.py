from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    Text,
    Float,
    Boolean,
    DateTime
)

from sqlalchemy.orm import declarative_base

Base = declarative_base()


class QueryLog(Base):

    __tablename__ = "query_logs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    question = Column(
        Text,
        nullable=False
    )

    answer = Column(
        Text,
        nullable=False
    )

    source_chunks = Column(
        Text,
        nullable=True
    )

    latency_ms = Column(
        Float,
        nullable=False
    )

    answer_found = Column(
        Boolean,
        nullable=False
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )