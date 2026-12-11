# Práctica 3: Pipeline de Integración Continua con GitHub Actions

Ejecutar pruebas y despliegues de forma manual es lento y propenso a olvidos[cite: 1]. Para resolverlo, configuramos un flujo de trabajo automatizado en `.github/workflows/` utilizando **GitHub Actions**[cite: 1, 5].

- **Configuración del workflow:** Se definió un archivo `.yml` con el disparador `on: push` que instala las dependencias de Python y ejecuta automáticamente las pruebas con `pytest` en cada cambio subido[cite: 1].
- **Validación (rojo a verde):** Al introducir un fallo intencional en el código, el pipeline detuvo la ejecución en rojo bloqueando el error; tras corregirlo y hacer `push`, la ejecución volvió a verde[cite: 1].
- **Beneficio para el equipo:** Contar con este guardia automático asegura que ningún código defectuoso se integre a la rama principal (`main`)[cite: 1].

- **Workflow activo:** `.github/workflows/`
- **Repositorio de referencia:** https://github.com/catamartinez9/AUY1102-EP3-martinez