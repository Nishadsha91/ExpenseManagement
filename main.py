from fastapi import Depends, FastAPI , Request
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Expense
from database import Base, engine ,SessionLocal
import schemas


app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Welcome to the Expense Management API!"}

@app.post("/expense/")
def create_expense(expense: schemas.ExpenseCreate , db: Session = Depends(get_db)):
    db_expense = Expense(name=expense.name, amount=expense.amount, category=expense.category)
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

@app.get("/expenses/")
def read_expenses(db: Session = Depends(get_db)):
    expenses = db.query(Expense).all()
    return expenses


@app.get("/expenses/month/{year}/{month}")
def read_expenses_by_month(year: int, month: int, db: Session = Depends(get_db)):
    expenses = db.query(Expense).filter(
        Expense.date.year == year,
        Expense.date.month == month
    ).all()
    return expenses


@app.get("/totals")
def read_total_expenses(db: Session = Depends(get_db)):
    total = db.query(func.sum(Expense.amount)).scalar()
    return {"total": total} 