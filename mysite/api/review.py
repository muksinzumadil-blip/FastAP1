from fastapi import APIRouter,HTTPException,Depends
from mysite.database.models import Review
from mysite.database. schema import Review,ReviewOutSchema
from mysite.database. db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

review_router = APIRouter(prefix="/review", tags=["review"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post('/', response_model=ReviewOutSchema)
async def review_profile(review: Review, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db



@review_router.get('/', response_model=List[Review])
async def list_review(db: Session = Depends(get_db)):
    return db.query(Review).all()


@review_router.get('/{review_id}', response_model=ReviewOutSchema)
async def detail_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)
    return review_db



@review_router.put("/review{id}/",)
async def update_review(review_id: int, review: ReviewOutSchema,
                          db: Session = Depends(get_db)):
    db.query(Review).filter(Review.id == id).first()
    if not review_id:
        raise HTTPException(detail="Мындай id адам жок", status_code=404)


    for review_key ,user_value in review.dict().items():
        setattr(review_key,review_key, user_value)

    db.commit()
    db.refresh(review)
    return {'message': 'review озгорулду'}



@review_router.delete("/review/{id}/",response_model=dict)
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(detail='Мындай review жок', status_code=404)

    db.delete(review)
    db.commit()
    return {'message':'review удалить болду'}