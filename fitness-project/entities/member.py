# checkconstraint is the way we can do db level checks in sqlalchemy
from sqlalchemy import Column, Integer, String, CheckConstraint
from database import Base

class Member(Base):
  __tablename__ = "member"
  # settign the columns from ERD, types and pks
  member_id = Column(Integer, primary_key=True)
  name = Column(String, nullable=False)
  email = Column(Integer, unique=True, nullable=False)
  password = Column(String, nullable=False)
  target_weight = Column(Integer)

  __tableargs__ = (
    # Setting the constraint that the weight is reasonable
    CheckConstraint("target_weight >= 0 AND target_weight < 1000")
  )