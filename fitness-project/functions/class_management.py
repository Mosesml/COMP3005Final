from sqlalchemy import select, update
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import Trainer, Room, FitnessClass, Admin

# ● Class Management: Define new classes, assign trainers/rooms/time, update schedules. -

def checkSchedule(session, trainer_id, room_id, start_time, end_time, capacity, class_id=None):
  if (end_time <= start_time):
    print("Invalid start or end times")
    return False

  trainer = session.get(Trainer, trainer_id, with_for_update=True)
  room = session.get(Room, room_id, with_for_update=True)

  if not trainer or not room:
    print("Trainer or room does not exist")
    return False

  if capacity <= 0 or capacity > room.capacity:
    print("Capacity is wrong")
    return False

  # classes that overlap in times given our end and start times
  conflicting_times = select(FitnessClass.class_id).where(FitnessClass.start_time < end_time, FitnessClass.end_time > start_time)

  if class_id is not None:
    conflicting_times = conflicting_times.where(FitnessClass.class_id != class_id)

  if session.scalar(conflicting_times.where(FitnessClass.trainer_id == trainer_id)) is not None:
    print("Trainer is booked at this time")
    return False

  if session.scalar(conflicting_times.where(FitnessClass.room_id == room_id)) is not None:
    print("Room for training is booked")
    return False

  return True

def createClass(admin_id, name, trainer_id, room_id, start_time, end_time, capacity):
  with Session(new_engine) as session:
    if not session.get(Admin, admin_id):
      print("This admin doesn't exist")
      return

    if not name.strip():
      print("Where da name")
      return

    if not checkSchedule(session, trainer_id, room_id, start_time, end_time, capacity):
      return

    session.add(FitnessClass(
      admin_id=admin_id,
      name=name,
      trainer_id=trainer_id,
      room_id=room_id,
      start_time=start_time,
      end_time=end_time,
      capacity=capacity
    ))

    try:
      session.commit()
      print("You just created a class!")
    except IntegrityError:
      session.rollback()
      print("Failed to make the class D:")


def updateClass(class_id, start_time, end_time):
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