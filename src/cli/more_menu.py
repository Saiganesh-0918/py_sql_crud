def display_more_menu():
    print("More Menu Options:")
    print("1. View All Users")
    print("2. Search User by Email")
    print("3. Update User Email")
    print("4. Delete User by ID")
    print("5. Exit More Menu")

def view_all_users(user_service):
    users = user_service.get_all_users()
    for user in users:
        print(f"ID: {user.id}, Name: {user.name}, Email: {user.email}")

def search_user_by_email(user_service):
    email = input("Enter the email of the user to search: ")
    user = user_service.get_user_by_email(email)
    if user:
        print(f"User found: ID: {user.id}, Name: {user.name}, Email: {user.email}")
    else:
        print("User not found.")

def update_user_email(user_service):
    user_id = int(input("Enter the ID of the user to update: "))
    new_email = input("Enter the new email: ")
    success = user_service.update_user_email(user_id, new_email)
    if success:
        print("User email updated successfully.")
    else:
        print("Failed to update user email.")

def delete_user_by_id(user_service):
    user_id = int(input("Enter the ID of the user to delete: "))
    success = user_service.delete_user(user_id)
    if success:
        print("User deleted successfully.")
    else:
        print("Failed to delete user.")

def more_menu(user_service):
    while True:
        display_more_menu()
        choice = input("Select an option: ")
        if choice == '1':
            view_all_users(user_service)
        elif choice == '2':
            search_user_by_email(user_service)
        elif choice == '3':
            update_user_email(user_service)
        elif choice == '4':
            delete_user_by_id(user_service)
        elif choice == '5':
            break
        else:
            print("Invalid choice. Please try again.")