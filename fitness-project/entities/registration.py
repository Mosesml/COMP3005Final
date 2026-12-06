# checkconstraint is the way we can do db level checks in sqlalchemy
from sqlalchemy import Column, Integer, ForeignKey, String, CheckConstraint, DateTime, func
from sqlalchemy.orm import relationship
from database import Base

class Registration(Base):
  __tablename__ = "registration"
  # settign the columns from ERD, types and fks
  class_id = Column(Integer, ForeignKey("fitness_class.class_id"), primary_key=True)
  member_id = Column(Integer, ForeignKey("member.member_id"), primary_key=True)

  registration_date = Column(DateTime, server_default=func.now(), nullable=False)

  member = relationship("Member")
  fitness_class = relationship("FitnessClass")