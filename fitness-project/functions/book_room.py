# ● Class Management: Define new classes, assign trainers/rooms/time, update schedules. -

from sqlalchemy import select, func
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import FitnessClass
from functions.class_management import checkSchedule

# ● Member Lookup: Search by name (case-insensitive) and view current goal and last metric. No editing rights. -

def bookRoom(class_id, room_id):
  with Session(new_engine) as session:
    fitnessClass = session.get(FitnessClass, class_id)

    if not fitnessClass:
      print("Class doesn't exist")
      return

    if not checkSchedule(session, fitnessClass.trainer_id, room_id, fitnessClass.start_time, fitnessClass.end_time, fitnessClass.capacity, class_id):
      return

    fitnessClass.room_id = room_id

    try:
      session.commit()
      print("Room booked!!")
    except IntegrityError:
      session.rollback()
      print("Failed to book class :(")