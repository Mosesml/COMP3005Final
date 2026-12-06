from database import Base, new_engine
import entities
# use the base "create_all" to make all of the things every main run
Base.metadata.create_all(new_engine)