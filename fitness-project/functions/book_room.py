# ● Class Management: Define new classes, assign trainers/rooms/time, update schedules. -

from sqlalchemy import select
from sqlalchemy.orm import Session, func
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import FitnessClass
from functions.class_management import validateSchedule

# ● Member Lookup: Search by name (case-insensitive) and view current goal and last metric. No editing rights. -

def bookRoom(class_id, start_time, end_time):
  with Session(new_engine) as session:
    fitnessClass = session.get(FitnessClass, class_id)

    if not fitnessClass:
      print("Class doesn't exist")
      return

    if not checkSchedule(session, fitnessClass.trainer_id, fitnessClass.room_id, start_time, end_time, fitnessClass.capacity, class_id):
      return
  # auto detect chantges, we update by setting instead of using update()
  fitnessClass.start_time = start_time
  fitnessClass.end_time = end_time

  try:
    session.commit()
    print("Class updated!!")
  except IntegrityError:
    session.rollback()
    print("Failed to update class :(")