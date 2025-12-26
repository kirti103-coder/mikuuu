from sqlalchemy.orm import Session
from tasks.model import Task, TaskStatus
from uuid import UUID


def create_task(db: Session, title: str, description: str | None):
    task = Task(title=title, description=description)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_all_tasks(db: Session):
    return db.query(Task).all()


def get_task_by_id(db: Session, task_id: UUID):
    return db.query(Task).filter(Task.id == task_id).first()


def update_task(
    db: Session,
    task: Task,
    description: str | None,
    status: TaskStatus | None
):
    if description is not None:
        task.description = description
    if status is not None:
        task.status = status

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task):
    db.delete(task)
    db.commit()

