from fastapi import APIRouter,HTTPException,Depends
from mysite.database.models import UserProfile
from mysite.database. schema import UserProfileInputSchema,UserProfileOutSchema
from mysite.database. db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

user_router = APIRouter(prefix="/user", tags=["user"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user_router.post('/', response_model=UserProfileOutSchema)
async def user_profile(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db



@user_router.get('/', response_model=List[UserProfileOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()


@user_router.get('/{user_id}', response_model=UserProfileOutSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(detail='Мындай маалымат жок', status_code=400)
    return user_db



@user_router.put("/user{id}/",)
async def update_user(user_id: int, user: UserProfileOutSchema,
                          db: Session = Depends(get_db)):
    db.query(UserProfile).filter(UserProfile.id == id).first()
    if not user_id:
        raise HTTPException(detail="Мындай id адам жок", status_code=404)


    for user_key ,user_value in user.dict().items():
        setattr(user_key,user_key, user_value)

    db.commit()
    db.refresh(user)
    return {'message': 'user озгорулду'}



@user_router.delete("/user/{id}/",response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_id = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_id:
        raise HTTPException(detail='Мындай user жок', status_code=404)

    db.delete(user_id)
    db.commit()
    return {'message':'user удалить болду'}