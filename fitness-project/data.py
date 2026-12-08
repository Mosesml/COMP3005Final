from database import new_engine
from sqlalchemy.orm import Session
from entities import Member, Trainer, Admin, Room

def dataAdd():
  with Session(new_engine) as session:

    session.add_all([
      Member(name="bob", email="bob@example.com", password="bobpassword", target_weight=100),
      Member(name="bob2", email="bob2@example.com", password="bob2password", target_weight=200),
      Trainer(name="bob trainer", email="bobtrainer@example.com", password="bobtrainerpassword"),
      Trainer(name="bob trainer 2", email="bobtrainer2@example.com", password="bobtrainer2password"),
      Admin(name="bob admin", email="bobadmin@example.com", password="bobadminpassword"),
      Room(name="Bob's Room", capacity=20),
      Room(name="Bob2's Room", capacity=67)
    ])

    session.commit()

if __name__ == "__main__":
  dataAdd()