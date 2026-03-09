"""In-memory user repository.

This replaces the SQLite-backed repository so the app can run
without any database setup. Data is stored in a process-local
list for testing and demo purposes. Note: data is not persistent
and will be lost when the server restarts.
"""

users_store = []
_user_id = 1

class UserRepository:
    @staticmethod
    def create_user(name, email):
        global _user_id
        user = {
            'id': _user_id,
            'name': name,
            'email': email
        }
        users_store.append(user)
        _user_id += 1
        return user

    @staticmethod
    def get_user(user_id):
        for u in users_store:
            if u['id'] == user_id:
                return u
        return None

    @staticmethod
    def update_user(user_id, name, email):
        for u in users_store:
            if u['id'] == user_id:
                u['name'] = name
                u['email'] = email
                return u
        return None

    @staticmethod
    def delete_user(user_id):
        global users_store
        users_store = [u for u in users_store if u['id'] != user_id]

    @staticmethod
    def get_all_users():
        return list(users_store)