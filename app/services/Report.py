from sqlalchemy import func
from sqlalchemy.orm import Session
from datetime import datetime, timezone

from app.models.Tasks import Task


def task_summary_report(db):

    result = (
        db.query(
            Task.status,
            func.count(Task.id).label("count")
        )
        .group_by(Task.status)
        .all()
    )


    data = {
        "todo": 0,
        "inProgress": 0,
        "inReview": 0,
        "done": 0
    }


    for status, count in result:

        if status == "TODO":
            data["todo"] = count

        elif status == "IN_PROGRESS":
            data["inProgress"] = count

        elif status == "IN_REVIEW":
            data["inReview"] = count

        elif status == "DONE":
            data["done"] = count


    return {
        "success": True,
        "data": data,
        "message": "Task summary fetched successfully",
        "errors": []
    }



def workload_report(db: Session):

    workload = (
        db.query(
            User.id,
            User.first_name,
            User.last_name,
            func.count(TaskAssignee.task_id).label("total_tasks")
        )
        .join(
            TaskAssignee,
            User.id == TaskAssignee.user_id
        )
        .group_by(
            User.id,
            User.first_name,
            User.last_name
        )
        .all()
    )

    data = []

    for user in workload:

        data.append(
            {
                "user_id": user.id,
                "user_name": f"{user.first_name} {user.last_name}",
                "total_tasks": user.total_tasks
            }
        )

    return {
        "success": True,
        "data": data,
        "message": "Workload report fetched successfully",
        "errors": []
    }



def overdue_tasks(db: Session):

    current_time = datetime.now(timezone.utc)


    tasks = (
        db.query(Task)
        .filter(
            Task.due_date < current_time,
            Task.status != "Done"
        )
        .all()
    )


    return {
        "success": True,
        "data": tasks,
        "message": "Overdue tasks fetched successfully",
        "errors": []
    }


def trend_report(db: Session):

    # Created Tasks Trend
    created_tasks = (
        db.query(
            func.date(Task.created_at).label("date"),
            func.count(Task.id).label("created_count")
        )
        .group_by(
            func.date(Task.created_at)
        )
        .all()
    )


    # Completed Tasks Trend
    completed_tasks = (
        db.query(
            func.date(Task.updated_at).label("date"),
            func.count(Task.id).label("completed_count")
        )
        .filter(
            Task.status == "Done"
        )
        .group_by(
            func.date(Task.updated_at)
        )
        .all()
    )
# SELECT
#     DATE(created_at) AS date,
#     COUNT(id) AS created,
#     0 AS completed
# FROM tasks
# GROUP BY DATE(created_at)


# UNION ALL


# SELECT
#     DATE(updated_at) AS date,
#     0 AS created,
#     COUNT(id) AS completed
# FROM tasks
# WHERE status = 'Done'
# GROUP BY DATE(updated_at);

    trend = {}


    # Add Created Data
    for item in created_tasks:

        date = str(item.date)

        trend[date] = {
            "date": date,
            "created": item.created_count,
            "completed": 0
        }


    # Add Completed Data
    for item in completed_tasks:

        date = str(item.date)

        if date not in trend:

            trend[date] = {
                "date": date,
                "created": 0,
                "completed": item.completed_count
            }

        else:

            trend[date]["completed"] = item.completed_count



    return {
        "success": True,
        "data": list(trend.values()),
        "message": "Task trend fetched successfully",
        "errors": []
    }