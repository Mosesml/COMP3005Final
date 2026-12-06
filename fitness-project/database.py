from sqlalchemy import create_engine, URL
from sqlalchemy.orm import declarative_base
from getpass import getpass

url = URL.create(
  "postgresql+psycopg2:",
  username="postgres",
  password=getpass("Password plz: "),
  host="localhost",
  port="5433",
  database="fitness-project"
)

new_engine = create_engine(url, echo=True)

Base = declarative_base()