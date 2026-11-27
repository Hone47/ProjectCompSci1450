import tkinter as tk
from tkinter import messagebox
import secrets
import string


root = tk.Tk()

root.title("Driver's Liscence DB")
root.geometry("500 x 400")
ALPHABET = string.ascii_letters + string.digits

class DriverLicense:
    def __init__(self, name, issue_date, address, gender, height, eyes):
        self.id = create_driverliscenceID()          # filled in automatically
        self.name = name
        self.issue_date = issue_date  # "delivery" date
        self.address = address
        self.gender = gender
        self.height = height
        self.eyes = eyes

def show_page(frame_to_show):
  "hides all apps pages, then packs chosen one"
  # add pages here
  frame_to_show.pack(fill="both", expand=True, padx=20, pady=20)
  
  
def load_database():
  pass  
  
def log_newuser():
  pass

def log_newuserinfo(user_id):
  pass

def search_userbyID(user_id):
  pass

def create_deliveryOrder():
  pass

def delete_deliveryOrder():
  pass

def search_deliveryOrder():
  pass

def create_driverliscenceID():
    return f"{secrets.randbelow(10000):04d}"




