contacts = {}
while True:
    print("\n1. Add 2. Search 3. Delete 4. View All 5. Exit")
    choice = input("Choose: ")

    if choice == '1':
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        contacts[name] = phone
    elif choice == '2':
        name = input("Enter name to search: ")
        print("Phone:", contacts.get(name, "Not found"))
    elif choice == '3':
        name = input("Enter name to delete: ")
        contacts.pop(name, None)
    elif choice == '4':
        for n, p in contacts.items():
            print(n, ":", p)
    elif choice == '5':
        break
