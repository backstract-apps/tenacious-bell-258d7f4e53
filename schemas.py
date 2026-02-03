from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    name: str
    email: str
    password_hash: str
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    name: str
    email: str
    password_hash: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class DailyNotes(BaseModel):
    user_id: int
    note_date: Optional[datetime.date]=None
    title: Optional[str]=None
    content: str
    is_pinned: Optional[bool]=None
    created_at: Optional[datetime.time]=None


class ReadDailyNotes(BaseModel):
    user_id: int
    note_date: Optional[datetime.date]=None
    title: Optional[str]=None
    content: str
    is_pinned: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class VegetablePrices(BaseModel):
    user_id: int
    price_date: Optional[datetime.date]=None
    vegetable_name: str
    price_per_kg: Any


class ReadVegetablePrices(BaseModel):
    user_id: int
    price_date: Optional[datetime.date]=None
    vegetable_name: str
    price_per_kg: Any
    class Config:
        from_attributes = True


class MonthlyExpenses(BaseModel):
    user_id: int
    expense_date: Optional[datetime.date]=None
    category: Optional[str]=None
    amount: Any
    note: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadMonthlyExpenses(BaseModel):
    user_id: int
    expense_date: Optional[datetime.date]=None
    category: Optional[str]=None
    amount: Any
    note: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class GroceryNotes(BaseModel):
    user_id: int
    title: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadGroceryNotes(BaseModel):
    user_id: int
    title: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class GroceryItems(BaseModel):
    grocery_note_id: int
    item_name: str
    quantity: Optional[str]=None
    is_checked: Optional[bool]=None


class ReadGroceryItems(BaseModel):
    grocery_note_id: int
    item_name: str
    quantity: Optional[str]=None
    is_checked: Optional[bool]=None
    class Config:
        from_attributes = True


class Test(BaseModel):
    pass


class ReadTest(BaseModel):
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Any = Field(...)
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=150)
    password_hash: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=150)
    password_hash: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
