# checkconstraint is the way we can do db level checks in sqlalchemy
from sqlalchemy import Column, Integer, String, CheckConstraint
from database import Base

class Trainer(Base):
  __tablename__ = "trainer"
  # settign the columns from ERD, types and pks
  trainer_id = Column(Integer, primary_key=True)
  name = Column(String, nullable=False)
  email = Column(Integer, unique=True, nullable=False)
  password = Column(String, nullable=False)