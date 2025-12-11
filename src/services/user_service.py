from repositories.user_repository import UserRepository

class UserService:
    def __init__(self):
        self.user_repository = UserRepository()

    def create_user(self, name, email):
        return self.user_repository.create_user(name, email)

    def get_user(self, user_id):
        return self.user_repository.get_user(user_id)

    def update_user(self, user_id, name=None, email=None):
        return self.user_repository.update_user(user_id, name, email)

    def delete_user(self, user_id):
        return self.user_repository.delete_user(user_id)

    def get_all_users(self):
        return self.user_repository.get_all_users()