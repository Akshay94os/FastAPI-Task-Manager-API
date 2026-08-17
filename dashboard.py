from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models.task import Task
from app.models.user import User

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary")
def summary(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    tasks = db.query(Task).filter(Task.user_id == current_user.id).all()
    return {
        "total_tasks": len(tasks),
        "pending": sum(t.status == "pending" for t in tasks),
        "in_progress": sum(t.status == "in_progress" for t in tasks),
        "completed": sum(t.status == "completed" for t in tasks),
        "high_priority": sum(t.priority == "high" for t in tasks),
        "overdue": sum(t.due_date is not None and t.due_date < __import__("datetime").date.today() and t.status != "completed" for t in tasks)
    }

@router.get("/categories")
def categories(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    rows = db.query(Task.category, func.count(Task.id)).filter(Task.user_id == current_user.id).group_by(Task.category).all()
    return [{"category": name, "tasks": count} for name, count in rows]
