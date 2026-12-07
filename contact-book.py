def display_menu():
    """Display the main menu options."""
    print("\n" + "="*60)
    print("CONTACT BOOK MANAGER")
    print("="*60)
    print("1. Add a contact")
    print("2. Search for a contact")
    print("3. View all contacts")
    print("4. Delete a contact")
    print("5. Update a contact")
    print("6. Exit")
    print("="*60)


def add_contact(contacts):
    """Add a new contact to the contact book."""
    print("\nAdd a New Contact")
    print("-"*60)
    
    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
    
    # Check if contact already exists
    if any(contact['name'].lower() == name.lower() for contact in contacts):
        print(f"Contact '{name}' already exists!")
        return
    
    phone = input("Enter phone number: ").strip()
    if not phone:
        print("Phone number cannot be empty!")
        return
    
    email = input("Enter email address: ").strip()
    if not email:
        print("Email cannot be empty!")
        return
    
    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    
    contacts.append(contact)
    print(f"✓ Contact '{name}' added successfully!")


def search_contact(contacts):
    """Search for a contact by name."""
    if not contacts:
        print("\nContact book is empty!")
        return
    
    search_name = input("\nEnter name to search: ").strip()
    
    results = [c for c in contacts if search_name.lower() in c['name'].lower()]
    
    if not results:
        print(f"No contacts found matching '{search_name}'")
        return
    
    print("\n" + "-"*60)
    print("SEARCH RESULTS")
    print("-"*60)
    for i, contact in enumerate(results, 1):
        print(f"\n{i}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")
    print("-"*60)


def view_all_contacts(contacts):
    """Display all contacts in the contact book."""
    if not contacts:
        print("\nContact book is empty!")
        return
    
    print("\n" + "-"*60)
    print("ALL CONTACTS")
    print("-"*60)
    
    for i, contact in enumerate(contacts, 1):
        print(f"\n{i}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")
    
    print("\n" + "-"*60)
    print(f"Total contacts: {len(contacts)}")
    print("-"*60)


def delete_contact(contacts):
    """Delete a contact from the contact book."""
    if not contacts:
        print("\nContact book is empty!")
        return
    
    view_all_contacts(contacts)
    
    search_name = input("\nEnter name of contact to delete: ").strip()
    
    for i, contact in enumerate(contacts):
        if contact['name'].lower() == search_name.lower():
            confirm = input(f"Delete '{contact['name']}'? (yes/no): ").strip().lower()
            if confirm in ['yes', 'y']:
                deleted = contacts.pop(i)
                print(f"✓ Contact '{deleted['name']}' deleted successfully!")
            else:
                print("Delete cancelled.")
            return
    
    print(f"Contact '{search_name}' not found!")


def update_contact(contacts):
    """Update an existing contact's information."""
    if not contacts:
        print("\nContact book is empty!")
        return
    
    search_name = input("\nEnter name of contact to update: ").strip()
    
    for contact in contacts:
        if contact['name'].lower() == search_name.lower():
            print(f"\nUpdating contact: {contact['name']}")
            print("-"*60)
            print("Leave field empty to keep current value")
            print("-"*60)
            
            print(f"Current phone: {contact['phone']}")
            new_phone = input("Enter new phone number: ").strip()
            if new_phone:
                contact['phone'] = new_phone
            
            print(f"Current email: {contact['email']}")
            new_email = input("Enter new email address: ").strip()
            if new_email:
                contact['email'] = new_email
            
            print(f"✓ Contact '{contact['name']}' updated successfully!")
            print(f"  Phone: {contact['phone']}")
            print(f"  Email: {contact['email']}")
            return
    
    print(f"Contact '{search_name}' not found!")


def display_contact_details(contact):
    """Display details of a single contact."""
    print(f"Name: {contact['name']}")
    print(f"Phone: {contact['phone']}")
    print(f"Email: {contact['email']}")


def main():
    """Main function to run the contact book manager."""
    contacts = [
        {"name": "Alice Johnson", "phone": "555-1234", "email": "alice@example.com"},
        {"name": "Bob Smith", "phone": "555-5678", "email": "bob@example.com"},
        {"name": "Carol White", "phone": "555-9999", "email": "carol@example.com"}
    ]
    
    print("\n" + "="*60)
    print("Welcome to Contact Book Manager!")
    print("="*60)
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            search_contact(contacts)
        elif choice == '3':
            view_all_contacts(contacts)
        elif choice == '4':
            delete_contact(contacts)
        elif choice == '5':
            update_contact(contacts)
        elif choice == '6':
            print("\nThank you for using Contact Book Manager! Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
