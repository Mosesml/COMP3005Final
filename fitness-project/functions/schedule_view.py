from sqlalchemy import select, func
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import Member, Health, FitnessClass

# ● Schedule View: See assigned PT sessions and classes. -

def schedule_view(trainer_id):
  # from sqlalc docs, starting a seesion for us to create a member
  with Session(new_engine) as session:
    # first lets check if this already exists
    # case insensitive, we can just ignore capitilization
    classes = session.scalars(select(FitnessClass).where(FitnessClass.trainer_id == trainer_id).order_by(FitnessClass.start_time)).all()

    # if there are no members with this lookup
    if not classes:
      print("No classes found under that seach query D:")
      return
    for fClass in classes:
      print(" ")
      print("Class ID:", fClass.class_id)
      print("Class Name:", fClass.name)
      print("Room:", fClass.room.name)
      print("Start Time:", fClass.start_time)
      print("End Time:", fClass.end_time)
      print("Capacity:", fClass.capacity)
