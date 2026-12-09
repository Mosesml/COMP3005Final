# checkconstraint is the way we can do db level checks in sqlalchemy
from sqlalchemy import Column, Integer, String, CheckConstraint
from database import Base

class Room(Base):
  __tablename__ = "room"
  # settign the columns from ERD, types and pks
  room_id = Column(Integer, primary_key=True)
  name = Column(String, nullable=False)
  capacity = Column(Integer, nullable=False)

  __table_args__ = (
    # Setting the constraint that the cap has to be more than 0 when creaitng a room
    CheckConstraint("capacity > 0"),
  )