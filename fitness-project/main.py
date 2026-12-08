from database import Base, new_engine, createTrigger, createView
import entities
# use the base "create_all" to make all of the things every main run
def main():
  Base.metadata.create_all(new_engine)
  createTrigger()
  createView()