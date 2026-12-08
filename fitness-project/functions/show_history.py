# ● Health History: Log multiple metric entries; do not overwrite. Must support time-stamped entries.

from sqlalchemy import select
from sqlalchemy.orm import Session
from database import new_engine
from entities import Health

def showHistory(member_id):
  with Session(new_engine) as session:
    hhistory = session.scalars(select(Health).where(Health.member_id == member_id).order_by(Health.recorded_at.desc(), Health.health_id.desc())).all()

    if not hhistory:
      print("user has no records to show :(")
      return

    for hRecord in hhistory:
      print(member_id)
      print("Heart Rate: ", hRecord.heart_rate)
      print("Weight: ", hRecord.weight)
      print("Record Date: ", hRecord.recorded_at)