from datetime import datetime
from database import Base
from sqlalchemy import Column, Integer, String, DateTime


class Expense(Base):
    __tablename__ = 'expenses'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    amount = Column(Integer)
    category = Column(String, index=True)
    date = Column(DateTime, default=datetime.utcnow)

 
