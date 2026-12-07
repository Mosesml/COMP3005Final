# ● Health History: Log multiple metric entries; do not overwrite. Must support time-stamped entries.

from sqlalchemy import select, update
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import Member, Health

def showHistory(member_id):
  with Session(new_engine) as session:
    hhistory = session.scalars(select(Health).where(Health.member_id == member_id).order_by(Health.recorded_at.desc())).all()