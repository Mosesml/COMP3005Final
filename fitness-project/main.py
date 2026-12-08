from datetime import datetime
from getpass import getpass
from database import Base, new_engine, createTrigger, createView
import entities
from functions.user_login import userLogin
from functions.register_member import register_member
from functions.manage_profile import (updateWeightTarget, updateHeartRate, updatePersonals, updateWeight)
from functions.show_history import showHistory
from functions.group_registration import seeClasses, register
from functions.member_lookup import member_lookup
from functions.schedule_view import schedule_view
from functions.book_room import bookRoom
from functions.class_management import createClass, updateClass
# use the base "create_all" to make all of the things every main run
def main():
  Base.metadata.create_all(new_engine)
  createTrigger()
  createView()

def profileMenu