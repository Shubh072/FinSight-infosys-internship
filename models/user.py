from database.db import Database


class UserModel:

    @staticmethod
    def email_exists(email):
        """Check if a user with the given email already exists."""
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id FROM users WHERE email=%s",
            (email,)
        )
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        return user is not None

    @staticmethod
    def create_user(full_name, email, password):
        """Insert a new user into the database."""
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO users
            (full_name, email, password)
            VALUES (%s, %s, %s)
            """,
            (full_name, email, password)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def get_by_email(email):
        """Fetch a user record by email."""
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM users WHERE email=%s",
            (email,)
        )
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        return user

    @staticmethod
    def get_user_by_email(email):
        """Fetch a full user record by email (alias for get_by_email)."""
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM users WHERE email=%s",
            (email,)
        )
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        return user

    @staticmethod
    def update_password(user_id, hashed_password):
        """Update a user's password hash."""
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET password = %s WHERE id = %s",
            (hashed_password, user_id)
        )
        conn.commit()
        cursor.close()
        conn.close()
