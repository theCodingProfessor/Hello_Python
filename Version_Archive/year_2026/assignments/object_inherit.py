"""
Challenge 12: Using AppUser and AdminUser
"""
from AppUser import AppUser
from AdminUser import AdminUser


def main():
    # print(f'Welcome to Lab 12 Object Inheritance')
    # my_app_user = AppUser("Alice", "alice@example.com")
    # my_admin_user = AdminUser("Bob", "abc@.co", "Editor", 23)
    #
    # my_app_user.to_string()
    # my_admin_user.to_string()

    users = []

    while True:
        print("\n1. Create AppUser")
        print("2. Create AdminUser")
        print("3. View All Users")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Preferred Name: ")
            contact = input("Contact Data: ")
            user = AppUser(name, contact)
            users.append(user)
            print("AppUser created successfully.")

        elif choice == '2':
            name = input("Preferred Name: ")
            contact = input("Contact Data: ")
            role = input("Role (Guest, Client, Operator, Admin): ")
            user_id = int(input("User ID: "))
            admin = AdminUser(name, contact, role, user_id)
            users.append(admin)
            print("AdminUser created successfully.")

        elif choice == '3':
            if users:
                for u in users:
                    u.display_data()
            else:
                print("No users available.")

        elif choice == '4':
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == '__main__':
    main()
