from fastapi import APIRouter,HTTPException,Depends
from mysite.database.models import Category
from mysite.database. schema import Category,CategoryOutSchema
from mysite.database. db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

category_router = APIRouter(prefix="/category", tags=["category"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@category_router.post('/', response_model=CategoryOutSchema)
async def category_profile(category: CategoryOutSchema, db: Session = Depends(get_db)):
    category_db = Category(**category.dict())
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db



@category_router.get('/', response_model=List[CategoryOutSchema])
async def list_category(db: Session = Depends(get_db)):
    return db.query(Category).all()


@category_router.get('/{user_id}', response_model=CategoryOutSchema)
async def detail_category(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)
    return category_db



@category_router.put("/category{id}/",)
async def update_category(category_id: int, category: CategoryOutSchema,
                          db: Session = Depends(get_db)):
    db.query(Category).filter(Category.id == id).first()
    if not category_id:
        raise HTTPException(detail="Мындай id адам жок", status_code=404)


    for category_key ,category_value in category.dict().items():
        setattr(category_key,category_key, category_value)

    db.commit()
    db.refresh(category)
    return {'message': 'category озгорулду'}



@category_router.delete("/category/{id}/",response_model=dict)
async def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(detail='Мындай category жок', status_code=404)

    db.delete(category)
    db.commit()
    return {'message':'user удалить болду'}