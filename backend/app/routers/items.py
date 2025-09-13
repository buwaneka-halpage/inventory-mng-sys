from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ..core.database import get_db
from ..models.inventory import Item as ItemModel
from ..schemas.inventory import Item, ItemCreate, ItemUpdate

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=List[Item])
def get_items(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    search: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    low_stock: Optional[bool] = Query(None),
    db: Session = Depends(get_db)
):
    """Get all items with optional filtering"""
    query = db.query(ItemModel).filter(ItemModel.is_active == True)
    
    if search:
        query = query.filter(
            ItemModel.name.contains(search) | 
            ItemModel.sku.contains(search) |
            ItemModel.description.contains(search)
        )
    
    if category:
        query = query.filter(ItemModel.category == category)
    
    if low_stock:
        query = query.filter(ItemModel.quantity <= ItemModel.min_stock_level)
    
    items = query.offset(skip).limit(limit).all()
    return items


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: int, db: Session = Depends(get_db)):
    """Get a specific item by ID"""
    item = db.query(ItemModel).filter(
        ItemModel.id == item_id, 
        ItemModel.is_active == True
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("/", response_model=Item)
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    """Create a new item"""
    # Check if SKU already exists
    existing_item = db.query(ItemModel).filter(ItemModel.sku == item.sku).first()
    if existing_item:
        raise HTTPException(status_code=400, detail="SKU already exists")
    
    db_item = ItemModel(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


@router.put("/{item_id}", response_model=Item)
def update_item(item_id: int, item: ItemUpdate, db: Session = Depends(get_db)):
    """Update an existing item"""
    db_item = db.query(ItemModel).filter(
        ItemModel.id == item_id,
        ItemModel.is_active == True
    ).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    update_data = item.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_item, field, value)
    
    db.commit()
    db.refresh(db_item)
    return db_item


@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    """Soft delete an item"""
    db_item = db.query(ItemModel).filter(
        ItemModel.id == item_id,
        ItemModel.is_active == True
    ).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    db_item.is_active = False
    db.commit()
    return {"message": "Item deleted successfully"}


@router.put("/{item_id}/stock", response_model=Item)
def update_stock(
    item_id: int, 
    quantity: int = Query(..., description="New quantity"),
    db: Session = Depends(get_db)
):
    """Update item stock quantity"""
    db_item = db.query(ItemModel).filter(
        ItemModel.id == item_id,
        ItemModel.is_active == True
    ).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    if quantity < 0:
        raise HTTPException(status_code=400, detail="Quantity cannot be negative")
    
    db_item.quantity = quantity
    db.commit()
    db.refresh(db_item)
    return db_item


@router.get("/low-stock/", response_model=List[Item])
def get_low_stock_items(db: Session = Depends(get_db)):
    """Get items with low stock levels"""
    items = db.query(ItemModel).filter(
        ItemModel.quantity <= ItemModel.min_stock_level,
        ItemModel.is_active == True
    ).all()
    return items