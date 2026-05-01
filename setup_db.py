"""
Ejecutar una sola vez para crear la base de datos y el usuario admin inicial.
Uso: python setup_db.py
"""
import pymysql
from werkzeug.security import generate_password_hash
from config import Config


def setup():
    # Conectar sin seleccionar base de datos para poder crearla
    conn = pymysql.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        cursorclass=pymysql.cursors.DictCursor,
        charset='utf8mb4'
    )

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                f"CREATE DATABASE IF NOT EXISTS {Config.MYSQL_DB} "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
            cursor.execute(f"USE {Config.MYSQL_DB}")
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id         INT AUTO_INCREMENT PRIMARY KEY,
                    nombre     VARCHAR(100)             NOT NULL,
                    email      VARCHAR(150)             NOT NULL UNIQUE,
                    password   VARCHAR(255)             NOT NULL,
                    rol        ENUM('admin','usuario')  NOT NULL DEFAULT 'usuario',
                    created_at TIMESTAMP                DEFAULT CURRENT_TIMESTAMP
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
            """)

            admin_hash = generate_password_hash('admin123')
            try:
                cursor.execute(
                    "INSERT INTO usuarios (nombre, email, password, rol) VALUES (%s, %s, %s, %s)",
                    ('Administrador', 'admin@example.com', admin_hash, 'admin')
                )
                conn.commit()
                print("[OK] Base de datos inicializada.")
                print("[OK] Usuario admin creado:")
                print("     Email    : admin@example.com")
                print("     Password : admin123")
            except pymysql.err.IntegrityError:
                print("[INFO] El usuario admin ya existe, se omitió la inserción.")

    finally:
        conn.close()


if __name__ == '__main__':
    setup()
