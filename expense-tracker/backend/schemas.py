from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List

class UserBase(BaseModel):
    email: str
    username: str

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class User(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class ExpenseBase(BaseModel):
    title: str
    description: Optional[str] = None
    amount: float
    category: str

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None

class Expense(ExpenseBase):
    id: int
    date: datetime
    owner_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserExpenses(User):
    expenses: List[Expense] = []

class Token(BaseModel):
    access_token: str
    token_type: str
    user: User
