-- ============================================================
-- LAB3 - Sistema de Gestión de Usuarios
-- ============================================================

CREATE DATABASE IF NOT EXISTS lab3_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE lab3_db;

CREATE TABLE IF NOT EXISTS usuarios (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    nombre     VARCHAR(100)                    NOT NULL,
    email      VARCHAR(150)                    NOT NULL UNIQUE,
    password   VARCHAR(255)                    NOT NULL,
    rol        ENUM('admin', 'usuario')        NOT NULL DEFAULT 'usuario',
    created_at TIMESTAMP                       DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Usuario administrador por defecto
-- Contraseña: admin123  (hash generado por setup_db.py)
-- Ejecutar setup_db.py en lugar de este INSERT para generar el hash correcto
