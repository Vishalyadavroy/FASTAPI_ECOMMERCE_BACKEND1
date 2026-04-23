from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.dependencies import get_current_admin
from app.schemas.category import CategoryCreate ,CategoryUpdate
from app.services.category_service import create_category_service ,get_all_categories_service ,get_category_by_id_service , update_category_service , delete_category_service



router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)



@router.post("/")
def create_category(data:CategoryCreate, db:Session=Depends(get_db), current_admin = Depends(get_current_admin)):
    return create_category_service(data, db)



@router.get("/")
def get_all_categories(db:Session = Depends(get_db)):
    return get_all_categories_service(db)


@router.get("/{category_id}")
def get_category_by_id(category_id:int, db:Session = Depends(get_db)):
    return get_category_by_id_service(category_id,db)


@router.put("/{category_id}")
def update_category(
    category_id:int,
    data:CategoryUpdate,
    db:Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    
    return update_category_service(category_id, data, db)


@router.delete("/{category_id}")
def delete_category(category_id:int,db:Session=Depends(get_db),current_admin = Depends(get_current_admin)):
    return delete_category_service(category_id, db)