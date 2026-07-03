from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Allocation, Asset, User
from app.schemas import AllocationCreate, AllocationUpdate
from app.dependencies import get_current_user
from app.auth.role_checker import role_required

router = APIRouter(
    prefix="/allocations",
    tags=["Allocations"]
)

@router.post("/")
def create_allocation(
    allocation: AllocationCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    role_required("Admin")(current_user)
    
    asset = db.query(Asset).filter(
        Asset.id == allocation.asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    employee = db.query(User).filter(
        User.id == allocation.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    active = db.query(Allocation).filter(
        Allocation.asset_id == allocation.asset_id,
        Allocation.allocation_status == "Assigned"
    ).first()

    if active:
        raise HTTPException(
            status_code=400,
            detail="Asset is already assigned"
        )

    new_allocation = Allocation(
        asset_id=allocation.asset_id,
        employee_id=allocation.employee_id,
        assigned_date=allocation.assigned_date,
        return_date=allocation.return_date,
        allocation_status=allocation.allocation_status
    )

    asset.status = "Assigned"

    db.add(new_allocation)
    db.commit()
    db.refresh(new_allocation)

    return {
        "message": "Asset allocated successfully",
        "data": new_allocation
    }
    
@router.get("/")
def get_allocations(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    role_required("Admin")(current_user)

    return db.query(Allocation).all() 
    
@router.get("/{allocation_id}")
def get_allocation(
    allocation_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    role_required("Admin")(current_user)

    allocation = db.query(Allocation).filter(
        Allocation.id == allocation_id
    ).first()

    if not allocation:
        raise HTTPException(
            status_code=404,
            detail="Allocation not found"
        )

    return allocation       

@router.put("/{allocation_id}")
def update_allocation(
    allocation_id: int,
    updated: AllocationUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    role_required("Admin")(current_user)
    
    allocation = db.query(Allocation).filter(
        Allocation.id == allocation_id
    ).first()

    if not allocation:
        raise HTTPException(
            status_code=404,
            detail="Allocation not found"
        )

    allocation.return_date = updated.return_date
    allocation.allocation_status = updated.allocation_status

    asset = db.query(Asset).filter(
        Asset.id == allocation.asset_id
    ).first()

    if updated.allocation_status == "Returned":
        asset.status = "Available"

    elif updated.allocation_status == "Lost":
        asset.status = "Lost"

    db.commit()
    db.refresh(allocation)

    return {
        "message": "Allocation updated successfully",
        "data": allocation
    }
    
@router.get("/employee/{employee_id}")
def get_employee_assets(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    if current_user.role != "Admin" and current_user.id != employee_id:
        raise HTTPException(
            status_code=403,
            detail="Permission Denied"
        )

    allocations = db.query(Allocation).filter(
        Allocation.employee_id == employee_id,
        Allocation.allocation_status == "Assigned"
    ).all()

    result = []

    for allocation in allocations:
        asset = db.query(Asset).filter(
            Asset.id == allocation.asset_id
        ).first()

        result.append({
            "allocation_id": allocation.id,
            "asset_id": asset.id,
            "asset_name": asset.asset_name,
            "asset_type": asset.asset_type,
            "asset_tag": asset.asset_tag,
            "assigned_date": allocation.assigned_date
        })

    return result    