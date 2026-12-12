# CLI Contact Directory (Dictionaries & Functions)

# TODO 1: Set up an empty dictionary to store contacts, where each key is a
#         contact's name (normalized consistently, e.g., stripped/title-cased)
#         and its value is their phone number or contact info.

# TODO 2: Define a function to ADD a contact. Check if the name already exists
#         in the dictionary so you don't accidentally overwrite an existing
#         entry without warning; otherwise store the new key-value pair.

# TODO 3: Define a function to VIEW all contacts. If the dictionary is empty,
#         print a helpful message; otherwise loop through the key-value pairs
#         and print them in a neatly aligned list.

# TODO 4: Define a function to SEARCH or UPDATE an existing contact by name.
#         If the name exists, show or update their info; if not, notify the
#         user cleanly without crashing.

# TODO 5: Define a function to DELETE a contact by name. Verify the contact
#         exists before removing it, and confirm deletion (or print a not-found
#         message).

# TODO 6: Create a main menu loop that displays options (1. Add, 2. View,
#         3. Search/Update, 4. Delete, 5. Quit), reads the user's choice,
#         calls the matching function, and exits cleanly when they choose Quit.

contacts = {

}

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
    if key not in dictionary:
        return "Contact not found"
    elif new_value == "":
        return f"Found {key}: {dictionary[key]}"
    else:
        dictionary[key] = new_value
        return f"Contact '{key}' updated!"
    

def delete_contact(dictionary, key):
    key = key.title().strip()
    if key not in dictionary:
        return "Contact not found"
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