from sqlalchemy.orm import Session
from . import models, schemas
from fastapi import HTTPException

def get_items(db: Session, page: int = 1, take: int = 10):
    total_items = db.query(models.Item).count()
    items = db.query(models.Item).offset((page - 1) * take).limit(take).all()
    total_pages = (total_items + take - 1) // take
    return {"total": total_items, "page": page, "total_pages": total_pages, "items": items}

def get_item(db: Session, item_id: int):
    return db.query(models.Item).get(item_id)

def create_item(db: Session, item: schemas.ItemCreate):
    existing_item = db.query(models.Item).filter(models.Item.name == item.name).first()
    if existing_item:
        raise HTTPException(status_code=400, detail="Item with this name already exists.")
    db_item = models.Item(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_item(db: Session, item_id: int, item: schemas.ItemUpdate):
    db_item = get_item(db, item_id)
    if not db_item:
        return None
    for key, value in item.model_dump().items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

def delete_item(db: Session, item_id: int):
    db_item = get_item(db, item_id)
    if not db_item:
        return None
    db.delete(db_item)
    db.commit()
    return True
