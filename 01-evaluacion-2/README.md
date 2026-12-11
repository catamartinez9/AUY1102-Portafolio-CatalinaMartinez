# Práctica 1: Evaluación 2 – Pruebas Unitarias (Bibliotech)

En esta práctica desarrollamos el sistema de gestión de biblioteca **Bibliotech** y aplicamos pruebas unitarias para validar sus funciones críticas antes de integrar cambios, evitando errores en las búsquedas y préstamos bajo carga o datos inválidos[cite: 8, 9].

- **Preparación del entorno:** Se clonó el repositorio y se configuró Python instalando las dependencias de `requirements.txt` junto a herramientas de calidad y seguridad (`pytest`, `flake8`, `bandit`, `pip-audit`)[cite: 8].
- **Pruebas y corrección:** Se ejecutaron pruebas unitarias con `python -m pytest -v` y pruebas de carga (`prueba_carga.py` con umbral `P95_MAXIMO_MS = 500`)[cite: 8, 9]. Al principio fallaron validaciones (estado en rojo) y, tras corregir la lógica en `bibliotech/`, todas pasaron exitosamente (estado en verde)[cite: 1, 8].
- **Impacto en producción:** Sin estas pruebas, habrían llegado a producción fallos de validación y caídas ante consultas concurrentes[cite: 9].

- **Repositorio original:** https://github.com/Eliotelcrack/Evaluacion_Parcial2
- **Evidencias:** Código fuente, pruebas y reporte en la carpeta `evidencias/`.