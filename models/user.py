from models.db import get_connection
from werkzeug.security import generate_password_hash, check_password_hash


class User:

    @staticmethod
    def get_all():
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, email, rol, created_at FROM usuarios ORDER BY id"
                )
                return cursor.fetchall()
        finally:
            conn.close()

    @staticmethod
    def get_by_id(user_id):
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, email, rol FROM usuarios WHERE id = %s",
                    (user_id,)
                )
                return cursor.fetchone()
        finally:
            conn.close()

    @staticmethod
    def get_by_email(email):
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT * FROM usuarios WHERE email = %s",
                    (email,)
                )
                return cursor.fetchone()
        finally:
            conn.close()

    @staticmethod
    def create(nombre, email, password, rol):
        hashed = generate_password_hash(password)
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO usuarios (nombre, email, password, rol) VALUES (%s, %s, %s, %s)",
                    (nombre, email, hashed, rol)
                )
            conn.commit()
            return True
        finally:
            conn.close()

    @staticmethod
    def update(user_id, nombre, email, rol, password=None):
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                if password:
                    hashed = generate_password_hash(password)
                    cursor.execute(
                        "UPDATE usuarios SET nombre=%s, email=%s, password=%s, rol=%s WHERE id=%s",
                        (nombre, email, hashed, rol, user_id)
                    )
                else:
                    cursor.execute(
                        "UPDATE usuarios SET nombre=%s, email=%s, rol=%s WHERE id=%s",
                        (nombre, email, rol, user_id)
                    )
            conn.commit()
            return True
        finally:
            conn.close()

    @staticmethod
    def delete(user_id):
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("DELETE FROM usuarios WHERE id = %s", (user_id,))
            conn.commit()
            return True
        finally:
            conn.close()

    @staticmethod
    def verify_password(stored_password, provided_password):
        return check_password_hash(stored_password, provided_password)
