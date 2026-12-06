from database import Base, new_engine
from entities import Room
# use the base "create_all" to make all of the things every main run
Base.metadata.create_all(new_engine)