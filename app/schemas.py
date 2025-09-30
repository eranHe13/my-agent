# ./app/schemas.py

#  schemas for the application
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


class CategoryBase(BaseModel):
    name: str


class CategoryCreate(CategoryBase):
    pass


class Category(CategoryBase):
    id: int
    class Config:
        from_attributes = True


class TaskBase(BaseModel):
    title: str
    due_date: Optional[datetime] = None
    category_name: Optional[str] = None   


class TaskCreate(TaskBase):
    pass


class Task(TaskBase):
    id: int
    completed: bool
    created_at: datetime
    category: Optional[Category]   
    
    class Config:
        from_attributes = True



class UserBase(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    telegram_id: Optional[str] = None


class UserCreate(UserBase):
    pass


class User(UserBase):
    id: int
    created_at: datetime
    tasks: List[Task] = []

    class Config:
        from_attributes = True
