import unittest
from src.db import get_db_connection
from src.repositories.user_repository import UserRepository

class TestUserCRUD(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.connection = get_db_connection()
        cls.user_repo = UserRepository(cls.connection)

    def test_create_user(self):
        user = {'name': 'John Doe', 'email': 'john@example.com'}
        created_user = self.user_repo.create_user(user)
        self.assertIsNotNone(created_user['id'])
        self.assertEqual(created_user['name'], user['name'])
        self.assertEqual(created_user['email'], user['email'])

    def test_read_user(self):
        user = {'name': 'Jane Doe', 'email': 'jane@example.com'}
        created_user = self.user_repo.create_user(user)
        fetched_user = self.user_repo.get_user(created_user['id'])
        self.assertEqual(fetched_user['name'], user['name'])
        self.assertEqual(fetched_user['email'], user['email'])

    def test_update_user(self):
        user = {'name': 'John Smith', 'email': 'johnsmith@example.com'}
        created_user = self.user_repo.create_user(user)
        updated_user = {'name': 'John Updated', 'email': 'johnupdated@example.com'}
        self.user_repo.update_user(created_user['id'], updated_user)
        fetched_user = self.user_repo.get_user(created_user['id'])
        self.assertEqual(fetched_user['name'], updated_user['name'])
        self.assertEqual(fetched_user['email'], updated_user['email'])

    def test_delete_user(self):
        user = {'name': 'Delete Me', 'email': 'delete@example.com'}
        created_user = self.user_repo.create_user(user)
        self.user_repo.delete_user(created_user['id'])
        fetched_user = self.user_repo.get_user(created_user['id'])
        self.assertIsNone(fetched_user)

    @classmethod
    def tearDownClass(cls):
        cls.connection.close()

if __name__ == '__main__':
    unittest.main()