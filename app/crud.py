# ./app/crud.py

from sqlalchemy.orm import Session
from app.models import Task
from app.schemas import TaskCreate, TaskUpdate
from typing import List, Optional

## CREATE TASK
def create_task(db: Session, task: TaskCreate) -> Task:
    """create a new task"""
    db_task = Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

## GET TASK
def get_task(db: Session, task_id: int) -> Optional[Task]:
    """get a task by id"""
    return db.query(Task).filter(Task.id == task_id, Task.is_active == True).first()

## GET TASKS
def get_tasks(db: Session, skip: int = 0, limit: int = 100) -> List[Task]:
    """get a list of tasks"""
    return db.query(Task).filter(Task.is_active == True).offset(skip).limit(limit).all()

## UPDATE TASK
def update_task(db: Session, task_id: int, task_update: TaskUpdate) -> Optional[Task]:
    """update a task"""
    db_task = get_task(db, task_id)
    if db_task:
        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_task, field, value)
        db.commit()
        db.refresh(db_task)
    return db_task

## DELETE TASK
def delete_task(db: Session, task_id: int) -> bool:
    """delete a task"""
    db_task = get_task(db, task_id)
    if db_task:
        db_task.is_active = False
        db.commit()
        return True
    return False
