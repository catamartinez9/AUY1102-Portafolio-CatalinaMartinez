"""Pruebas de calcular_fecha_devolucion() (Parte 2C, TDD)."""
from datetime import date
import pytest

from bibliotech.prestamos import calcular_fecha_devolucion


def test_estudiante_devuelve_en_7_dias():
    assert calcular_fecha_devolucion(date(2026, 10, 5), "estudiante") == date(2026, 10, 12)


def test_docente_devuelve_en_14_dias():
    assert calcular_fecha_devolucion(date(2026, 10, 5), "docente") == date(2026, 10, 19)


def test_vencimiento_en_sabado_mueve_a_lunes():
    assert calcular_fecha_devolucion(date(2026, 10, 3), "estudiante") == date(2026, 10, 12)


def test_vencimiento_en_domingo_mueve_a_lunes():
    assert calcular_fecha_devolucion(date(2026, 10, 4), "estudiante") == date(2026, 10, 12)


def test_tipo_usuario_invalido_lanza_value_error():
    with pytest.raises(ValueError):
        calcular_fecha_devolucion(date(2026, 10, 5), "externo")


def test_docente_vencimiento_fin_de_semana_mueve_a_lunes():
    assert calcular_fecha_devolucion(date(2026, 10, 3), "docente") == date(2026, 10, 19)
