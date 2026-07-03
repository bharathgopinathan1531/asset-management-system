from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Asset, Allocation
from app.schemas import AssetCreate, AssetUpdate
from typing import Optional
from app.auth.role_checker import role_required
from app.dependencies import get_current_user
from app.logger import logger

router = APIRouter(
    prefix="/assets",
    tags=["Assets"]
)

@router.post("/")
def create_asset(
    asset: AssetCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    role_required("Admin")(current_user)

    existing_asset = db.query(Asset).filter(
        Asset.asset_tag == asset.asset_tag,
        Asset.is_deleted == False
    ).first()

    if existing_asset:
        raise HTTPException(
            status_code=400,
            detail="Asset Tag already exists"
        )

    new_asset = Asset(
        asset_name=asset.asset_name,
        asset_type=asset.asset_type,
        asset_tag=asset.asset_tag,
        purchase_date=asset.purchase_date,
        status=asset.status
    )

    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)
    
    logger.info(f"Asset created: {new_asset.asset_name}")

    return {
        "message": "Asset created successfully",
        "data": new_asset
    }
    
@router.get("/")
def get_assets(db: Session = Depends(get_db)):

    assets = db.query(Asset).filter(
        Asset.is_deleted == False
    ).all()

    return assets    

@router.get("/{asset_id}")
def get_asset(asset_id: int, db: Session = Depends(get_db)):

    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    return asset

@router.put("/{asset_id}")
def update_asset(
    asset_id: int,
    updated_asset: AssetUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    role_required("Admin")(current_user)

    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    asset.asset_name = updated_asset.asset_name
    asset.asset_type = updated_asset.asset_type
    asset.asset_tag = updated_asset.asset_tag
    asset.purchase_date = updated_asset.purchase_date
    asset.status = updated_asset.status

    db.commit()
    db.refresh(asset)
    
    logger.info(f"Asset updated: {asset.asset_name}")
    

    return {
        "message": "Asset updated successfully",
        "data": asset
    }
    
@router.delete("/{asset_id}")
def delete_asset(
    asset_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    role_required("Admin")(current_user)

    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    asset.is_deleted = True

    db.commit()
    
    logger.info(f"Asset deleted: {asset.asset_name}")

    return {
        "message": "Asset deleted successfully"
    }    
    
# ============================
# View Assets Assigned to Employee
# ============================

@router.get("/employee/{employee_id}")
def get_employee_assets(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    # Admin can view any employee assets
    if current_user.role != "Admin":

        # Employee can view only their own assets
        if current_user.id != employee_id:
            raise HTTPException(
                status_code=403,
                detail="You can view only your assigned assets"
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

    if asset:
        result.append({
            "allocation_id": allocation.id,
            "asset_id": asset.id,
            "asset_name": asset.asset_name,
            "asset_type": asset.asset_type,
            "asset_tag": asset.asset_tag,
            "assigned_date": allocation.assigned_date
        })

    return result


# ============================
# Search Assets
# ============================

@router.get("/search/")
def search_assets(
    asset_name: Optional[str] = None,
    asset_tag: Optional[str] = None,
    db: Session = Depends(get_db)
):

    query = db.query(Asset).filter(
        Asset.is_deleted == False
    )

    if asset_name:
        query = query.filter(
            Asset.asset_name.contains(asset_name)
        )

    if asset_tag:
        query = query.filter(
            Asset.asset_tag.contains(asset_tag)
        )

    return query.all()


# ============================
# Filter Assets by Status
# ============================

@router.get("/status/")
def filter_assets(
    status: str,
    db: Session = Depends(get_db)
):

    return db.query(Asset).filter(
        Asset.status == status,
        Asset.is_deleted == False
    ).all()


# ============================
# Pagination
# ============================

@router.get("/pagination/")
def paginate_assets(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    skip = (page - 1) * limit

    assets = db.query(Asset).filter(
        Asset.is_deleted == False
    ).offset(skip).limit(limit).all()

    return assets   