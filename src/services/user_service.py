from repositories.user_repository import UserRepository
import re

class UserService:
    def __init__(self):
        self.user_repository = UserRepository()

    @staticmethod
    def validate_name(name):
        """Validate username: max 72 characters."""
        if not name:
            raise ValueError('Name is required')
        if len(name) > 72:
            raise ValueError('Name must not exceed 72 characters')
        return True

    @staticmethod
    def validate_email(email):
        """Validate email: must be a valid Gmail address."""
        if not email:
            raise ValueError('Email is required')
        
        # Gmail regex pattern
        gmail_pattern = r'^[a-zA-Z0-9._%+-]+@gmail\.com$'
        
        if not re.match(gmail_pattern, email):
            raise ValueError('Email must be a valid Gmail address (example@gmail.com)')
        
        return True

    def create_user(self, name, email):
        self.validate_name(name)
        self.validate_email(email)
        return self.user_repository.create_user(name, email)

    def get_user(self, user_id):
        return self.user_repository.get_user(user_id)

    def update_user(self, user_id, name=None, email=None):
        if name:
            self.validate_name(name)
        if email:
            self.validate_email(email)
        return self.user_repository.update_user(user_id, name, email)

    def delete_user(self, user_id):
        return self.user_repository.delete_user(user_id)

    def get_all_users(self):
        return self.user_repository.get_all_users()