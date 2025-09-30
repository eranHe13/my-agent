# ./app/routers/tasks.py

#  tasks router

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import models, schemas
from app.db import get_db
import logging
logger = logging.getLogger("tasks")
router = APIRouter()

# create a new task
@router.post("/", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    category_id = None
    if task.category_name:
        category = db.query(models.Category).filter(models.Category.name == task.category_name).first()
        if not category:
            category = models.Category(name=task.category_name)
            db.add(category)
            db.commit()
            db.refresh(category)
        category_id = category.id

    db_task = models.Task(
        title=task.title,
        due_date=task.due_date,
        category_id=category_id
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task



@router.get("/", response_model=List[dict])
def list_tasks(db: Session = Depends(get_db)):
    tasks = db.query(models.Task).all()
    result = []
    for t in tasks:
        result.append({
            "id": t.id,
            "title": t.title,
            "due_date": t.due_date,
            "completed": t.completed,
            "created_at": t.created_at,
            "category_name": t.category.name if t.category else "Uncategorized"
        })
    return result


# get a task by id
@router.get("/{task_id}", response_model=schemas.Task)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# update the status of a task
@router.patch("/{task_id}/done", response_model=schemas.Task)
def mark_task_done(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.completed = True
    db.commit()
    db.refresh(task)
    return task

# delete a task
@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"ok": True}


# get all tasks grouped by category
@router.get("/grouped/by-category")
def list_tasks_grouped_by_category(db: Session = Depends(get_db)):
    categories = db.query(models.Category).all()
    result = {}

    for category in categories:
        result[category.name] = [
            {
                "id": task.id,
                "title": task.title,
                "due_date": task.due_date,
                "completed": task.completed,
                "created_at": task.created_at,
            }
            for task in category.tasks
        ]

            # add tasks without a category
    uncategorized_tasks = db.query(models.Task).filter(models.Task.category_id == None).all()
    result["Uncategorized"] = [
        {
            "id": task.id,
            "title": task.title,
            "due_date": task.due_date,
            "completed": task.completed,
            "created_at": task.created_at,
        }
        for task in uncategorized_tasks
    ]

    return result
