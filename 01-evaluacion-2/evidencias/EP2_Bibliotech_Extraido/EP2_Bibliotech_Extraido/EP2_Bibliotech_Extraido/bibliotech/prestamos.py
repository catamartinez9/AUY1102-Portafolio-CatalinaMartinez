"""Reglas de préstamo de BiblioTech."""
from datetime import date, timedelta

VALOR_DIA_ATRASO = 500
MULTA_MAXIMA = 10000
DIAS_GRACIA_DOCENTE = 2


def calcular_multa(dias_atraso, tipo_usuario):
    """Calcula la multa en pesos por devolver un libro con atraso."""
    if tipo_usuario not in ("estudiante", "docente"):
        raise ValueError(f"Tipo de usuario no válido: {tipo_usuario}")
    if dias_atraso < 0:
        raise ValueError("Los días de atraso no pueden ser negativos")
    if dias_atraso == 0:
        return 0
    dias_cobrables = dias_atraso
    if tipo_usuario == "docente":
        dias_cobrables = max(0, dias_atraso - DIAS_GRACIA_DOCENTE)
    multa = dias_cobrables * VALOR_DIA_ATRASO
    if multa > MULTA_MAXIMA:
        multa = MULTA_MAXIMA

    return multa


def calcular_fecha_devolucion(fecha_prestamo, tipo_usuario):
    """Devuelve la fecha (datetime.date) en que se debe devolver un libro."""
    if tipo_usuario == "estudiante":
        dias = 7
    elif tipo_usuario == "docente":
        dias = 14
    else:
        raise ValueError(f"Tipo de usuario no válido: {tipo_usuario}")

    fecha_limite = fecha_prestamo + timedelta(days=dias)

    if fecha_limite.weekday() == 5:
        fecha_limite += timedelta(days=2)
    elif fecha_limite.weekday() == 6:
        fecha_limite += timedelta(days=1)

    return fecha_limite


def resumen_prestamo(titulo, dias, tipo_usuario="estudiante"):
    """Devuelve un texto breve con el resumen de un préstamo."""
    hoy = date.today()
    fecha_limite = hoy + timedelta(days=dias)
    if tipo_usuario is None:
        tipo_usuario = "estudiante"

    return (
        f"Libro: {titulo} | "
        f"Usuario: {tipo_usuario} | "
        f"Devolver antes del: {fecha_limite.isoformat()}"
    )
