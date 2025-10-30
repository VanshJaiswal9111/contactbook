open ("contact.txt","+a")

def list_all_contacts(phonebook):
    with open("contact.txt" , "r") as doc :
        contacts = doc.readlines()

    if not phonebook:
        print("Phonebook is empty.")

    else:
        for contact in contacts:
            print("\n--- All Contacts ---")
            for name, number in phonebook.items():
                print(f"{name}: {number}")
            print("--------------------")
        
        
def view_contact(phonebook, name):
    with open("contact.txt", "r") as doc:
         contacts = doc.readlines()

    if name in phonebook:
        print(f"The phone number for '{name}' is: {phonebook[name]}")
    else:
        print(f"Contact '{name}' not found.")
        
        
def add_contact(phonebook, name, number):
    phonebook[name] = number

    name = input("Enter Name : ")
    number = input("Enter Phone Number : ")
    with open("contact.txt","a") as doc :
        doc.write(f"{name},{number}")
        doc.write("\n")

    print("Contact added successfully ") 


def delete_contact(phonebook, name):
    with open("contact.txt", "r") as doc:
        contacts = doc.readlines()

    for contact in contacts:
        contact = contact.rstrip("\n")
    if name in phonebook:
        del phonebook[name],email,address
        print(f"Contact '{name}' deleted successfully.")
    else:
        print(f"Contact '{name}' not found.")



def main():
    phonebook = {}

    while True:
        print("\nPhone Directory Menu:")
        print("1. List All Contacts")
        print("2. View Contact")
        print("3. Add Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            list_all_contacts(phonebook)
            
        elif choice == '2':
            name = input("Enter contact name to view: ")
            view_contact(phonebook, name)
            
        elif choice == '3':
            name = input("Enter contact name: ")
            number = input("Enter phone number: ")
            add_contact(phonebook, name, number)
            
        elif choice == '4':
            name = input("Enter contact name to delete: ")
            delete_contact(phonebook, name)
        
        elif choice == '5':
            print("Exiting Phone Directory. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

main()