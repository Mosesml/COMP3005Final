# ● Group Class Registration: Register for scheduled classes if capacity permits. -

from sqlalchemy import select, func
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import Member, FitnessClass, Registration

def register(member_id, class_id):
  with Session(new_engine) as session:

    currMember = session.get(Member, member_id)
    currFitnessClass = session.get(FitnessClass, class_id)

    if currMember is None or currFitnessClass is None:
      print("Member or class does not exist")
      return

    if session.get(Registration, (class_id, member_id)):
      print("Arleady registed!")
      return

    if session.scalar(select(func.count()).select_from(Registration).where(Registration.class_id == class_id)) >= currFitnessClass.capacity:
      print("This class is full you cannot join at this time D:")
      return

    newReg = Registration(member_id=member_id, class_id=class_id)

    session.add(newReg)

    try:
      session.commit()
      print("Registered for class!")
    except IntegrityError:
      session.rollback()
      print("Failed, couldn't register for class")

def seeClasses():
  with Session(new_engine) as session:
    classes = session.scalars(select(FitnessClass).order_by(FitnessClass.start_time)).all()

    for fitnessClass in classes:
      print(" ")
      print("ClassID:", fitnessClass.class_id)
      print("Start Time:", fitnessClass.start_time)
      print("End Time:", fitnessClass.end_time)
      print("Capacity:", fitnessClass.capacity)
      print("Room:", fitnessClass.room.name)
      print("Trainer:", fitnessClass.trainer.name)
      print("Name:", fitnessClass.name)