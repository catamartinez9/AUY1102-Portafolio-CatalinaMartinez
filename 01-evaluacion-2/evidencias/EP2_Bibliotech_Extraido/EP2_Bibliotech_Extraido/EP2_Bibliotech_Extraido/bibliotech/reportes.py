"""Módulo de reportes para el sistema BiblioTech."""


def generar_reporte_prestamos(lista_prestamos):
    """Genera un resumen del total de préstamos."""
    if not lista_prestamos:
        return "No hay préstamos registrados."

    try:
        conteo = len(lista_prestamos)
        return f"Total de préstamos procesados: {conteo}"
    except Exception:
        return "Error al generar el reporte."
