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
        self.id = create_driverliscenceID()         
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

def save(self, filename="licenses.txt"):
        with open(filename, "a") as f:
            f.write(f"{self.id},{self.name},{self.issue_date},{self.address},"
                    f"{self.gender},{self.height},{self.eyes}\n")
            

def log_newuserinfo():
    name = nameEntry.get()
    address = addressEntry.get()
    gender = genderEntry.get()
    height = heightEntry.get()
    eyes = eyesEntry.get()

    newLicense = DriverLicense(name, address, gender, height, eyes)
    newLicense.save()
  

searchid_page = tk.Frame(root)
searchid_content = (searchid_page)
label = tk.Label(searchid_content, text='Look Up License')
label.grid(pady=5)


createid_page = tk.Frame(root)
createid_content = (createid_page)
label = tk.Label(createid_content, text='Create Drivers License')
label.grid(pady=5)

nameLabel = tk.Label(createid_content,text ='Full Name')
nameLabel.grid()
nameEntry = tk.Entry(createid_content)
nameEntry.grid()

addressLabel = tk.Label(createid_content,text ='Address')
addressLabel.grid()
addressEntry = tk.Entry(createid_content)
addressEntry.grid()


genderLabel = tk.Label(createid_content,text ='M/F?')
genderLabel.grid()
genderEntry = tk.Entry(createid_content)
genderEntry.grid()


heightLabel = tk.Label(createid_content,text ='Height')
heightLabel.grid()
heightEntry = tk.Entry(createid_content)
heightEntry.grid()

eyesLabel = tk.Label(createid_content,text ='Eye Colour')
eyesLabel.grid()
eyesEntry = tk.Entry(createid_content)
eyesEntry.grid()

submit_newId =tk.Button(createid_content, command= log_newuserinfo, text="Submit", width=10)
submit_newId.grid()

deliveryOrder_page  = tk.Frame(root)
deliveryOrder_content = (deliveryOrder_page)
label = tk.Label(deliveryOrder_content, text='Delivery Orders')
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
  


