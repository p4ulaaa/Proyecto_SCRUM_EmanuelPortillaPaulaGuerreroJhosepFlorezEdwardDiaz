# Proyecto_SCRUM_EmanuelPortillaPaulaGuerreroJhosepFlorezEdwardDiaz

## Cómo ejecutar el programa

**Paso 1:**
Verifica tener Visual Studio Code con la extension de python instalada.

**Paso 2:**
Abre una terminal y ejecuta el comando 'git clone' seguido de la URL del repositorio

**Paso 3:**
Revisa si la carpeta del proyecto esta dentro de las carpetas de confianza de tu VScode

**Paso 4:**
Ejecuta el archivo 'main.py' con el icono superior derecha llamado "Run"

**Nota:** Los datos se guardan automáticamente en el .json en la misma carpeta del proyecto para conservar la información al cerrar el programa.

## Visión del proyecto

**Para** Don Hernán, dueño del taller MotoRápido, su hija Laura (que atiende el mostrador) y los tres mecánicos, que hoy anotan todo en un cuaderno donde las hojas se mojan, se pierden o no se entiende la letra, **el sistema de gestión de órdenes de servicio de MotoRápido** es un programa de consola en Python que funciona sin internet y guarda la información en un archivo JSON para no perderla al cerrarse.

Con él, Laura registra clientes, motos y órdenes; cada moto queda asignada a un mecánico, que actualiza su estado; y cualquier cliente puede saber si su moto ya está lista con solo dar la placa. Más adelante, Don Hernán también podrá ver los repuestos de cada orden, el historial de cada moto y cuánto se facturó en el día.

**Objetivo:** dejar el cuaderno y que la pregunta «¿Ya está mi moto?» se responda en segundos buscando por placa.

## Sprint 1

### Sprint Planning

* **Objetivo del Sprint 1:** Construir la primera versión funcional en consola de Python (sin conexión a internet y con persistencia en archivo JSON) que permita a Laura registrar clientes y motos validando placa única y formato colombiano (`LLLNNL`), abrir órdenes de servicio asignadas a uno de los tres mecánicos, permitir a los mecánicos actualizar el estado de sus motos asignadas y consultar el estado actual por placa.

* **Historias de usuario comprometidas (Prioridad Alta — 16 puntos en total):**
  * **HU-01 (5 pts):** Registrar cliente y moto con validación de placa única y formato colombiano (`ABC12D`).
  * **HU-02 (3 pts):** Abrir orden de servicio y asignarla a uno de los tres mecánicos en estado `recibida`.
  * **HU-03 (5 pts):** Actualizar el estado de las motos asignadas por mecánico (`recibida`, `diagnóstico`, `reparación`, `lista`, `entregada`).
  * **HU-04 (3 pts):** Consultar por placa el estado actual de una moto desde el mostrador.

* **Sprint Backlog (Tareas y responsables):**

| Historia | Tarea | Responsable |
| :--- | :--- | :--- |
| General / Configuración | Crear estructura base del repositorio, carpetas (`evidencias/`) y flujo del menú principal en `main.py` | [Emanuel Portilla - Scrum Master] |
| General / Documentación | Documentar Visión, Funcionalidades y Product Backlog priorizado en `README.md` | [Edward Diaz] |
| HU-01 | Diseñar estructura de datos JSON (`clientes`, `motos`, `ordenes`) y funciones de lectura/escritura sin pérdida de datos | [Paula Guerrero] |
| HU-01 | Implementar registro de cliente y moto con validación de placa única y formato `LLLNNL` (ej. `ABC12D`) | [Paula Guerrero] |
| HU-02 | Implementar apertura de orden de servicio con asignación a los 3 mecánicos y estado inicial `recibida` | [Jhosep Florez] |
| HU-03 | Implementar cambio de estado validando que la moto esté asignada al mecánico que realiza la acción | [Jhosep Florez] |
| HU-04 | Implementar búsqueda por placa y visualización clara del estado actual de la moto | [Paula Guerrero] |
| Pruebas y seguimiento | Ejecutar pruebas funcionales de las historias del Sprint 1 y verificar criterios de aceptación | [Edward Diaz] |
| Ceremonias y evidencias | Documentar Sprint Planning, Daily Standups, Retrospectiva, métricas y subir capturas del tablero | [Emanuel Portilla - Scrum Master] |

**Imagen de evidencia del sprint 1:**

![Evidencia sprint 1](\evidencias\Sprint_1_evidencia.PNG)
