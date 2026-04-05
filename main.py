from datetime import date
from typing import Literal, Optional
from fastapi import FastAPI, Query
from pydantic import BaseModel
from fastapi import Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
from dependencies import verify_admin_analyst_viewer_role, verify_admin_role, verify_admin_analyst_role, verify_analyst_role,verify_viewer_role
from schemas import FinanceCreate,FinanceResponse,UserCreate,UserResponse,FinanceUpdate
import models

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#Create User
@app.post("/user", response_model=UserResponse)
def create_user(
    user_create : UserCreate,
    db: Session = Depends(get_db)
):
    user_record = models.User(**user_create.dict())
    db.add(user_record)
    db.commit()
    db.refresh(user_record)

    return UserResponse(
            id = user_record.id,
            username = user_record.username,
            role = user_record.role,
            is_active = user_record.is_active,
    )

#Finance Filtered View
@app.get("/finance/filtered_view")
def filtered_view_record(
    category: Optional[str] = None,
    transaction_type: Optional[str] = Query(None, pattern="^(income|expense)$"),
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db:Session=Depends(get_db),
    current_admin: models.User = Depends(verify_admin_analyst_role)
):
    query = db.query(models.Finance)

    if category:
        query = query.filter(models.Finance.category == category)
    if transaction_type:
        query = query.filter(models.Finance.type == transaction_type)
    
    if start_date:
        query = query.filter(models.Finance.created_at >= start_date)
        
    if end_date:
        query = query.filter(models.Finance.created_at <= end_date)
    
    results = query.order_by(models.Finance.created_at.desc()).all()
    return results

#Finance Records View
@app.get("/finance/view")
def view_record(
    db:Session=Depends(get_db),
    current_admin: models.User = Depends(verify_admin_analyst_viewer_role)
):
    records = db.query(models.Finance).all()
    return records


#Finance Create Record
@app.post("/finance/create_record", response_model=FinanceResponse)
def create_record(
    record: FinanceCreate, 
    db: Session = Depends(get_db),
    current_admin: models.User = Depends(verify_admin_role) 
):
    new_record = models.Finance(**record.dict(), user_id = current_admin.id)
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record

#Finance Update Record
@app.put("/finance/record_update/{id}", response_model=FinanceResponse)
def update_record(
    id:int,
    update_data : FinanceUpdate,
    current_admin: models.User = Depends(verify_admin_role),
    db:Session = Depends(get_db)
):
    record = db.query(models.Finance).filter(models.Finance.id == id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    update_dict = update_data.model_dump(exclude_unset=True) 
    
    for key, value in update_dict.items():
        setattr(record, key, value)

    db.commit()
    db.refresh(record)
    return record

#Finance Delete Record
@app.delete("/finance/record_delete/{id}")
def delete_record(
    id:int,
    current_admin: models.User = Depends(verify_admin_role),
    db:Session = Depends(get_db)
):
    record = db.query(models.Finance).filter(models.Finance.id == id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    db.delete(record)
    db.commit()
    return {"message" : f"Deleted record with ID : {id}"}

#Finance Analytics By ID
@app.get("/finance/summary/{id}")
def get_user_financial_summary(
    id : int,
    current_admin: models.User = Depends(verify_admin_analyst_viewer_role),
    db:Session = Depends(get_db)
):
      total_income = db.query(func.sum(models.Finance.amount))\
        .filter(models.Finance.user_id == id, models.Finance.type == "income")\
        .scalar() or 0
      
      total_expense = db.query(func.sum(models.Finance.amount))\
        .filter(models.Finance.user_id == id, models.Finance.type == "expense")\
        .scalar() or 0
      
      balance = total_income - total_expense 

      return {
          "user_id" : id,
          "total_income" : total_income,
          "total_expense" : total_expense,
          "net_balance" : balance
      }

#Finance Analytics By Category
@app.get("/finance/summary_category/{id}")
def get_user_financial_summary(
    id : int,
    current_admin: models.User = Depends(verify_admin_analyst_role),
    db:Session = Depends(get_db)
):
        results = db.query(models.Finance.category, func.sum(models.Finance.amount)
                         ).filter(
                             models.Finance.user_id == id
                         ).group_by(
                             models.Finance.category
                         ).all()
      
        category_summary = {category : amount for category,amount in results}

        return {
            "user_id" : id,
            "categories" : category_summary
        }

#Finance Analytics By Monthly Trends
@app.get("/finance/monthly_trend/{id}")
def get_monthly_trend(
    id : int,
    current_admin: models.User = Depends(verify_admin_analyst_role),
    db:Session = Depends(get_db)
):
        results = db.query(
             func.strftime('%Y-%m', models.Finance.created_at).label("month"),
             func.sum(models.Finance.amount).label("total")
        ).filter(
             models.User.id == id,
             models.Finance.type == "expense"
        ).group_by(
             "month"
        ).order_by(
             "month"
        ).all()
      
        return [{"month" : m, "total" : t} for m,t in results]

    

