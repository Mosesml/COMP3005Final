from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import new_engine
from entities import Member

# ● User Registration: Create a new member with unique email and basic profile info. -

def register_member(name, email, password):
  name = name.strip()
  email = email.strip().lower()

  if not name or not email or not password:
    print("missing reqs, try entering again")
    return
  # from sqlalc docs, starting a seesion for us to create a member
  with Session(new_engine) as session:
    # first lets check if this already exists
    if session.scalars(select(Member).where(Member.email == email)) is not None:
      print("THIS ALREADY EXISTS HA")
      return
  # create the member by passing in the given params, this allows us to create the user temp, kind like a constructor
    member = Member(name=name, email=email, password=password)
    # add em up
    session.add(member)

    # the way we finilize this member is by commiting
    try:
      session.commit()
      print("Member added les go!")
    except IntegrityError:
      session.rollback()
      print("Failed, error occured when adding member")