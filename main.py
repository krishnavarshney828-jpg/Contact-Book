import ast

with open("contact_book.txt") as f :
    stored_data = f.read()

    if stored_data == "" :
        contacts = []
    else:
         contacts = ast.literal_eval(stored_data)


#Table of content
while True:
    print("==========CONTACT BOOK==========")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
    print("================================")

# what user want
    user_demands = int(input("Enter Your Choice : "))

# logic
    if user_demands == 1:
        # Adding New Contact
        contact = {}

        name = input("Enter Name : ")
        phone_no = (input("Enter Contact Number : "))
        email_id = input("Enter Email ID : ")

        contact["Name"] = name
        contact["Phone"] = phone_no
        contact["Email ID"] = email_id

        contacts.append(contact)

        with open("contact_book.txt", "w") as f :
            f.write(str(contacts))

        print("Contact added successfully")
        

    elif user_demands == 2:

        # View Contacts
        for contact in contacts :
            print("================================")
            print(f"Name : {contact['Name']}")
            print(f"Phone No. : {contact['Phone']}")
            print(f"Email I'D : {contact['Email ID']}")
            print("--------------------------------")
            
            
    elif user_demands == 3:

        # Search Contact 
        user_find = input("Enter name to search : ")

        for contact in contacts:
            if(contact["Name"].capitalize() == user_find.capitalize()):
                print("--------------------------------")
                print(f"Name : {contact['Name']}")
                print(f"Phone : {contact['Phone']}")
                print(f"Email ID : {contact['Email ID']}")
                print("--------------------------------")
                break
        else:
            print("Contact not found.")
        
            
        
    elif user_demands == 4:
        # Delete Contact

        user_delete = input("Enter name to delete : ")

        for contact in contacts:
            if(contact["Name"].capitalize() == user_delete.capitalize()):
                contacts.remove(contact)
                with open("contact_book.txt", "w") as f:
                    f.write(str(contacts))
                print("Contact deleted successfully")
                
                
        else:
            print("Contact not found.")

    # exit 
    elif user_demands == 5:
        break

    # Invalid Choice fill by the user
    else:
        print("Invalid Choice")

    continue_program = input("Do you want to continue? (yes/no): ")

    if continue_program.lower() == "no":
        print("Exiting Contact Book...")
        break


