from fastapi import Header, HTTPException, Depends
from sqlalchemy.orm import Session
import models
from database import Base, engine, SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(user_id: int = Header(...), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.is_active == False:
        raise HTTPException(status_code=404, detail="User not active")
    return user

def verify_admin_role(user: models.User = Depends(get_current_user)):
    if user.role != "Admin":
        raise HTTPException(status_code=403, detail="Operation not permitted for your role")
    return user

def verify_analyst_role(user: models.User = Depends(get_current_user)):
    if user.role != "Analyst":
        raise HTTPException(status_code=403, detail="Operation not permitted for your role")
    return user

def verify_admin_analyst_role(user: models.User = Depends(get_current_user)):
    if user.role not in ["Admin", "Analyst"]:
        raise HTTPException(status_code=403, detail="Operation not permitted for your role")
    return user

def verify_admin_analyst_viewer_role(user: models.User = Depends(get_current_user)):
    if user.role not in ["Admin", "Analyst", "Viewer"]:
        raise HTTPException(status_code=403, detail="Operation not permitted for your role")
    return user

def verify_viewer_role(user: models.User = Depends(get_current_user)):
    if user.role != "Viewer":
        raise HTTPException(status_code=403, detail="Operation not permitted for your role")
    return user