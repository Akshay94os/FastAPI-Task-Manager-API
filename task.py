from sqlalchemy import Column, Date, ForeignKey, Integer, String, Text
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(150), nullable=False)
    description = Column(Text)
    priority = Column(String(20), default="medium", nullable=False)
    status = Column(String(30), default="pending", nullable=False)
    due_date = Column(Date)
    category = Column(String(80), default="General", nullable=False)
