from data_handler import load_contacts, save_contacts
def get_category():

    while True:

        print("\nSelect Category")
        print("1. Client")
        print("2. Vendor")
        print("3. Partner")

        choice = input("Enter your choice: ")

        match choice:

            case "1":
                return "Client"

            case "2":
                return "Vendor"

            case "3":
                return "Partner"

            case _:
                print("Invalid choice! Please try again.")

def add_contact():
    data = load_contacts()
    contacts = data["contacts"]

    name = input("Enter Name: ")
    company = input("Enter Company: ")

    # Email validation
    while True:
        email = input("Enter Email: ").strip()

        if "@" in email and "." in email.split("@")[-1]:
            break

        print("Invalid email! Enter a valid company email (example: name@company.com)")

    # Phone validation
    while True:
        phone = input("Enter Phone Number (10 digits): ").strip()

        if phone.isdigit() and len(phone) == 10:
            break

        print("Invalid phone number! Enter exactly 10 digits.")

    category = get_category()

    contact = {
        "id": len(contacts) + 1,
        "name": name,
        "company": company,
        "email": email,
        "phone": phone,
        "category": category
    }

    contacts.append(contact)

    save_contacts({"contacts": contacts})

    print("\nContact added successfully!")
def view_contacts():
    data = load_contacts()
    contacts = data["contacts"]

    if not contacts:
        print("\nNo contacts found!")
        return

    print("\n===== Contact List =====")

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print(f"Name     : {contact['name']}")
        print(f"Company  : {contact['company']}")
        print(f"Email    : {contact['email']}")
        print(f"Phone    : {contact['phone']}")
        print(f"Category : {contact['category']}")

def print_contact(contact):
    print("\n----------------------------")
    print(f"Name     : {contact['name']}")
    print(f"Company  : {contact['company']}")
    print(f"Email    : {contact['email']}")
    print(f"Phone    : {contact['phone']}")
    print(f"Category : {contact['category']}")
    print("----------------------------")

def search_contact():
    data = load_contacts()
    contacts = data["contacts"]

    if not contacts:
        print("\nNo contacts found!")
        return

    print("\nSearch By")
    print("1. Name")
    print("2. Company")
    print("3. Category")

    choice = input("Enter your choice: ")
    keyword = input("Enter search keyword: ").strip().lower()

    found = False

    for contact in contacts:

        match choice:

            case "1":
                if keyword in contact["name"].lower():
                    print_contact(contact)
                    found = True

            case "2":
                if keyword in contact["company"].lower():
                    print_contact(contact)
                    found = True

            case "3":
                if keyword in contact["category"].lower():
                    print_contact(contact)
                    found = True

            case _:
                print("Invalid choice!")
                return

    if not found:
        print("\nNo matching contacts found!")
def update_contact():
    data = load_contacts()
    contacts = data["contacts"]

    if not contacts:
        print("\nNo contacts found!")
        return

    keyword = input("Enter name to search: ").strip().lower()

    matched_contacts = []

    for contact in contacts:
        if keyword in contact["name"].lower():
            matched_contacts.append(contact)

    if not matched_contacts:
        print("\nContact not found!")
        return

    print("\nMatching Contacts:")

    for index, contact in enumerate(matched_contacts, start=1):
        print(f"\n{index}.")
        print(f"Name     : {contact['name']}")
        print(f"Company  : {contact['company']}")
        print(f"Email    : {contact['email']}")
        print(f"Phone    : {contact['phone']}")
        print(f"Category : {contact['category']}")

    try:
        choice = int(input("\nEnter the Sequence(id) number to update: "))

        if choice < 1 or choice > len(matched_contacts):
            print("Invalid choice!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    selected_contact = matched_contacts[choice - 1]

    print("\nLeave blank to keep the current value.")

    name = input(f"Name ({selected_contact['name']}): ").strip()
    company = input(f"Company ({selected_contact['company']}): ").strip()
    email = input(f"Email ({selected_contact['email']}): ").strip()
    phone = input(f"Phone ({selected_contact['phone']}): ").strip()

    change = input("Do you want to change the category? (y/n): ").strip().lower()
    for contact in contacts:
        if contact["email"] == selected_contact["email"]:

            if name:
                contact["name"] = name

            if company:
                contact["company"] = company

            if email:
                contact["email"] = email

            if phone:
                contact["phone"] = phone

            if change == "y":
                contact["category"] = get_category()

            break

    save_contacts({"contacts": contacts})
    print("\nContact updated successfully!")
def delete_contact():
    data = load_contacts()
    contacts = data["contacts"]

    if not contacts:
        print("\nNo contacts found!")
        return

    keyword = input("Enter name to search: ").strip().lower()

    matched_contacts = []

    for contact in contacts:
        if keyword in contact["name"].lower():
            matched_contacts.append(contact)

    if not matched_contacts:
        print("\nContact not found!")
        return

    print("\nMatching Contacts:")

    for index, contact in enumerate(matched_contacts, start=1):
        print(f"\n{index}.")
        print_contact(contact)

    try:
        choice = int(input("\nEnter the Sequence(id) number to delete: "))

        if not 1 <= choice <= len(matched_contacts):
            print("Sequence id does not exist!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    contact = matched_contacts[choice - 1]

    confirm = input(
        f"\nAre you sure you want to delete '{contact['name']}'? (y/n): "
    ).strip().lower()

    if confirm == "y":
        contacts.remove(contact)
        save_contacts({"contacts": contacts})
        print("\nContact deleted successfully!")
    else:
        print("\nDeletion cancelled.")