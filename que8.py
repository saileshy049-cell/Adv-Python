# Contact Book
contacts = {}

# Add contact
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    print("Contact added successfully!")

# Search contact
def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"{name}'s Number:", contacts[name])
    else:
        print("Contact not found!")

# Delete contact
def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")

# List all contacts
def list_contacts():
    if contacts:
        print("\nContact List:")
        for name, phone in contacts.items():
            print(name, ":", phone)
    else:
        print("No contacts available.")

# Menu-driven program
while True:
    print("\n--- Contact Book Menu ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. List Contacts")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        search_contact()
    elif choice == '3':
        delete_contact()
    elif choice == '4':
        list_contacts()
    elif choice == '5':
        print("Exiting Contact Book...")
        break
    else:
        print("Invalid choice! Try again.")