"""Pruebas de calcular_multa() (Parte 2B)."""
import pytest

from bibliotech.prestamos import calcular_multa


def test_estudiante_con_3_dias_de_atraso_paga_1500():
    assert calcular_multa(3, "estudiante") == 1500


def test_multa_alta_queda_en_el_tope():
    assert calcular_multa(30, "estudiante") == 10000


def test_docente_con_5_dias_paga_solo_3():
    assert calcular_multa(5, "docente") == 1500


def test_sin_atraso_multa_es_cero():
    assert calcular_multa(0, "estudiante") == 0


def test_dias_negativos_lanza_value_error():
    with pytest.raises(ValueError):
        calcular_multa(-1, "estudiante")


def test_tipo_usuario_invalido_lanza_value_error():
    with pytest.raises(ValueError):
        calcular_multa(3, "externo")
