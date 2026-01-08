from fastapi import APIRouter,HTTPException,Depends
from mysite.database.models import SubCategory
from mysite.database. schema import SubCategoryInputSchema,SubCategoryOutSchema
from mysite.database. db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subcategory_router = APIRouter(prefix="/subcategory", tags=["subcategory"])
async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@subcategory_router.post("/subcategory", response_model=SubCategoryOutSchema)
async def create_sub_subcategory(subcategory: SubCategoryInputSchema, db: Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory.dict())
    db.add(subcategory)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db


@subcategory_router.get("/", response_model=List[SubCategoryOutSchema])
async def get_sub_subcategory(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()



@subcategory_router.get("/subcategory{id}/", response_model=SubCategoryOutSchema)
async def get_sub_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory = db.query(SubCategory).filter(SubCategory.id == id).first()
    if not subcategory:
        raise HTTPException(status_code=400, detail="Мындай id адам жок")

    return subcategory


@subcategory_router.put("/subcategory{id}/",)
async def update_category(subcategory_id: int, subcategory: SubCategoryOutSchema,
                          db: Session = Depends(get_db)):
    db.query(SubCategory).filter(SubCategory.id == id).first()
    if not subcategory:
        raise HTTPException(detail="Мындай id адам жок", status_code=404)


    for category_key ,category_value in subcategory.dict().items():
        setattr(category_key,category_key, category_value)

    db.commit()
    db.refresh(subcategory)
    return {'message': 'Категори озгорулду'}


@subcategory_router.delete("/subcategory/{id}/",response_model=dict)
async def delete_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_id = db.query(SubCategory).filter(SubCategory.id == id).first()
    if not subcategory_id:
        raise HTTPException(detail='Мындай subcategory жок', status_code=404)

    db.delete(subcategory_id)
    db.commit()
    return {'message':' subcategory болду'}