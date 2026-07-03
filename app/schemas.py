from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional


# -------------------- User --------------------

class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


# -------------------- Asset --------------------

class AssetCreate(BaseModel):
    asset_name: str
    asset_type: str
    asset_tag: str
    purchase_date: date
    status: str


class AssetUpdate(BaseModel):
    asset_name: str
    asset_type: str
    asset_tag: str
    purchase_date: date
    status: str


class AssetResponse(BaseModel):
    id: int
    asset_name: str
    asset_type: str
    asset_tag: str
    purchase_date: date
    status: str

    class Config:
        from_attributes = True


# -------------------- Allocation --------------------

class AllocationCreate(BaseModel):
    asset_id: int
    employee_id: int
    assigned_date: date
    return_date: Optional[date] = None
    allocation_status: str


class AllocationUpdate(BaseModel):
    return_date: Optional[date] = None
    allocation_status: str


class AllocationResponse(BaseModel):
    id: int
    asset_id: int
    employee_id: int
    assigned_date: date
    return_date: Optional[date]
    allocation_status: str

    class Config:
        from_attributes = True