from sqlalchemy import Column,INTEGER,String
from database import Base

class Team(Base):
    __tablename__ = 'teams'
    id = Column(INTEGER,primary_key=True, index=True)
    country_name = Column(String(255),nullable=False)
    coach_name = Column(String(255),nullable=False)
    group_name = Column(String(255),nullable=False)
    points = Column(INTEGER,nullable=False)
