from pydantic import BaseModel,EmailStr
from typing import Optional
from .models import StatusChoices
from datetime import date,datetime


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[str]
    age:  Optional[str]


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    status: StatusChoices
    phone_number: Optional[str]
    age:  Optional[str]
    date_registered: datetime



class UserLoginSchema(BaseModel):
    username: str
    password: str

class Category(BaseModel):
    id: int
    category_image: str
    category_name: str




class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name: str





class SubCategoryInputSchema(BaseModel):

    sub_category_image: str
    category_name: str


class SubCategoryOutSchema(BaseModel):
    id: int
    sub_category_image: str
    category_name: str


class ProductOutSchema(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    price: float
    article_number: str
    description: str
    views: int
    product_type: bool
    created_date: date



class ProductImageSchema(BaseModel):
    id: int
    image: str
    product_id: int


class Review(BaseModel):
    id: int
    reviewer_id: int
    reviewer_name: str



class ReviewOutSchema(BaseModel):
    id: int
    reviewer_id: int
    reviewer_name: str
