# Proyecto_SCRUM_EmanuelPortillaPaulaGuerreroJhosepFlorezEdwardDiaz

## Integrantes y roles

| Integrante | Rol | Responsabilidades |
| :--- | :--- | :--- |
| Edward Diaz | Product Owner | Mantiene y prioriza el Product Backlog; acepta o rechaza las historias en la Sprint Review |
| Emanuel Portilla | Scrum Master | Facilita las ceremonias, registra los impedimentos y cuida el tablero |
| Paula Guerrero | Equipo de desarrollo | Programa el guardado en JSON, el registro de clientes y motos y la consulta por placa |
| Jhosep Florez | Equipo de desarrollo | Programa la apertura de órdenes y el cambio de estado |

## Enlaces

- Video de sustentación en YouTube: https://youtu.be/twFBozqZmcs?si=4VCk-JmOl_ke9rwt
- Tablero Kanban en Trello: (https://trello.com/invite/b/6b21654b5e7c3e7ddc6d8734/ATTI7646e61778b85e547bcadf596591f22e986D0247/🏍️-motorapido-kanban-scrum)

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

## Funcionalidades identificadas en la entrevista

| # | Funcionalidad | Qué dijo Don Hernán |
| :--- | :--- | :--- |
| F1 | Registrar clientes (nombre, cédula y celular) | «Del cliente: nombre, cédula y celular.» |
| F2 | Registrar motos (placa, marca, modelo y kilometraje de llegada) | «De la moto: placa, marca, modelo y el kilometraje con el que llega.» |
| F3 | Validar la placa: formato colombiano `ABC12D` y sin repetirse | «Que no me dejen registrar dos veces la misma placa ni una placa mal escrita.» |
| F4 | Abrir una orden de servicio y asignarla a uno de los tres mecánicos | «Tengo tres mecánicos. Cada moto se le asigna a uno.» |
| F5 | Cambiar el estado de la moto: recibida, diagnóstico, reparación, lista y entregada | «Necesito saber en qué estado va cada moto.» |
| F6 | Consultar el estado de una moto buscando por placa | «Laura debería poder buscar por la placa y decirle en qué estado está.» |
| F7 | Registrar mano de obra y repuestos (cantidad y precio) y calcular el total de la orden | «A cada orden le pongo los repuestos […] y el sistema debería sacar el total.» |
| F8 | Ver el historial de servicios de una moto | «Quiero ver todas las veces que ha venido y qué se le hizo.» |
| F9 | Reporte del día: motos que entraron, entregadas y total facturado | «Cuántas motos entraron, cuántas se entregaron y cuánto se facturó.» |
| F10 | Alerta de motos con más de tres días en el taller sin estar listas | «Qué motos llevan más de tres días en el taller sin estar listas.» |
| F11 | Permisos por rol: Laura registra, los mecánicos cambian el estado de sus motos y solo Don Hernán ve la plata y los reportes | «Lo de la plata y los reportes solo lo veo yo.» |

**Condiciones generales** (aplican a todas las historias): funcionar sin internet, no perder la información al cerrar el programa (archivo JSON) y mostrar mensajes claros, porque los mecánicos no saben mucho de computadores.

## Product Backlog

La prioridad sale de la última respuesta de Don Hernán: lo primero es «registrar al cliente con su moto, abrir la orden y saber en qué estado va buscando por placa»; «lo de los repuestos, el historial y los reportes puede esperar un poco».

### Épicas

| Épica | Nombre | Historias |
| :--- | :--- | :--- |
| E1 | Recepción de motos en el mostrador | HU-01, HU-02 |
| E2 | Seguimiento del estado de las motos | HU-03, HU-04 |
| E3 | Cobro de la orden | HU-05 |
| E4 | Historial y reportes | HU-06, HU-07, HU-08 |

### Historias de usuario

| Prioridad | ID | Épica | Historia de usuario | Puntos |
| :--- | :--- | :--- | :--- | :---: |
| Alta | HU-01 | E1 | Como **Laura** quiero registrar al cliente con su moto para dejar de anotarlos en el cuaderno. | 5 |
| Alta | HU-02 | E1 | Como **Laura** quiero abrir una orden de servicio y asignarla a un mecánico para que se sepa quién tiene cada moto. | 3 |
| Alta | HU-03 | E2 | Como **mecánico** quiero cambiar el estado de las motos que tengo asignadas para que en el mostrador sepan cómo van. | 5 |
| Alta | HU-04 | E2 | Como **Laura** quiero consultar por placa el estado de una moto para responderle al cliente que pregunta «¿Ya está mi moto?». | 3 |
| Media | HU-05 | E3 | Como **Don Hernán** quiero registrar la mano de obra y los repuestos de cada orden para que el sistema calcule el total a cobrar. | 5 |
| Media | HU-06 | E4 | Como **Don Hernán** quiero ver el historial de una moto por placa para saber qué se le ha hecho antes, como el último cambio de aceite. | 3 |
| Baja | HU-07 | E4 | Como **Don Hernán** quiero ver un reporte del día para saber cuántas motos entraron, cuántas se entregaron y cuánto se facturó. | 5 |
| Baja | HU-08 | E4 | Como **Don Hernán** quiero ver qué motos llevan más de tres días sin estar listas para revisar qué está demorado. | 3 |

**Total:** 32 puntos.

### Criterios de aceptación

**HU-01 — Registrar cliente y moto (Alta, 5 pts)**
- Pide del cliente nombre, cédula y celular, y de la moto placa, marca, modelo y kilometraje.
- La placa debe tener el formato colombiano de tres letras, dos números y una letra (`ABC12D`). Si está mal escrita, muestra un mensaje claro con un ejemplo.
- No deja registrar dos veces la misma placa y avisa que ya existe.
- Si la cédula ya está registrada, usa los datos del cliente sin pedirlos otra vez.
- Ningún dato obligatorio puede quedar vacío; cédula, celular y kilometraje solo aceptan números.
- La información queda guardada en el archivo JSON y sigue ahí al cerrar y volver a abrir el programa, sin necesidad de internet.

**HU-02 — Abrir orden de servicio (Alta, 3 pts)**
- Solo se puede abrir una orden para una placa que ya esté registrada; si no existe, lo dice con un mensaje claro.
- Se registra qué le pasa a la moto.
- Se elige uno de los tres mecánicos del taller.
- La orden queda en estado `recibida` con la fecha de ingreso.
- La orden queda guardada en el archivo JSON.

**HU-03 — Actualizar el estado (Alta, 5 pts)**
- El mecánico solo ve y modifica las motos que tiene asignadas.
- Solo se puede elegir uno de los estados `recibida`, `diagnóstico`, `reparación`, `lista` o `entregada`.
- Al cambiar el estado aparece una confirmación clara, por ejemplo: «La moto ABC12D ahora está: lista».
- El cambio queda guardado en el archivo JSON.

**HU-04 — Consultar estado por placa (Alta, 3 pts)**
- Al escribir la placa se ven la moto, el cliente, el estado actual y el mecánico asignado.
- Si la placa está mal escrita, muestra un mensaje claro de formato.
- Si la placa no está registrada, o la moto no tiene órdenes, lo dice con un mensaje claro.

**HU-05 — Repuestos y total (Media, 5 pts)**
- A una orden se le agrega la mano de obra y los repuestos con nombre, cantidad y precio.
- El sistema calcula el total: mano de obra + (cantidad × precio de cada repuesto).
- Cantidades y precios solo aceptan números mayores que cero.
- Solo Don Hernán puede ver y registrar los valores.

**HU-06 — Historial por placa (Media, 3 pts)**
- Al buscar una placa se ven todas sus órdenes, de la más reciente a la más antigua, con fecha y lo que se le hizo.
- Si la moto no tiene órdenes, lo dice con un mensaje claro.

**HU-07 — Reporte del día (Baja, 5 pts)**
- Muestra cuántas motos entraron y cuántas se entregaron en el día, y el total facturado.
- Solo lo puede ver Don Hernán.
- Si no hubo movimiento, muestra los valores en cero.

**HU-08 — Motos demoradas (Baja, 3 pts)**
- Lista las motos que llevan más de tres días desde su ingreso y no están en estado `lista` ni `entregada`.
- Muestra la placa, el mecánico asignado y los días que lleva.
- Solo lo puede ver Don Hernán.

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

### Daily Standups

| Fecha | Integrante | Qué hizo | Qué hará | Impedimentos |
| :--- | :--- | :--- | :--- | :--- |
| 15/12/2026 | Paula | Creó el repositorio y el tablero; programó guardado en JSON, registro de cliente y moto y consulta por placa | Subir el código y probarlo con el resto | Falta el menú principal |
| 15/12/2026 | Edward | Escribió la visión y el Product Backlog; subió la validación de placa | Pruebas de las historias | Ninguno |
| 15/12/2026 | Emanuel | Agregó la guía de ejecución al README | Hacer el menú principal | Ninguno |
| 16/12/2026 | Paula | Subió las evidencias del tablero y del Daily | Probar el programa completo | Falta que Jhosep suba sus commits |
| 16/12/2026 | Emanuel | Hizo el `main.py` con el menú | Documentar métricas y retrospectiva | Ninguno |

![Daily Standup de Paula](evidencias/daily_standup_PaulaGuerrero.png)

### Métricas del Sprint 1

- Puntos comprometidos: 16
- Puntos completados: 16
- **Velocidad:** 16 puntos
- **Tasa de terminado:** 16 / 16 = 100 %

**Imagen de evidencia del sprint 1:**

![Evidencia Sprint1](evidencias/tablero_inicio_Sprint1.png)

**Imagen de evidencia segunda parte del sprint 1:**

![Evidencia otra mitad Sprint 1](evidencias/tablero_mitad_sprint1.png)


**Imagen de evidencia del Sprint1 terminado**
![Tablero_finalizado](tablero_finalizado_sprint1.png)

**Imagen de evidencia del Daily Standup a nombre de Paula Guerrero:**

![daily_standup](evidencias/daily_standup_PaulaGuerrero.png)

**Imagen de evidencia del daily standup 2 a nombre de Emanuel Portilla**

![alt text](daily_standup_PortillaEmanuel-2.png)

**Imagen de evidencia del daily standup 3 a nombre de Jhosep Florez**

![alt text](daily_standup_FlorezJhosep.png)

**Imagen de evidencia del daily standup 3 a nombre de Edward Diaz**

![alt text](daily_standup_EdwardDiaz.png)
