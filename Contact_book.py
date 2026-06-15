# CONTACT BOOK

contact = {}

def save_contact():
    file = open("contact.txt","w")
    for name, num in contact.items():
        file.write(f"{name},{num}\n")

    file.close()

def load_contact():
    try:
        file = open("contact.txt","r")
        for line in file:
            name, num = line.strip().split(",")
            contact[name] = num

        file.close()

    except FileNotFoundError:
        pass

    


def add_contact():

    name = input("Enter the name you want to save:")
    num = input("Enter the number:")
    contact[name] = num
    save_contact()
    print("Contact added successfully")

def view_contact():

    if len(contact) == 0:
        print("No Contact Saved")

    else:
        for name, num in contact.items():
            print(f"Name: {name}, Number: {num}")

def search_contact():
    name = input("Enter the name :")
    if name in contact:
        print(f"Name:{name}")
        print(f"Number:{contact[name]}")

    else:
        print("No Contact Found")

def update_contact():
    name = input("enter the name you want to edit")
    if name in contact:
        edit = input("What do you want to update:\n 1. Name \n 2. Number")
        if edit == "1":
            new_name = input("Enter the New Name:")
            contact[new_name] = contact[name]
            del contact[name]
            save_contact()
            print("Name Updated Successfully")

        elif edit == "2":
            new_num = input("Enter the New Number:")
            contact[name] = new_num
            save_contact()
            print("Number Updated Successfully")

        else:
            print("no contact found")

def delete_contact():
    name = input("Enter the name you want to delete:")
    if name in contact:
        del contact[name]
        save_contact()
        print("Contact deleted successfully")

    else:
        print('NO contact found')
    
load_contact()

while True:

    print("-->CONTACT BOOK <--")
    print("1. ADD CONTACT")
    print("2. VIEW CONTACT")
    print("3. SEARCH CONTACT")
    print("4. UPDATE CONTACT")
    print("5. DELETE CONTACT")
    print("6. EXIT")

    Choice = input("Enter Your Task \n")

    if Choice == "1":
        add_contact()
        input("Press any key to exit ...")

    elif Choice == "2":
        view_contact()
        input("Press any ket to exit ...")

    elif Choice == "3":
        search_contact()
        input("Press any ket to exit ...")

    elif Choice == "4":
        update_contact()
        input("Press any ket to exit ...")
    
    elif Choice  == "5":
        delete_contact()
        input("Press any ket to exit ...")
    
    elif Choice == "6":
        print("Thank You")
        break
    
    else:
        print("Invalid Choice")
