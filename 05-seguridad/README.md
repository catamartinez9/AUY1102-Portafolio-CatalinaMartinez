# Práctica 5: Seguridad en el Pipeline (DevSecOps – Guía 3.2.4)

Para prevenir que vulnerabilidades, dependencias obsoletas o credenciales expuestas lleguen a producción, habilitamos controles de seguridad automatizados en el repositorio[cite: 1].

- **Herramientas activadas:** Se configuraron **CodeQL**, **Dependabot** y **Secret scanning** en la sección *Settings > Code security and analysis* de GitHub, complementados con análisis estático local mediante `bandit` y `pip-audit`[cite: 1, 8].
- **Detección y corrección:** El escaneo identificó alertas en dependencias antiguas declaradas en `requirements.txt`, las cuales fueron corregidas actualizando las versiones de los paquetes afectados en un commit dedicado[cite: 1, 8].
- **Importancia preventiva:** Detectar y corregir fallos de seguridad directamente en el pipeline reduce riesgos operativos y evita brechas críticas una vez que el sistema está en producción[cite: 1].

- **Evidencias:** Reportes de auditoría y capturas de seguridad en la carpeta `evidencias/`.