# LAB3 - Sistema de Login y CRUD de Usuarios
Aplicación web desarrollada con Python Flask y MySQL que incluye autenticación de usuarios y operaciones CRUD.

## Tecnologías
- Python 3.x
- Flask
- MySQL / MariaDB (XAMPP)
- Bootstrap 5

## Requisitos previos
- Python 3.x instalado
- XAMPP instalado y con MySQL corriendo

## Instalación y ejecución

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd LAB3
```

### 2. Crear entorno virtual
```bash
python -m venv venv
```

### 3. Activar entorno virtual
```bash
# Windows
venv\Scripts\activate
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Configurar variables de entorno
Copia el archivo `.env.example` y renómbralo a `.env`:
```bash
copy .env.example .env
```
Edita el `.env` con tus datos de MySQL:
```
SECRET_KEY=cambia-esta-clave-secreta
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DB=lab3_db
```

### 6. Crear la base de datos en MySQL
Abre el Shell de XAMPP y ejecuta:
```sql
mysql -u root
CREATE DATABASE lab3_db;
EXIT;
```

### 7. Inicializar las tablas y datos
```bash
python setup_db.py
```

### 8. Ejecutar la aplicación
```bash
python app.py
```

### 9. Abrir en el navegador
```
http://127.0.0.1:5000
```

## Credenciales de acceso
| Campo | Valor |
|-------|-------|
| Email | admin@example.com |
| Contraseña | admin123 |

## Funcionalidades
- Login con validación contra base de datos
- Sesión con Flask session
- Logout
- Listar usuarios
- Crear usuario
- Editar usuario
- Eliminar usuario con confirmación
