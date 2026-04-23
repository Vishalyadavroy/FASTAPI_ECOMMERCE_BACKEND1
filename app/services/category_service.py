from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.category import Category
from app.schemas.category import CategoryCreate ,CategoryUpdate


def create_category_service(
    data: CategoryCreate,
    db: Session
):
    # Check if category already exists
    existing_category = db.query(Category).filter(
        Category.name == data.name
    ).first()

    if existing_category:
        raise HTTPException(
            status_code=400,
            detail="Category already exists"
        )

    # Create new category
    new_category = Category(
        name=data.name,
        description=data.description
    )

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return {
        "message": "Category created successfully",
        "category": new_category
    }



def get_all_categories_service(db:Session):
    categories= db.query(Category).all()

    return categories


def get_category_by_id_service(category_id:int, db:Session):
    category = db.query(Category).filter(Category.ind == category_id).first()

    if not category:
        raise HTTPException(status_code = 404 , detail = "Category not found")
    return category



def update_category_service(category_id:int, data:CategoryUpdate, db:Session):
    category = db.query(Category).filter(Category.id == category_id).first()

    if not category:
        raise HTTPException(status_code=404, detail = "Category not found")
    
    if data.name is not None:
        category.name = data.name


    if data.description is not None:
        category.description = data.description

    db.commit()
    db.refresh(category)

    return{
        "message":"Categroy update successfully",
        "category":category
    }
    

def delete_category_service(category_id:int,db:Session):
    category = db.query(Category).filter(Category.id == category_id).first()

    if not category:
        raise HTTPException(status_code = 404, detail = "Category not found ")
    db.delete(category)
    db.commite()

    return{
        "message":"Category delete successfully",
        "deleted_category_id":category_id
    }