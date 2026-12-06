from datetime import date
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .database import Base, engine, SessionLocal
from .models import Expense

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Expense Tracker")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class ExpenseIn(BaseModel):
    title: str
    amount: float
    category: str = "other"
    date: date

@app.post("/expenses")
def create_expense(data: ExpenseIn, db: Session = Depends(get_db)):
    expense = Expense(**data.model_dump())
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense

@app.get("/expenses")
def list_expenses(db: Session = Depends(get_db)):
    return db.query(Expense).all()

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.get(Expense, expense_id)
    if not expense:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(expense)
    db.commit()
    return {"deleted": expense_id}

@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, data: ExpenseIn, db: Session = Depends(get_db)):
    expense = db.get(Expense, expense_id)
    if not expense:
        raise HTTPException(status_code=404, detail="Not found")
    for key, value in data.model_dump().items():
        setattr(expense, key, value)
    db.commit()
    db.refresh(expense)
    return expense
