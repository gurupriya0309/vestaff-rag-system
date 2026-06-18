from datetime import datetime

from sqlalchemy import func

from backend.models import QueryLog


def get_analytics(db):

    total_queries = (
        db.query(QueryLog)
        .count()
    )

    avg_latency = (
        db.query(
            func.avg(
                QueryLog.latency_ms
            )
        )
        .scalar()
    )

    unanswered = (
        db.query(QueryLog)
        .filter(
            QueryLog.answer_found == False
        )
        .count()
    )

    success_rate = 0

    if total_queries > 0:

        success_rate = round(
            (
                (total_queries - unanswered)
                / total_queries
            )
            * 100,
            2
        )

    today = datetime.utcnow().date()

    queries_today = (
        db.query(QueryLog)
        .filter(
            func.date(
                QueryLog.timestamp
            ) == today
        )
        .count()
    )

    frequent_questions = (
        db.query(
            QueryLog.question,
            func.count(
                QueryLog.question
            ).label("count")
        )
        .group_by(
            QueryLog.question
        )
        .order_by(
            func.count(
                QueryLog.question
            ).desc()
        )
        .limit(10)
        .all()
    )

    return {

        "total_queries":
            total_queries,

        "queries_today":
            queries_today,

        "average_latency_ms":
            round(avg_latency or 0, 2),

        "unanswered_queries":
            unanswered,

        "success_rate":
            success_rate,

        "most_frequent_questions":
            [
                {
                    "question": q,
                    "count": c
                }
                for q, c
                in frequent_questions
            ]
    }