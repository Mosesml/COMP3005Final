# checkconstraint is the way we can do db level checks in sqlalchemy
from sqlalchemy import Column, Integer, ForeignKey, String, CheckConstraint, DateTime, func, Index
from sqlalchemy.orm import relationship
from database import Base

class Health(Base):
  __tablename__ = "health"
  # settign the columns from ERD, types and pks
  health_id = Column(Integer, primary_key=True)
  member_id = Column(Integer, ForeignKey("member.member_id"), nullable=False)
  weight = Column(Integer, nullable=False)
  heart_rate = Column(Integer)
  # the type is datetime in this, the serverdefault now is setting the default to now, refer to readme for sources
  recorded_at = Column(DateTime, server_default=func.now(), nullable=False)
  # setting the relationship so that a member is now accessible to our health easily, we dont have to find it with a query
  member = relationship("Member")

  __tableargs__ = (
    # Setting the constraint that the weight is reasonable
    CheckConstraint("weight >= 0 AND weight < 1000"),
    CheckConstraint("heart_rate > 0"),
    # an index to retrive a member, and their details
    Index("idx_health_member", "member_id", "recorded_at")
  )