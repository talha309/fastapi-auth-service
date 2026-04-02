from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from api.deps import get_db, get_current_user, admin_only
from services.user_service import get_all_users, get_user_by_id, update_user, delete_user


user_router = APIRouter()

# 🔹 Get all users (Admin only)
@user_router.get("/")
def all_users(db: Session = Depends(get_db), user=Depends(admin_only)):
    return get_all_users(db)

# 🔹 Get single user
@user_router.get("/{user_id}")
def single_user(user_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return get_user_by_id(db, user_id)

# 🔹 Update user
@user_router.put("/{user_id}")
def update(user_id: int, email: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return update_user(db, user_id, email)

# 🔹 Delete user (Admin only)
@user_router.delete("/{user_id}")
def delete(user_id: int, db: Session = Depends(get_db), user=Depends(admin_only)):
    return delete_user(db, user_id)