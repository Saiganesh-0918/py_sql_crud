import os

# Database configuration
DATABASE = os.path.join(os.path.dirname(__file__), 'users.db')
DATABASE_URL = "sqlite:///./users.db"
DATABASE_NAME = "users.db"

# Credentials (not used for SQLite)
DATABASE_USER = "user"
DATABASE_PASSWORD = "password"
DATABASE_HOST = "localhost"
DATABASE_PORT = "5432"

# Flask configuration
DEBUG = True
SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')