from sqlalchemy import Column, Integer, String, Date, ForeignKey, Boolean
from sqlalchemy.orm import relationship

from app.database import Base


# -------------------- User --------------------

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, default="Employee")

    allocations = relationship("Allocation", back_populates="employee")


# -------------------- Asset --------------------

class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    asset_name = Column(String, nullable=False)
    asset_type = Column(String, nullable=False)
    asset_tag = Column(String, unique=True, index=True, nullable=False)
    purchase_date = Column(Date)
    status = Column(String, default="Available")
    is_deleted = Column(Boolean, default=False)

    allocations = relationship("Allocation", back_populates="asset")


# -------------------- Allocation --------------------

class Allocation(Base):
    __tablename__ = "allocations"

    id = Column(Integer, primary_key=True, index=True)
    asset_id = Column(Integer, ForeignKey("assets.id"))
    employee_id = Column(Integer, ForeignKey("users.id"))

    assigned_date = Column(Date)
    return_date = Column(Date, nullable=True)

    allocation_status = Column(String, default="Assigned")

    asset = relationship("Asset", back_populates="allocations")
    employee = relationship("User", back_populates="allocations")