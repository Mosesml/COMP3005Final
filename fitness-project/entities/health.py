# checkconstraint is the way we can do db level checks in sqlalchemy
from sqlalchemy import Column, Integer, ForeignKey, String, CheckConstraint, DateTime, func
from database import Base

class Health(Base):
  __tablename__ = "room"
  # settign the columns from ERD, types and pks
  health_id = Column(Integer, primary_key=True)
  member_id = Column(Integer, ForeignKey("member.member_id"), nullable=False)
  weight = Column(Integer, nullable=False)
  heart_rate = Column(Integer)
  recorded_at = Column(DateTime, server_default=func.now(), nullable=False)

  __tableargs__ = (
    # Setting the constraint that the weight is reasonable
    CheckConstraint("weight >= 0 AND weight < 1000")
  )