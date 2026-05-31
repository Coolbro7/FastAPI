from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from datetime import datetime

Base = declarative_base()

class Log(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)
    input_image_path = Column(String)
    output_data = Column(JSON)
    score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)