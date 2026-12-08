from sqlalchemy import select
from sqlalchemy.orm import Session
from database import new_engine
from entities import Member, Trainer, Admin

def userLogin(userRole, userEmail, userPass):

  email = userEmail.strip().lower()

  with Session(new_engine) as session:
    if userRole == "member":
      currUser = session.scalar(select(Member).where(Member.email == email))
    elif userRole == "trainer":
      currUser = session.scalar(select(Trainer).where(Trainer.email == email))
    elif userRole == "admin":
      currUser = session.scalar(select(Admin).where(Admin.email == email))  
    else:
      return None

    if currUser is None or currUser.password != userPass:
      print("Invalid email or password")
      return None

    print("logged in")

    if userRole == "member":
      return currUser.member_id
    if userRole == "trainer":
      return currUser.trainer_id
    if userRole == "admin":
      return currUser.admin_id