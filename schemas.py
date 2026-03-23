from pydantic import BaseModel

class ExpenseCreate(BaseModel):
    name: str
    amount: float
    category: str

