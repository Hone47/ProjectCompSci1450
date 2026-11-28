import tkinter as tk
from tkinter import messagebox
import secrets
import string





licenses = []

root = tk.Tk()
root.title("Driver's Liscence DB")
root.geometry("500x400")

class DriverLicense:
    def __init__(self, name, address, gender, height, eyes, license_id=None, delivery_status=True):
        self.id = license_id if license_id else create_driverliscenceID()
        self.name = name
        self.delivery_status = delivery_status
        self.address = address
        self.gender = gender
        self.height = height
        self.eyes = eyes
        
        
    def save(self, filename="licenses.txt"):
        with open(filename, "a") as f:
            f.write(f"{self.id},{self.name},{self.delivery_status},{self.address},"
                    f"{self.gender},{self.height},{self.eyes}\n")
    
    def create_deliveryOrder(self):
      self.delivery_status = True
      
    def delete_deliveryOrder(self):
      self.delivery_status = False



def show_page(frame_to_show):
    searchid_page.pack_forget()
    deliveryOrder_page.pack_forget()
    createid_page.pack_forget()
    frame_to_show.pack(fill="both", expand=True, padx=20, pady=20)

def load_database():
    try:
        with open("licenses.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")

                license_id = data[0]
                name = data[1]
                deliverystatus = data[2]
                address = data[3]
                gender = data[4]
                height = data[5]
                eyes = data[6]

                if deliverystatus == "True":
                    deliverystatus = True
                else:
                    deliverystatus = False

                newLicense = DriverLicense(name, address, gender, height, eyes,
                                          license_id, deliverystatus)

                licenses.append(newLicense)

    except FileNotFoundError:
        pass

def search_userbyID(user_id):
  pass

def search_deliveryOrder(user_id):
  pass

def create_driverliscenceID():
   #ID 0-9999 format interger 4 characters wide and fill left spaces with zeros
    return f"{secrets.randbelow(10000):04d}"


def log_newuserinfo():
  #gather all the user info to be created into a License object
    name = nameEntry.get()
    address = addressEntry.get()
    gender = genderEntry.get()
    height = heightEntry.get()
    eyes = eyesEntry.get()
    newLicense = DriverLicense(name, address, gender, height, eyes)
    newLicense.save()
  



def display_licenses():
  #this function creates labels of license objects
    for widget in searchid_page.winfo_children():
        if widget not in [searchTitle, searchIdLabel, searchIdEntry]:
            widget.destroy()

    row = 3

    for license in licenses:
        licenseFrame = tk.Frame(searchid_page, bg="#F0F0F0")
        licenseFrame.grid(row=row, column=0, pady=5, padx=5, sticky="ew")

        tk.Label(licenseFrame, text=f"ID: {license.id}", bg="#F0F0F0").grid(row=0, column=0)
        tk.Label(licenseFrame, text=f"Name: {license.name}", bg="#F0F0F0").grid(row=1, column=0)
        tk.Label(licenseFrame, text=f"Address: {license.address}", bg="#F0F0F0").grid(row=2, column=0)
        tk.Label(licenseFrame, text=f"Gender: {license.gender}", bg="#F0F0F0").grid(row=3, column=0)
        tk.Label(licenseFrame, text=f"Height: {license.height}", bg="#F0F0F0").grid(row=4, column=0)
        tk.Label(licenseFrame, text=f"Eyes: {license.eyes}", bg="#F0F0F0").grid(row=5, column=0)

        tk.Button(licenseFrame, text="Edit").grid(row=0, column=1)

        row += 1
        
#Search Id page
       
searchid_page = tk.Frame(root)
searchid_content = (searchid_page)
searchTitle = tk.Label(searchid_page, text='Look Up License')
searchTitle.grid(pady=5)

searchIdLabel = tk.Label(searchid_page, text='Insert Id')
searchIdLabel.grid()

searchIdEntry = tk.Entry(searchid_page)
searchIdEntry.grid()
#===============================================================

#Create ID page

createid_page = tk.Frame(root)
createid_content = (createid_page)
createTitle = tk.Label(createid_content, text='Create Drivers License')
createTitle.grid(pady=5)

nameLabel = tk.Label(createid_content, text='Full Name')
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
#==================================

#initial page/initial load/initial display

load_database()
show_page(searchid_page)
display_licenses()

#main bar that shows up to select your page
main_menubar = tk.Menu(root)
file_dropdown = tk.Menu(main_menubar, tearoff=0)
file_dropdown.add_command(
    label="Search License",
    command=lambda: (show_page(searchid_page), display_licenses())
)
file_dropdown.add_command(label="Create License", command=lambda:show_page(createid_page))
file_dropdown.add_command(label="Delivery Orders", command=lambda:show_page(deliveryOrder_page))
main_menubar.add_cascade(label="File", menu=file_dropdown)
file_dropdown.add_command(label="Exit Program", command=root.quit)
root.config(menu=main_menubar)



root.mainloop()  
  


