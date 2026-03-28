from sqlalchemy import Column, Integer, String, Float
from db import Base

class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    score = Column(Float)