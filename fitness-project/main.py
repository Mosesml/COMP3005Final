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

  while True:
    print("\nFitness Project for COMP 3005")
    print("0. Register as memeber")
    print("1. Login as Member!")
    print("2. Login as Trainer")
    print("3. Admin")
    print("4. Exit")

    userChoice = input("Enter choice here: ")
    match userChoice:
      case "0":
        enteredName = input("Enter your name: ")
        enteredEmail = input("Enter your email: ")
        enteredPass = input("Enter your password: ")

        register_member(enteredName, enteredEmail, enteredPass)
      case "1":
        enteredEmail = input("Enter your email: ")
        enteredPass = input("Enter your password: ")

        member_id = userLogin("member", enteredEmail, enteredPass)

        if member_id:
          print("Loggggedddd in!")
          memberMenu(member_id)
      case "2":
        enteredEmail = input("Enter your email: ")
        enteredPass = input("Enter your password: ")
        

        trainer_id = userLogin("trainer", enteredEmail, enteredPass)

        if trainer_id:
          print("Loggggedddd in!")
          trainerMenu(trainer_id)
      case "3":
        enteredEmail = input("Enter your email: ")
        enteredPass = input("Enter your password: ")

        admin_id = userLogin("admin", enteredEmail, enteredPass)

        if admin_id:
          print("Loggggedddd in!")
          adminMenu(admin_id)
      case "4":
        return
      case _:
        print("Invalid choice")
        return

def profileMenu(member_id):
  while True:
    print("\nProfile manager please select an option")
    print("0. Update personal details")
    print("1. Update your weight target!")
    print("2. Update current weight")
    print("3. Update HR")
    print("4 Exit")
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
      case _:
        print("Invalid choice")
        return
      
def healthMenu(member_id):
  while True:
      print("\nHealth Menu, please select an option")
      print("0. View Health History")
      print("1. Log Weight!")
      print("2. Log Heart Rate")
      print("3. Exit")
      userChoice = input("Enter choice here: ")
      match userChoice:
        case "0":
          showHistory(member_id)
        case "1":
          new_weight = float(input("Enter your most recent weight log: "))
          updateWeight(member_id, new_weight)
        case "2":
          new_hr = int(input("Enter your most recent heart rate: "))
          updateHeartRate(member_id, new_hr)
        case "3":
          return
        case _:
          print("Invalid choice")
          return

def memberMenu(member_id):
  while True:
      print("\nMember Menu, please select an option")
      print("0. Manage Profile")
      print("1. See Health History")
      print("2. Register for a group class!")
      print("3. Exit")
      userChoice = input("Enter choice here: ")
      match userChoice:
        case "0":
          profileMenu(member_id)
        case "1":
          healthMenu(member_id)
        case "2":
          seeClasses()
          class_id = int(input("Class ID: "))
          register(member_id, class_id)
        case "3":
          return
        case _:
          print("Invalid choice")
          return

def trainerMenu(trainer_id):
  while True:
      print("\nTrainer Menu, please select an option:")
      print("0. Lookup a member")
      print("1. View current Schedule")
      print("2. Exit")
      userChoice = input("Enter choice here: ")
      match userChoice:
        case "0":
          member_name = input("Member you want to lookup (name): ")
          member_lookup(member_name)
        case "1":
          schedule_view(trainer_id)
        case "2":
          return
        case _:
          print("Invalid choice")
          return


def adminMenu(admin_id):
  while True:
      print("\nAdmin Menu, please select an option")
      print("0. Create Class")
      print("1. Update Classes")
      print("2. Book Room")
      print("3. Exit")
      userChoice = input("Enter choice here: ")
      match userChoice:
        case "0":
          class_name = input("Input name of class to create: ")
          trainer_id = int(input("Trainer for class (ID): "))
          room_id = int(input("Room for class (ID): "))
          capacity = int(input("Class capacity: "))

          start_time = datetime.strptime(input("Start time (YYYY-MM-DD Hour:Minutes): "), "%Y-%m-%d %H:%M")
          end_time = datetime.strptime(input("End time (YYYY-MM-DD Hour:Minutes): "), "%Y-%m-%d %H:%M")

          createClass(admin_id, class_name, trainer_id, room_id, start_time, end_time, capacity)
        case "1":
          class_id = int(input("Class (ID): "))
          start_time = datetime.strptime(input("Start time (YYYY-MM-DD Hour:Minutes): "), "%Y-%m-%d %H:%M")
          end_time = datetime.strptime(input("End time (YYYY-MM-DD Hour:Minutes): "), "%Y-%m-%d %H:%M")

          updateClass(class_id, start_time, end_time)
        case "2":
          class_id = int(input("Class ID: "))
          room_id = int(input("Room for class (ID): "))

          bookRoom(class_id, room_id)
        case "3":
          return
        case _:
          print("Invalid choice")
          return

if __name__ == "__main__":
  main()