# checkconstraint is the way we can do db level checks in sqlalchemy
from sqlalchemy import Column, Integer, ForeignKey, String, CheckConstraint, DateTime, func
from sqlalchemy.orm import relationship
from database import Base

class FitnessClass(Base):
  __tablename__ = "fitness_class"
  # settign the columns from ERD, types and fks
  class_id = Column(Integer, primary_key=True)
  trainer_id = Column(Integer, ForeignKey("trainer.trainer_id"), nullable=False)
  room_id = Column(Integer, ForeignKey("room.room_id"), nullable=False)
  admin_id = Column(Integer, ForeignKey("admin.admin_id"), nullable=False)

  name = Column(String, nullable=False)
  start_time = Column(DateTime, server_default=func.now(), nullable=False)
  end_time = Column(DateTime, server_default=func.now(), nullable=False)
  capacity = Column(Integer, nullable=False)

  trainer = relationship("Trainer")
  room = relationship("Room", lazy="joined")
  admin = relationship("Admin")

  __table_args__ = (
    CheckConstraint("capacity > 0"),
    CheckConstraint("end_time > start_time")
  )