def display_menu():
    print("Welcome to the User Management System")
    print("Please select an option:")
    print("1. Create User")
    print("2. Read User")
    print("3. Update User")
    print("4. Delete User")
    print("5. More Options")
    print("6. Exit")

def get_user_choice():
    choice = input("Enter your choice (1-6): ")
    return choice

def main_menu():
    while True:
        display_menu()
        choice = get_user_choice()

        if choice == '1':
            # Call function to create user
            pass
        elif choice == '2':
            # Call function to read user
            pass
        elif choice == '3':
            # Call function to update user
            pass
        elif choice == '4':
            # Call function to delete user
            pass
        elif choice == '5':
            # Call more menu options
            pass
        elif choice == '6':
            print("Exiting the application.")
            break
        else:
            print("Invalid choice. Please try again.")