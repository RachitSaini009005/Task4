from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth import team_lead_required,team_lead_required
from app.services.Report import task_summary_report,trend_report,task_summary,workload_report,overdue_tasks

router = APIRouter()


@router.get("/reports/task-summary")
def task_summary_endpoint(
    db: Session = Depends(get_db),
    current_user=Depends(team_lead_required)
):

    return task_summary_report(db)


@router.get("/reports/workload")
def workload_report_endpoint(
    db: Session = Depends(get_db),
    current_user=Depends(team_lead_required)
):

    return workload_report(db)


@router.get("/reports/overdue")
def get_overdue_tasks(
    db: Session = Depends(get_db),
    current_user = Depends(team_lead_required)
):

    return overdue_tasks(db)


@router.get("/reports/trend")
def get_trend_report(
    db: Session = Depends(get_db),
    current_user = Depends(team_lead_required)
):

    return trend_report(db)