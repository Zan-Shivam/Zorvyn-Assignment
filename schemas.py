from datetime import date, datetime
from pydantic import BaseModel,Field
from typing import Any, Literal, Optional

class FinanceCreate(BaseModel):
    amount: int = Field(gt=0)
    type: Literal["income", "expense"]
    category : str
    description : Optional[str] = None

class FinanceResponse(BaseModel):
    id: int
    amount: int = Field(gt=0)
    type: Literal["income", "expense"]
    category : str
    user_id : int
    description : Optional[str] = None
    created_at : datetime

    class Config:
        from_attributes = True

class FinanceUpdate(BaseModel):
    type : Optional[Literal["income", "expense"]] = None
    amount: Optional[int] = None
    category : Optional[str] = None
    description : Optional[str] = None
    created_at : Optional[date] = None

class UserCreate(BaseModel):
    username: str
    role : Literal["Viewer", "Analyst", "Admin"]
    is_active : bool

class UserResponse(BaseModel):
    id : int
    username: str
    role : Literal["Viewer", "Analyst", "Admin"]
    is_active : bool
