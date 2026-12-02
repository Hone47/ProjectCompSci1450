import tkinter as tk
from tkinter import messagebox
import secrets

licenses = []
current_license = None
root = tk.Tk()
root.title("Driver's Liscence DB")
root.geometry("500x400")


class DriverLicense:
    def __init__(self, name, address, gender, height, eyes, license_id=None, delivery_status=False):
        self.id = license_id if license_id else create_driverliscenceID()
        self.name = name
        self.delivery_status = delivery_status
        self.address = address
        self.gender = gender
        self.height = height
        self.eyes = eyes
        
        
    def save(self, filename="licenses.txt"):
      try:
        with open(filename, "a") as f:
            f.write(f"{self.id},{self.name},{self.delivery_status},{self.address},"
                    f"{self.gender},{self.height},{self.eyes}\n")
            messagebox.showinfo("Sucess", "License Added")    

      except Exception as e:
        print("Error saving license:", e)
    
    def create_deliveryOrder(self):
      self.delivery_status = "Pending"
      
    def delete_deliveryOrder(self):
      self.delivery_status = False

def save_database():
    with open("licenses.txt", "w") as f:
        for license in licenses:
            f.write(f"{license.id},{license.name},{license.delivery_status},{license.address},{license.gender},{license.height},{license.eyes}\n")

def show_page(frame_to_show):
    searchid_page.pack_forget()
    deliveryOrder_page.pack_forget()
    createid_page.pack_forget()
    edit_page.pack_forget()
    frame_to_show.pack(fill="both", expand=True, padx=20, pady=20)


def confirm_edit(license):
    for l in licenses:
        if l.id == license.id:
            l.name = editNameEntry.get()
            l.address = editAddressEntry.get()
            l.gender = editGenderEntry.get()
            l.height = editHeightEntry.get()
            l.eyes = editEyesEntry.get()
    save_database()
   
    

def edit_license(license):
    global current_license
    current_license = license
    show_page(edit_page)

    editNameEntry.delete(0, tk.END)
    editNameEntry.insert(0, license.name)

    editAddressEntry.delete(0, tk.END)
    editAddressEntry.insert(0, license.address)

    editGenderEntry.delete(0, tk.END)
    editGenderEntry.insert(0, license.gender)

    editHeightEntry.delete(0, tk.END)
    editHeightEntry.insert(0, license.height)

    editEyesEntry.delete(0, tk.END)
    editEyesEntry.insert(0, license.eyes)

    
def toggle_delivery_status(lic, refresh_callback=None):
    if lic.delivery_status:
        lic.delete_deliveryOrder()
    else:
        lic.create_deliveryOrder()
    save_database()
    if refresh_callback:
        refresh_callback()


def create_delivery_order(lic):
    lic.create_deliveryOrder()
    save_database()
    search_userbyID()


def complete_delivery_order(lic):
    lic.delivery_status = "Completed"
    save_database()
    search_deliveryOrder(lic.id)
    

def load_database():
    try:
        with open("licenses.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")
                if len(data) < 7:
                    continue

                license_id = data[0]
                name = data[1]
                address = data[3]
                gender = data[4]
                height = data[5]
                eyes = data[6]

                # Reset delivery status every time the code reruns
                newLicense = DriverLicense(name, address, gender, height, eyes,
                                           license_id, False)
                licenses.append(newLicense)

        save_database()

    except FileNotFoundError:
        pass

def search_userbyID():
    user_id = searchIdEntry.get().strip()

    for widget in resultsFrame.winfo_children():
        widget.destroy()

    for license in licenses:
        if license.id == user_id:
            tk.Label(resultsFrame, text=f"Name: {license.name}").grid()
            tk.Label(resultsFrame, text=f"Address: {license.address}").grid()
            tk.Label(resultsFrame, text=f"Gender: {license.gender}").grid()
            tk.Label(resultsFrame, text=f"Height: {license.height}").grid()
            tk.Label(resultsFrame, text=f"Eyes: {license.eyes}").grid()

            if license.delivery_status == "Pending":
                tk.Label(resultsFrame, text="Order in Progress").grid()
            elif license.delivery_status == "Completed":
                tk.Label(resultsFrame, text="Order Completed").grid()
            else:
                tk.Button(
                    resultsFrame,
                    text="Create Delivery",
                    command=lambda l=license: create_delivery_order(l),
                ).grid()

            tk.Button(
                resultsFrame,
                text="Edit",
                command=lambda l=license: edit_license(l)).grid()
            return

    messagebox.showerror("Error", "License not found")
        
 
def search_deliveryOrder(user_id=None):
    target_id = (user_id if user_id is not None else deliveryIdEntry.get()).strip()

    for widget in deliveryResultsFrame.winfo_children():
        widget.destroy()

    for license in licenses:
        if license.id == target_id:
            if license.delivery_status == "Pending":
                status_text = "Order in Progress"
                status_color = "orange"
            elif license.delivery_status == "Completed":
                status_text = "Completed"
                status_color = "green"
            else:
                status_text = "No Order"
                status_color = "red"

            tk.Label(deliveryResultsFrame, text=f"Name: {license.name}").grid()
            tk.Label(deliveryResultsFrame, text=f"Address: {license.address}").grid()
            tk.Label(
                deliveryResultsFrame,
                text=f"Delivery Status: {status_text}",
                fg=status_color,
                font=("Arial", 10, "bold"),
            ).grid()

            if license.delivery_status == "Pending":
                tk.Button(
                    deliveryResultsFrame,
                    text="Mark Complete",
                    command=lambda l=license: complete_delivery_order(l),
                ).grid()
            return

    messagebox.showerror("Error", "License not found")

def create_driverliscenceID():
    return f"{secrets.randbelow(10000):04d}"


def createNewLicense():
    name = nameEntry.get()
    address = addressEntry.get()
    gender = genderEntry.get()
    height = heightEntry.get()
    eyes = eyesEntry.get()

    newLicense = DriverLicense(name, address, gender, height, eyes)
    licenses.append(newLicense)
    newLicense.save()


    nameEntry.delete(0, tk.END)
    addressEntry.delete(0, tk.END)
    genderEntry.delete(0, tk.END)
    heightEntry.delete(0, tk.END)
    eyesEntry.delete(0, tk.END)

    show_page(createid_page)
  



#Search Id page
       
searchid_page = tk.Frame(root)
searchid_content = (searchid_page)
searchTitle = tk.Label(searchid_page, text='Look Up License')
searchTitle.grid(pady=5)

searchIdLabel = tk.Label(searchid_page, text='Insert Id')
searchIdLabel.grid()

searchIdEntry = tk.Entry(searchid_page)
searchIdEntry.grid()
submitSearch = tk.Button(searchid_page, text="Search", command=search_userbyID)
submitSearch.grid() 

resultsFrame = tk.Frame(searchid_page)
resultsFrame.grid()

#==============================================================

# Edit page

edit_page = tk.Frame(root)

editTitle = tk.Label(edit_page, text="Edit Mode")
editTitle.grid()

editNameLabel = tk.Label(edit_page, text="Name")
editNameLabel.grid()
editNameEntry = tk.Entry(edit_page)
editNameEntry.grid()

editAddressLabel = tk.Label(edit_page, text="Address")
editAddressLabel.grid()
editAddressEntry = tk.Entry(edit_page)
editAddressEntry.grid()

editGenderLabel = tk.Label(edit_page, text="Gender")
editGenderLabel.grid()
editGenderEntry = tk.Entry(edit_page)
editGenderEntry.grid()

editHeightLabel = tk.Label(edit_page, text="Height")
editHeightLabel.grid()
editHeightEntry = tk.Entry(edit_page)
editHeightEntry.grid()

editEyesLabel = tk.Label(edit_page, text="Eyes")
editEyesLabel.grid()
editEyesEntry = tk.Entry(edit_page)
editEyesEntry.grid()

editBackButton = tk.Button(edit_page,text="Confirm Changes",command=lambda : confirm_edit(current_license))
editBackButton.grid()
editBackButton = tk.Button(edit_page, text="Back", command=lambda: show_page(searchid_page))
editBackButton.grid()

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

submit_newId =tk.Button(createid_content, command= createNewLicense, text="Submit", width=10)
submit_newId.grid()


#======================================

deliveryOrder_page  = tk.Frame(root)
deliveryOrder_content = (deliveryOrder_page)
label = tk.Label(deliveryOrder_content, text='Delivery Orders')
label.grid(pady=5)

tk.Label(deliveryOrder_content, text="Insert Id to Check Delivery").grid()
deliveryIdEntry = tk.Entry(deliveryOrder_content)
deliveryIdEntry.grid()
tk.Button(deliveryOrder_content, text="Check Delivery", command=search_deliveryOrder).grid(pady=4)

deliveryResultsFrame = tk.Frame(deliveryOrder_content)
deliveryResultsFrame.grid(pady=6)
#==================================

#initial page/initial load/initial display

load_database()
show_page(searchid_page)

#main bar that shows up to select your page
main_menubar = tk.Menu(root)
file_dropdown = tk.Menu(main_menubar, tearoff=0)
file_dropdown.add_command(
    label="Search License",
    command=lambda: show_page(searchid_page))
file_dropdown.add_command(label="Create License", command=lambda:show_page(createid_page))
file_dropdown.add_command(label="Delivery Orders", command=lambda:show_page(deliveryOrder_page))
main_menubar.add_cascade(label="File", menu=file_dropdown)
file_dropdown.add_command(label="Exit Program", command=root.quit)
root.config(menu=main_menubar)


root.mainloop()

