from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from database import get_db
from tasks import crud, schema

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", response_model=schema.TaskResponse)
def create_task(task: schema.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task.title, task.description)

@router.get("/", response_model=list[schema.TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
    return crud.get_all_tasks(db)

@router.get("/{task_id}", response_model=schema.TaskResponse)
def get_task(task_id: UUID, db: Session = Depends(get_db)):
    task = crud.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.patch("/{task_id}", response_model=schema.TaskResponse)
def update_task(task_id: UUID, data: schema.TaskUpdate, db: Session = Depends(get_db)):
    task = crud.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return crud.update_task(db, task, data.description, data.status)

@router.delete("/{task_id}")
def delete_task(task_id: UUID, db: Session = Depends(get_db)):
    task = crud.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    crud.delete_task(db, task)
    return {"message": "Task deleted successfully"}