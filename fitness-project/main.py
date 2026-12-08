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

def profileMenu(member_id):
  while True:
    print("Profile manager please select an option:")
    print("0. Update personal details:")
    print("1. Update your weight target!:")
    print("2. Update current weight:")
    print("3. Update HR:")
    print("4 Exit:")
    userChoice = input("Enter choice here: ")
    match userChoice:
      case "0":
        enteredName = input("Enter the name you would like to update to: ")
        enteredEmail = input("Enter the Email you would like to update to: ")

        updatePersonals(member_id, enteredName, enteredEmail)
      case "1":
        target_weight = float(input("Enter the new weight you would like to aim for: "))
        updateWeightTarget(member_id, target_weight)
      case "2":
        new_weight = float(input("Enter your most recent weight log: "))
        updateWeight(member_id, new_weight)
      case "3":
        new_hr = int(input("Enter your most recent heart rate: "))
        updateHeartRate(member_id, new_hr)
      case "4":
        return
      case "_":
        "Invalid choice"
        return
