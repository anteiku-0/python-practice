# CLI Contact Directory (Dictionaries & Functions)
import json

FILE_PATH = "contacts.json"

def save_contacts(filepath, dictionary):
    with open(filepath, "w") as file:
        json.dump(dictionary, file, indent=4)

def load_contacts(filepath):
    try:
        with open(filepath, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

contacts = load_contacts(FILE_PATH)

def add_contact(dictionary, pair):
    key, value = pair
    key = key.title().strip()
    if key in dictionary:
        return(f"Contact '{key}' already exists! Cannot add a new contact with this name.")
    dictionary[key] = value
    return f"Contact '{key}' added."

def view_all_contacts(dictionary):
    if len(dictionary) == 0:
        return('You have no contacts to display.')
    result = "Contact List:\n"
    for key, value in dictionary.items():
        result += f'{key.title().strip()}: {value}\n'
    return result

def search_or_update_contact(dictionary, pair):
    key, new_value = pair
    key = key.title().strip()
    new_value = new_value.strip()
    if key not in dictionary:
        return "Contact not found."
    elif new_value == "": #this conditional will catch the empty string passed in the new_value conditional
        return f"Found {key}: {dictionary[key]}" 
    else:
        dictionary[key] = new_value
        return f"Contact '{key}' updated!"

def delete_contact(dictionary, key):
    key = key.title().strip()
    if key not in dictionary:
        return "Contact not found."
    else:
        dictionary.pop(key)
        return f"Contact '{key}' deleted successfully!"

close_directory = False

options = ("1. Add Contact", "2. View All Contacts", "3.Search/Update Contact", "4. Delete Contact", "5. Quit Directory")

while close_directory != True:
    print("please select an option by typing its number:")
    for option in options:
        print(option)
    user_selection = input(">>").strip()

    if user_selection == "1":
        name = input("Enter contact name: ")
        phone_number = input("Enter phone number: ")
        print(add_contact(contacts, (name, phone_number)))
        save_contacts(FILE_PATH, contacts)

    elif user_selection == "2":
        print(view_all_contacts(contacts))

    elif user_selection == "3":
            name = input("Enter contact name to search: ")
            search_result = search_or_update_contact(contacts, (name, "")) #This will trigger the update call by passing an empty string to new_value
            print(search_result)

            if search_result != "Contact not found.": #if key exists in dictionary
                choice = input("Do you want to update this number? (y/n): ").lower().strip() 
                if choice == "y":
                    new_number = input("Enter new phone number: ")
                    print(search_or_update_contact(contacts, (name, new_number)))
                    save_contacts(FILE_PATH, contacts)

    elif user_selection == "4":
        name = input("Enter the name of the contact to delete: ")
        print(delete_contact(contacts, name))
        save_contacts(FILE_PATH, contacts)

    elif user_selection == "5":
        print("You have exited the app.")
        close_directory = True

    else:
        print("please select valid option or enter 5 to exit program")