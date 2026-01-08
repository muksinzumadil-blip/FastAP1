from fastapi import APIRouter,HTTPException,Depends
from mysite.database.models import ProductImage
from mysite.database. schema import ProductImageSchema,ProductOutSchema
from mysite.database. db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

product_router = APIRouter(prefix="/product", tags=["product"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_router.post('/', response_model=ProductOutSchema)
async def create_profile(product: ProductImageSchema, db: Session = Depends(get_db)):
    product_db = ProductImage(**ProductImage.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db



@product_router.get('/', response_model=List[ProductOutSchema])
async def list_product(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_router.get('/{product_id}', response_model=ProductOutSchema)
async def detail_product(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(ProductImage).filter(ProductImage.id == product_id).first()
    if not product_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)
    return product_db




@product_router.put("/product{id}/",)
async def update_product(product_id: int, product: ProductImageSchema,
                          db: Session = Depends(get_db)):
    db.query(ProductOutSchema).filter(ProductImage.id == id).first()
    if not product_id:
        raise HTTPException(detail="Мындай id адам жок", status_code=404)


    for product_key ,product_value in product.dict().items():
        setattr(product_key,product_key, product_value)

    db.commit()
    db.refresh(product)
    return {'message': 'product озгорулду'}



@product_router.delete("/product/{id}/",response_model=dict)
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(ProductImage).filter(ProductImage.id == product_id).first()
    if not ProductImage:
        raise HTTPException(detail='Мындай product жок', status_code=404)

    db.delete(ProductImage)
    db.commit()
    return {'message':'product удалить болду'}






