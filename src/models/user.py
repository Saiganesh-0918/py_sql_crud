class User:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

    def create_user(self, db_connection):
        query = "INSERT INTO users (name, email) VALUES (?, ?)"
        db_connection.execute(query, (self.name, self.email))
        db_connection.commit()

    @staticmethod
    def read_user(db_connection, user_id):
        query = "SELECT * FROM users WHERE id = ?"
        cursor = db_connection.execute(query, (user_id,))
        return cursor.fetchone()

    def update_user(self, db_connection):
        query = "UPDATE users SET name = ?, email = ? WHERE id = ?"
        db_connection.execute(query, (self.name, self.email, self.id))
        db_connection.commit()

    @staticmethod
    def delete_user(db_connection, user_id):
        query = "DELETE FROM users WHERE id = ?"
        db_connection.execute(query, (user_id,))
        db_connection.commit()