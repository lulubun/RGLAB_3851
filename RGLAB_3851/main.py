
contact_file = 'data/contacts.txt'

def add_contact(name, phone):
    with open(contact_file, 'a') as file:
        file.write(f'{name}: {phone}\n')

def view_contacts():
    print('Contact List:')
    try:
        with open(contact_file, 'r') as file:
            contacts = file.readlines()
            if contacts:
                for contact in contacts:
                    print(contact.strip())
            else:
                print('No contacts found.')
    except FileNotFoundError:
        print('No contacts found. Please add a contact first.')


def main():
    running = True
    while running:
        print('\nContact List Application')
        choice = input('Enter your choice: 1: Add Contact, 2: View Contacts, 3: Quit \n')
        if choice == '1':
            name = input('Enter contact name: ')
            phone = input('Enter contact phone number: ')
            add_contact(name, phone)
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            print('Exiting the application. Goodbye!')
            running = False
            break
        else:
            print('Invalid choice. Please try again.')



if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")