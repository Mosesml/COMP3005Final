from sqlalchemy import select, update
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import Member, Health

# ● Profile Management: Update personal details, fitness goals (e.g., weight target), and input new health metrics (e.g., weight, heart rate). -

def updateHeartRate(member_id, heart_rate):
  heart_rate = heart_rate

  # from sqlalc docs, starting a seesion for us to create a member
  with Session(new_engine) as session:
    updateHealth = (update(Health).where(Health.member_id == member_id).values(heart_rate = heart_rate, ))
  # add em up
    session.execute(updateHealth) 

  # the way we finilize this member is by commiting
  try:
    session.commit()
    print("Heart Rate Updated!")
  except IntegrityError:
    session.rollback()
    print("Failed, error occured when updating heart rate")

def updateWeight(member_id, weight):
  weight = weight

  # from sqlalc docs, starting a seesion for us to create a member
  with Session(new_engine) as session:
    updateWeight = (update(Health).where(Health.member_id == member_id).values(weight = weight, ))
  # add em up
    session.execute(updateWeight)

  # the way we finilize this member is by commiting
  try:
    session.commit()
    print("Weight Updated!")
  except IntegrityError:
    session.rollback()
    print("Failed, error occured when updating weight")

def updateWeightTarget(member_id, target_weight):
  target_weight = target_weight

  # from sqlalc docs, starting a seesion for us to create a member
  with Session(new_engine) as session:
    updateUser = (update(Member).where(Member.member_id == member_id).values(target_weight = target_weight))
  # add em up
    session.execute(updateUser)

  # the way we finilize this member is by commiting
  try:
    session.commit()
    print("Weight Target updated!")
  except IntegrityError:
    session.rollback()
    print("Failed, error occured updating weight target")
