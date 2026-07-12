from contact import (
    add_contact,
    view_contacts,
    search_contact,
    update_contact,
    delete_contact,
)

def main():
    while True:
        print("\n===== Vendor Billing Management System =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        match choice:
            case "1":
                add_contact()

            case "2":
                view_contacts()

            case "3":
                search_contact()

            case "4":
                update_contact()

            case "5":
                delete_contact()

            case "6":
                print("\nThank you for using Vendor Billing Management System!")
                break

            case _:
                print("\nInvalid choice! Please try again.")

if __name__ == "__main__":
    main()