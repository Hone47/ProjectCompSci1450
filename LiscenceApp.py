import tkinter as tk
from tkinter import messagebox
import secrets
import string

ALPHABET = string.ascii_letters + string.digits

root = tk.Tk()

root.title("Driver's Liscence DB")
root.geometry("500x400")

class DriverLicense:
    def __init__(self, name, deliver_status, address, gender, height, eyes):
        self.id = create_driverliscenceID()          # filled in automatically
        self.name = name
        self.delivery_status = deliver_status
        self.address = address
        self.gender = gender
        self.height = height
        self.eyes = eyes

def show_page(frame_to_show):
  "hides all apps pages, then packs chosen one"
  # add pages here
  searchid_page.pack_forget()
  deliveryOrder_page.pack_forget()
  createid_page.pack_forget()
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



searchid_page = tk.Frame(root)
label = tk.Label(searchid_page, text='Look Up License')
label.grid(pady=5)

createid_page = tk.Frame(root)
label = tk.Label(createid_page, text='Create Drivers License')
label.grid(pady=5)

deliveryOrder_page  = tk.Frame(root)
label = tk.Label(deliveryOrder_page, text='Delivery Orders')
label.grid(pady=5)


main_menubar = tk.Menu(root)
file_dropdown = tk.Menu(main_menubar, tearoff=0)
file_dropdown.add_command(label="Search License", command=lambda:show_page(searchid_page))
file_dropdown.add_command(label="Create License", command=lambda:show_page(createid_page))
file_dropdown.add_command(label="Delivery Orders", command=lambda:show_page(deliveryOrder_page))
main_menubar.add_cascade(label="File", menu=file_dropdown)
file_dropdown.add_command(label="Exit Program", command=root.quit)
root.config(menu=main_menubar)

root.mainloop()  
  



