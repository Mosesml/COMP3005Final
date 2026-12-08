from sqlalchemy import select, func
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import Member, Health

# ● Member Lookup: Search by name (case-insensitive) and view current goal and last metric. No editing rights. -

def member_lookup(name):
  # from sqlalc docs, starting a seesion for us to create a member
  with Session(new_engine) as session:
    # first lets check if this already exists
    # case insensitive, we can just ignore capitilization
    members = session.scalars(select(Member).where(func.lower(Member.name) == name.strip().lower())).all()

    # if there are no members with this lookup
    if not members:
      print("No members found under that seach query D:")
      return
    for member in members:
      # long line for something pretty simple, we find the member with the more recent record date by ordering by descending and pickiing the top one
      # the health_id is just a tiebreaker
      lastMetrics = session.scalar(select(Health).where(Health.member_id == member.member_id).order_by(Health.recorded_at.desc(), Health.health_id.desc()).limit(1))

      print("Name:", member.name)
      print("Weight Target:", member.target_weight)

      if lastMetrics:
        print("Weight:", lastMetrics.weight)
        print("Heart Rate:", lastMetrics.heart_rate)
        print("Record At:", lastMetrics.recorded_at)
      else:
        print("No Records")