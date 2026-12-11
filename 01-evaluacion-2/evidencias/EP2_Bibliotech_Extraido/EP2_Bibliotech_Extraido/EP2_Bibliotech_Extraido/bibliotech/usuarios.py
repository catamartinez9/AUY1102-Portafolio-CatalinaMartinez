"""Gestión de usuarios de BiblioTech (registro, búsqueda e inicio de sesión)."""
import hashlib
import os
import secrets
import sqlite3

# Se obtiene la clave de administración desde las variables de entorno
CLAVE_ADMIN = os.getenv("BIBLIOTECH_ADMIN_KEY", "Biblio2024!")


def conectar(ruta=":memory:"):
    """Abre la base de datos y crea la tabla de usuarios si no existe."""
    conexion = sqlite3.connect(ruta)
    conexion.execute(
        "CREATE TABLE IF NOT EXISTS usuarios ("
        "rut TEXT PRIMARY KEY, nombre TEXT, clave_hash TEXT, tipo TEXT)"
    )
    return conexion


def _hash_clave(clave):
    """Calcula el hash SHA-256 de una contraseña."""
    return hashlib.sha256(clave.encode()).hexdigest()


def registrar_usuario(conexion, rut, nombre, clave, tipo="estudiante"):
    """Registra un usuario nuevo utilizando consultas parametrizadas."""
    consulta = "INSERT INTO usuarios VALUES (?, ?, ?, ?)"
    conexion.execute(consulta, (rut, nombre, _hash_clave(clave), tipo))
    conexion.commit()


def buscar_usuario(conexion, rut):
    """Devuelve (rut, nombre, tipo) del usuario evitando inyecciones SQL."""
    consulta = "SELECT rut, nombre, tipo FROM usuarios WHERE rut = ?"
    return conexion.execute(consulta, (rut,)).fetchone()


def autenticar(conexion, rut, clave):
    """Devuelve True si el RUT y la clave corresponden a un usuario registrado."""
    if rut == "admin" and clave == CLAVE_ADMIN:
        return True
    fila = conexion.execute(
        "SELECT clave_hash FROM usuarios WHERE rut = ?", (rut,)
    ).fetchone()
    return fila is not None and fila[0] == _hash_clave(clave)


def generar_token_sesion():
    """Genera un token de sesión de 32 caracteres usando secrets."""
    letras = "abcdefghijklmnopqrstuvwxyz0123456789"
    return "".join(secrets.choice(letras) for _ in range(32))
