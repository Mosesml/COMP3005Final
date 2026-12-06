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
    updateHealth = (update(Health).where(Health.member_id = member_id).values(heart_rate = heart_rate, ))
  # add em up
  session.execute(updateHealth)

  # the way we finilize this member is by commiting
  try:
    session.commit()
    print("Heart Rate Updated!")
  except IntegrityError:
    session.rollback()
    print("Failed, error occured when updating heart rate")

def updateWeightTarget(member_id, heart_rate, weight, target_weight):
  heart_rate = heart_rate
  weight = weight
  target_weight = target_weight

  # from sqlalc docs, starting a seesion for us to create a member
  with Session(new_engine) as session:
    updateWeightTarget = (update(Health).where(Health.member_id = member_id).values(heart_rate = heart_rate, ))
  # add em up
  session.execute(updateWeightTarget)

  # the way we finilize this member is by commiting
  try:
    session.commit()
    print("Member added les go!")
  except IntegrityError:
    session.rollback()
    print("Failed, error occured when adding member")
        updateUser = (update(Member).where(Member.member_id = member_id).values(target_weight = target_weight))
