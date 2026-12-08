from sqlalchemy import create_engine, URL, text
from sqlalchemy.orm import declarative_base, Session
from getpass import getpass

url = URL.create(
  "postgresql+psycopg2",
  username="postgres",
  password=getpass("Password plz: "),
  host="localhost",
  port=5433,
  database="fitness-project"
)

new_engine = create_engine(url, echo=True, hide_parameters=True)

Base = declarative_base()

# create the db trigger, this will allow us to stop class overbooking
def createTrigger():
  with Session(new_engine) as session:

    session.execute(text("""
      CREATE OR REPLACE FUNCTION checkCap()
      RETURNS TRIGGER AS $$
      BEGIN

        IF (
          SELECT COUNT(*)
          FROM registration
          WHERE class_id = NEW.class_id
        ) >= (
          SELECT capacity
          FROM fitness_class
          WHERE class_id = NEW.class_id
        ) THEN
          RAISE EXCEPTION 'This class is full >:('
          # integrity error
          USING ERRCODE = 'check_violation'
        END IF;

        RETURN NEW;

      END
      $$ LANGUAGE plgsql;
    """))

    session.execute(text("""
      DROP TRIGGER IF EXISTS cap_trigger ON registration;

      CREATE TRIGGER cap_trigger
      BEFORE INSERT ON registration
      FOR EACH ROW
      EXECUTE FUNCTION checkCap();
    """))

    session.commit()
    print("Trigger made :D")

def createView():
  with Session(new_engine) as session:
    session.execute(text("""
      CREATE OR REPLACE VIEW trainer_schedule AS
      SELECT
        fitness_class.class_id,
        fitness_class.trainer_id,
        fitness_class.name AS class_name,
        room.name AS room_name,
        fitness_class.start_time,
        fitness_class.end_time,
        fitness_class.capacity

      FROM fitness_class
      JOIN room
        ON fitness_class.room_id = room.room_id;
    """))

    session.commit()
    print("View made :D")
