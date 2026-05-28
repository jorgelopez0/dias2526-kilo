[![Pipeline](https://gitlab.inf.uva.es/daferna/dias2526-kilo/badges/main/pipeline.svg)](https://gitlab.inf.uva.es/daferna/dias2526-kilo/-/commits/main)
[![Cobertura](https://gitlab.inf.uva.es/daferna/dias2526-kilo/badges/main/coverage.svg)](https://gitlab.inf.uva.es/daferna/dias2526-kilo/-/commits/main)

# Práctica DIAS Grupo kilo

## Integrantes
- Daniel del Pozo Gómez
- Jorge López Rodríguez
- Daniel Fernández Varona

## Repositorio
https://gitlab.inf.uva.es/daferna/dias2526-kilo.git

---

# 1. Introducción

El presente trabajo desarrolla un sistema de información para la gestión de pacientes en una clínica urológica especializada en el diagnóstico y seguimiento del cáncer de próstata. El sistema permite registrar pacientes, gestionar procedimientos clínicos y registrar las actuaciones médicas asociadas a cada procedimiento.

El objetivo de la práctica es recorrer de forma integrada los *workflows* de análisis, diseño, implementación y pruebas, manteniendo coherencia y trazabilidad entre todos ellos. El sistema se expone mediante una API REST desarrollada con Flask y persiste los datos en PostgreSQL.

---

# 2. Alcance del trabajo

## Funcionalidad trabajada
- CU01 — Iniciar sesión
- CU02 — Registrar paciente
- CU03 — Crear procedimiento clínico
- CU04 — Registrar informe clínico inicial
- CU05 — Registrar resultados de analítica
- CU06 — Consultar procedimiento clínico
- CU07 — Dar de alta al paciente

## Decisiones sobre el alcance funcional

Los siete casos de uso han sido implementados en su escenario principal. Se han simplificado o adaptado los siguientes aspectos:

- En CU05, la solicitud de analítica (creada automáticamente en CU04) se modela con un estado `pendiente`. El analista clínico trabaja sobre dicho estado, sin que el sistema gestione citaciones.
- En CU06, la consulta devuelve el estado actual del procedimiento. La información adicional (informe, analítica) se ampliará conforme se completen los casos de uso de registro.
- En CU07, el alta puede producirse en cualquier momento del proceso, independientemente de las pruebas realizadas, tal y como indica el enunciado.
- Los actores del sistema (especialistas) se consideran ya registrados. No se contempla la gestión de altas de personal sanitario.

---

# 3. Modelo de dominio

## 3.1 Clases identificadas

Las principales clases conceptuales identificadas son:

- **Especialista**: actor genérico del sistema con credenciales de acceso. Superclase de `Urologo`, `AnalistaClinico` y `Radiologo`.
- **Urologo**: especialista responsable del seguimiento del paciente, la creación de procedimientos y las decisiones clínicas.
- **AnalistaClinico**: especialista encargado de registrar los resultados de las analíticas solicitadas.
- **Paciente**: sujeto clínico del sistema. Almacena datos personales y sus procedimientos asociados.
- **ProcedimientoClinico**: contenedor principal de toda la actividad clínica de un paciente. Solo puede haber uno activo por paciente en cada momento.
- **InformeClinicoInicial**: documento con los antecedentes y síntomas recogidos en la primera consulta de cada procedimiento.
- **Analitica**: prueba médica solicitada al laboratorio. Almacena los resultados una vez informada por el analista clínico.
- **ActuacionClinica**: clase abstracta que generaliza las pruebas médicas (`Analitica`, `DiagnosticoRadiologicoGlobal`, `Biopsia`, `IntervencionQuirurgica`).

## 3.2 Diagrama de dominio

![Dominio](docs/diagramas/images/ModeloDominio.png)

## 3.3 Comentarios

- **Claves Naturales vs Sustitutos**: se mantiene el `dni` como identificador de negocio para `Especialista` y `Paciente`, pero se introduce una clave sustituta `id` para gestionar la clave primaria en la base de datos.
- **Tipos de datos**: el atributo `telefono` se modela como `str` para preservar ceros a la izquierda y prefijos internacionales.
- **Validaciones en el dominio**: las reglas de negocio recaen en las entidades del dominio, aplicando el patrón Experto en Información.

---

# 4. Modelo de análisis

## 4.1 Casos de uso

### CU01: Iniciar sesión
Este caso de uso permite que cualquier Especialista acceda al sistema validando su identidad.

### CU02: Registrar paciente
Este caso de uso permite que el Urólogo dé de alta a un nuevo paciente en el sistema introduciendo sus datos personales (nombre, apellidos, DNI, fecha de nacimiento, dirección y teléfono).

### CU03: Crear Procedimiento Clínico
Permite al Urólogo dar de alta un nuevo procedimiento clínico para un paciente previamente registrado en el sistema. El sistema garantiza de manera estricta que un paciente solo pueda tener **un único procedimiento activo** en un momento dado.

### CU04: Registrar Informe Clínico Inicial
Permite al Urólogo introducir los datos clínicos iniciales (antecedentes, síntomas y exploración física) en el procedimiento activo de un paciente. De forma automatizada, la confirmación de este informe desencadena la **creación de una solicitud de analítica** obligatoria asociada al procedimiento.

### CU05: Registrar resultados de analítica
Permite al Analista Clínico consultar las analíticas pendientes de informar y registrar los resultados obtenidos en el laboratorio (PSA, leucocitos, hemoglobina, hematocrito, plaquetas, creatinina, glucosa, colesterol y observaciones). Una vez registrada, la analítica queda incorporada al procedimiento con estado `completada`.

### CU06: Consultar procedimiento clínico
Permite al Urólogo consultar toda la información registrada en un procedimiento clínico (estado, datos del informe, analíticas realizadas). También permite listar todos los procedimientos asociados a un paciente concreto.

### CU07: Dar de alta al paciente
Permite al Urólogo finalizar un procedimiento clínico activo en cualquier momento del proceso. Una vez ejecutado, el procedimiento queda marcado como `finalizado` y no admite nuevas actuaciones.

## 4.2 Clases de análisis

### CU01: Iniciar sesión
Se han identificado 3 clases:
- *boundary*: **VistaLogin**: Interfaz responsable de capturar las credenciales y mostrar los mensajes de éxito o error.
- *controller*: **ControladorLogin**: Gestiona la lógica de la petición, coordinando la búsqueda del especialista y la validación de la clave.
- *entity*: **Especialista**: Representa al profesional en el sistema y contiene la lógica para verificar si una contraseña es correcta.

![Análisis CU01](docs/diagramas/images/cd_CU01.png)

### CU02: Registrar paciente
Se han identificado 3 clases de análisis:
- *boundary*: **VistaRegistroPaciente**: Interfaz encargada de capturar los datos del formulario y mostrar los mensajes de confirmación o los errores de validación.
- *controller*: **ControladorRegistroPaciente**: Orquesta el flujo del registro, coordinando la validación de los datos y la posterior creación de la entidad.
- *entity*: **Paciente**: Representa al sujeto clínico y encapsula la lógica necesaria para validar que los datos introducidos cumplen con las reglas del dominio.

![Análisis CU02](docs/diagramas/images/cd_CU02.png)

### CU03: Crear Procedimiento Clínico
Se han identificado 4 clases:
- *boundary*: **VistaProcedimiento**: Interfaz responsable de capturar la selección del paciente y mostrar los mensajes de éxito o error.
- *controller*: **ControladorCrearProcedimiento**: Gestiona la lógica de la petición, coordinando la comprobación de estado del paciente y la creación del nuevo procedimiento.
- *entity*: **Paciente**: Contiene la lógica para verificar si ya dispone de un procedimiento activo.
- *entity*: **ProcedimientoClinico**: Representa el nuevo registro que será instanciado en el sistema en caso de cumplir las condiciones.

![Análisis CU03](docs/diagramas/images/cd_CU03.png)

### CU04: Registrar Informe Clínico Inicial
Se han identificado 6 clases:
- *boundary*: **VistaInformeClinico**: Interfaz responsable de capturar los datos clínicos y confirmar el registro.
- *controller*: **ControladorRegistrarInforme**: Gestiona el almacenamiento del informe y la generación automatizada de la orden analítica.
- *entity*: **ProcedimientoClinico**: Contenedor activo donde se anexan los nuevos registros médicos.
- *entity*: **InformeClinicoInicial**: Documento con los datos de la exploración clínica.
- *entity*: **Analitica**: Solicitud de prueba médica generada automáticamente en estado pendiente.
- *entity*: **Urologo**: Profesional responsable, necesario para salvaguardar la trazabilidad.

![Análisis CU04](docs/diagramas/images/cd_CU04.png)

### CU05: Registrar resultados de analítica
Se han identificado 4 clases:
- *boundary*: **VistaAnaliticaPendientes**: Interfaz que muestra la lista de analíticas pendientes y recoge los resultados introducidos por el analista.
- *controller*: **ControladorRegistroAnalitica**: Orquesta la consulta de pendientes y la validación y persistencia de los resultados.
- *entity*: **Analitica**: Encapsula los datos de la prueba y la lógica de validación de los valores clínicos (rangos, tipos).
- *entity*: **AnalistaClinico**: Especialista responsable del registro, necesario para la trazabilidad del analista informante.

![Análisis CU05](docs/diagramas/images/cd_CU05.png)

### CU06: Consultar procedimiento clínico
Se han identificado 3 clases:
- *boundary*: **VistaConsultaProcedimiento**: Interfaz que permite al urólogo seleccionar un procedimiento y visualizar toda su información.
- *controller*: **ControladorConsultaProcedimiento**: Gestiona la recuperación del procedimiento y la preparación de los datos para su presentación.
- *entity*: **ProcedimientoClinico**: Fuente de datos del procedimiento con su estado y actuaciones asociadas.

![Análisis CU06](docs/diagramas/images/cd_CU06.png)

### CU07: Dar de alta al paciente
Se han identificado 3 clases:
- *boundary*: **VistaAltaPaciente**: Interfaz que muestra la opción de dar el alta y confirma el resultado de la operación.
- *controller*: **ControladorAltaPaciente**: Coordina la localización del procedimiento activo y la invocación de la lógica de finalización.
- *entity*: **ProcedimientoClinico**: Contiene la lógica de negocio que impide finalizar un procedimiento ya cerrado y actualiza su estado.

![Análisis CU07](docs/diagramas/images/cd_CU07.png)

## 4.3 Diagramas de secuencia

### CU01: Iniciar sesión
![Secuencia CU01](docs/diagramas/images/sd_CU01.png)

### CU02: Registrar paciente
![Secuencia CU02](docs/diagramas/images/sd_CU02.png)

### CU03: Crear Procedimiento Clínico
![Secuencia CU03](docs/diagramas/images/sd_CU03.png)

### CU04: Registrar Informe Clínico Inicial
![Secuencia CU04](docs/diagramas/images/sd_CU04.png)

### CU05: Registrar resultados de analítica
![Secuencia CU05](docs/diagramas/images/sd_CU05.png)

### CU06: Consultar procedimiento clínico
![Secuencia CU06](docs/diagramas/images/sd_CU06.png)

### CU07: Dar de alta al paciente
![Secuencia CU07](docs/diagramas/images/sd_CU07.png)

## 4.4 Comentarios

Para asegurar una trazabilidad correcta entre la fase de análisis y la implementación, los mensajes de los diagramas de secuencia se corresponden con los métodos del código, siguiendo la convención camelCase en los diagramas UML y snake_case en Python. Por ejemplo, el mensaje `registrarResultados` del diagrama de CU05 se implementa como `registrar_resultados()` en la entidad `Analitica`.

---

# 5. Diseño

## 5.1 Arquitectura
Se ha diseñado una **Arquitectura por Capas** para asegurar el *bajo acoplamiento* y la *alta cohesión*.

- **Dominio** (`src/domain`): Es el núcleo puro de la aplicación. No tiene dependencias externas. Contiene las reglas de negocio (validaciones, encriptación...) encapsuladas en `@dataclasses` de Python.
- **Aplicación** (`src/application`): Actúa como la capa de control (Controladores de los diagramas de análisis). Define los Casos de Uso del sistema coordinando el Dominio con la Infraestructura.
- **Infraestructura** (`src/infrastructure`): Gestiona los detalles técnicos periféricos, concretamente la persistencia en PostgreSQL mediante el ORM SQLAlchemy y la implementación de los Repositorios.

## 5.2 Diagrama de arquitectura
![Arquitectura](docs/diagramas/arquitectura.png)

## 5.3 Diseño de clases
![Clases](docs/diagramas/diseno_clases.png)

## 5.4 Decisiones de diseño
- **Patrón Repositorio**: Se ha utilizado este patrón para aislar la capa de *Aplicación* de los detalles de la base de datos. Los servicios inyectan interfaces de repositorios, permitiendo que la persistencia pueda cambiar (ej. de PostgreSQL a SQLite) sin afectar la lógica del caso de uso.
- **Separación Modelos Dominio vs ORM**: Las entidades de dominio (`models.py`) son independientes de *SQLAlchemy*. Los modelos de base de datos (`orm_models.py`) se limitan a definir la estructura y restricciones de las tablas. Los repositorios actúan como traductores entre ambos.
- **Seguridad y JWT**: El *hashing* de contraseñas se realiza con `werkzeug.security` dentro de la entidad `Especialista`, y la generación del *token* JWT se implementa en el servicio de aplicación correspondiente.
- **Variables de entorno**: Los datos sensibles (credenciales de BD, `SECRET_KEY`) se inyectan mediante `python-dotenv` y un archivo `.env`.

---

# 6. Implementación

## 6.1 Estructura del código

```
src/
├── domain/
│   └── models.py              # Entidades de dominio y lógica de negocio (Actualizado con CU03 y CU04)
├── application/
│   ├── login_service.py
│   ├── registro_paciente_service.py
│   ├── crear_procedimiento_service.py
│   ├── registrar_informe_service.py   # <-- NUEVO: Servicio para el CU04
│   ├── alta_paciente_service.py
│   ├── consulta_procedimiento_service.py
│   └── registro_analitica_service.py
├── infrastructure/
│   ├── database.py            # Instancia centralizada de SQLAlchemy
│   ├── orm_models.py          # Modelos SQLAlchemy (tablas)
│   ├── repositories.py        # Repositorios (traductores ORM ↔ dominio)
│   ├── security.py            # Decorador @requiere_token (JWT)
│   ├── login_routes.py
│   ├── registro_paciente_routes.py
│   ├── crear_procedimiento_routes.py
│   ├── registrar_informe_routes.py    # <-- NUEVO: Endpoint Flask para el CU04
│   ├── alta_paciente_routes.py
│   ├── consulta_procedimiento_routes.py
│   └── registro_analitica_routes.py
└── main.py                    # Factoría de la aplicación Flask
tests/
├── conftest.py                # Fixtures compartidos (BD en memoria, usuarios de prueba)
├── test_models.py             # Pruebas unitarias de dominio (Actualizado con CU03 y CU04)
├── test_routes.py             # Pruebas de integración CU01 y CU02
├── test_crear_procedimiento.py     # <-- NUEVO: Pruebas de integración CU03
├── test_registrar_informe.py       # <-- NUEVO: Pruebas de integración CU04
├── test_alta_paciente.py      # Pruebas de integración CU07
├── test_consulta_procedimiento.py  # Pruebas de integración CU06
└── test_registro_analitica.py # Pruebas de integración CU05
bruno/
└── Clinica DIAS API/          # Colección Bruno para validación manual de endpoints
```

## 6.2 Tecnologías

| Componente               | Tecnología                 |
| ------------------------ | -------------------------- |
| Lenguaje                 | Python >= 3.12             |
| Gestión de dependencias  | Poetry >= 2.0              |
| *Framework* web          | Flask 3.1                  |
| Base de datos            | PostgreSQL 16 (vía Docker) |
| ORM                      | Flask-SQLAlchemy 3.1       |
| Driver PostgreSQL        | psycopg2-binary            |
| Autenticación            | PyJWT 2.12                 |
| Seguridad de contraseñas | Werkzeug Security          |
| Variables de entorno     | python-dotenv              |
| Tests                    | pytest 9.0                 |
| Pruebas manuales API     | Bruno                      |

## 6.3 Descripción

La implementación sigue el flujo vertical de la arquitectura por capas para cada caso de uso. A modo ilustrativo, se describe el flujo de CU05 (*Registrar resultados de analítica*):

1. El `AnalistaClinico` realiza una petición `GET /api/analiticas/pendientes`. El decorador `@requiere_token` de `security.py` valida el JWT y extrae el *username* del *payload*.
2. `registro_analitica_routes.py` instancia `RegistroAnaliticaService` inyectando `AnaliticaRepository` y `EspecialistaRepository`.
3. El servicio verifica que el especialista autenticado es un `AnalistaClinico` (comprobación de rol). Si no lo es, devuelve un error 403.
4. `AnaliticaRepository.get_pendientes()` consulta la tabla `analiticas` filtrando por `estado = 'pendiente'` y traduce los resultados ORM a entidades de dominio `Analitica`.
5. El analista selecciona una analítica y envía los resultados mediante `POST /api/analiticas/<id>/resultados`.
6. La entidad `Analitica.registrar_resultados()` valida que los valores numéricos sean correctos (rangos, tipos). Si hay errores, devuelve la lista de campos inválidos.
7. `AnaliticaRepository.update()` persiste los cambios en PostgreSQL.

Este mismo patrón se aplica en CU06 (`ConsultaProcedimientoService` con `ProcedimientoClinicoRepository`) y CU07 (`AltaPacienteService` con `ProcedimientoClinicoRepository`).

La colección Bruno en `bruno/Clinica DIAS API/` permite validar manualmente todos los *endpoints* implementados. Para autenticar las peticiones, se debe ejecutar primero `CU01 - Login` y copiar el *token* devuelto en la cabecera `Authorization: Bearer <token>` de las demás peticiones.

## 6.4 Ejecución

### Requisitos previos
Es necesario tener instalados Docker, Python >= 3.12 y Poetry >= 2.0. Crear un fichero `.env` en la raíz del proyecto con el siguiente contenido:

```
DATABASE_URL=postgresql://usuario:password@localhost:5432/clinica_dias
SECRET_KEY=clave_supersecreta_dev
```

### Instalación

```bash
poetry install
```

### Levantar la base de datos

```bash
docker compose up -d
```

### Poblar la base de datos con datos iniciales

```bash
poetry run python seed_db.py
```

### Arrancar el servidor

```bash
poetry run python -m src.main
```

El servidor queda disponible en `http://127.0.0.1:5000`. El *endpoint* `GET /health` permite verificar que la API está activa.

---

# 7. Pruebas

## 7.1 Estrategia

La estrategia de pruebas se ha diseñado en dos niveles para garantizar la robustez del código:

- **Pruebas unitarias de dominio**: se aíslan las entidades del dominio (`Paciente`, `ProcedimientoClinico`, `Analitica`) para verificar que las reglas de validación y la lógica de negocio funcionan correctamente sin dependencias externas.
- **Pruebas de integración de la API**: se simulan peticiones HTTP reales utilizando el cliente de pruebas de Flask. El *fixture* `client` de `conftest.py` intercepta la inicialización de la aplicación y sustituye PostgreSQL por una base de datos SQLite en memoria RAM (`sqlite:///:memory:`), garantizando que cada test parte de un estado limpio y sin afectar al entorno de desarrollo.

Para los casos de uso con múltiples actores (CU05), se dispone del *fixture* `analista_activo`, que crea un `AnalistaClinico` de prueba y devuelve directamente su *token* JWT para simplificar los tests.

## 7.2 Tests implementados

Se ha implementado una batería total de **50 tests** automáticos distribuidos en siete ficheros:

| Fichero                          | CUs cubiertos  | Tests | Tipo                   |
| -------------------------------- | -------------- | ----- | ---------------------- |
| `test_models.py`                 | CU02, CU03, CU04 (dominio) | 11    | Unitario               |
| `test_routes.py`                 | CU01, CU02     | 12    | Integración            |
| `test_alta_paciente.py`          | CU07           | 6     | Unitario + Integración |
| `test_consulta_procedimiento.py` | CU06           | 5     | Integración            |
| `test_registro_analitica.py`     | CU05           | 10    | Unitario + Integración |

Los tests de integración verifican tanto el flujo principal (respuesta 200/201) como los flujos alternativos: peticiones sin *token* (401), acceso con rol incorrecto (403), recursos inexistentes (404) y datos inválidos (400).

## 7.3 Ejecución

Para ejecutar la batería completa de pruebas:

```bash
poetry run pytest -v
```

Para ejecutar únicamente los tests de un caso de uso concreto:

```bash
poetry run pytest tests/test_registro_analitica.py -v
poetry run pytest tests/test_consulta_procedimiento.py -v
poetry run pytest tests/test_alta_paciente.py -v
poetry run pytest tests/test_crear_procedimiento.py -v
poetry run pytest tests/test_registrar_informe.py -v
```

Para ejecutar únicamente los tests unitarios de dominio:

```bash
poetry run pytest tests/test_models.py -v
```

## 7.4 Cobertura

Se ha verificado cobertura efectiva sobre todos los casos de uso implementados (CU01–CU07), comprobando el escenario principal y los escenarios alternativos más relevantes de cada uno.

---

# 8. Trazabilidad

| **Caso de uso** | **Dominio**                                                  | **Análisis**                       | **Diseño**                     | **Código**                                                                                              | **Test**                           |
| --------------- | ------------------------------------------------------------ | ---------------------------------- | ------------------------------ | ------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| **CU01**        | `Especialista`                                               | `ControladorLogin`                 | `LoginService`                 | `models.py`, `login_service.py`, `login_routes.py`                                                      | `test_routes.py`                   |
| **CU02**        | `Paciente`, `Urologo`                                        | `ControladorRegistroPaciente`      | `RegistroPacienteService`      | `models.py`, `registro_paciente_service.py`, `registro_paciente_routes.py`                              | `test_models.py`, `test_routes.py` |
| **CU03**        | `Paciente`, `ProcedimientoClinico`                           | `ControladorCrearProcedimiento`    | `CrearProcedimientoService`    | `models.py`, `crear_procedimiento_service.py`, `crear_procedimiento_routes.py`, `repositories.py`       | `test_crear_procedimiento.py`      |
| **CU04**        | `ProcedimientoClinico`, `InformeClinicoInicial`, `Analitica` | `ControladorRegistrarInforme`      | `RegistrarInformeService`      | `models.py`, `registrar_informe_service.py`, `registrar_informe_routes.py`, `repositories.py`           | `test_registrar_informe.py`        |
| **CU05**        | `AnalistaClinico`, `Analitica`                               | `ControladorRegistroAnalitica`     | `RegistroAnaliticaService`     | `models.py`, `registro_analitica_service.py`, `registro_analitica_routes.py`, `repositories.py`         | `test_registro_analitica.py`       |
| **CU06**        | `ProcedimientoClinico`                                       | `ControladorConsultaProcedimiento` | `ConsultaProcedimientoService` | `models.py`, `consulta_procedimiento_service.py`, `consulta_procedimiento_routes.py`, `repositories.py` | `test_consulta_procedimiento.py`   |
| **CU07**        | `ProcedimientoClinico`                                       | `ControladorAltaPaciente`          | `AltaPacienteService`          | `models.py`, `alta_paciente_service.py`, `alta_paciente_routes.py`, `repositories.py`                   | `test_alta_paciente.py`            |

---

# 9. Planificación

El trabajo se ha organizado en 8 semanas siguiendo una metodología de *vertical slicing*, en la que cada miembro del grupo asumió un conjunto de casos de uso completos (análisis, diseño, código y tests), evitando silos de conocimiento y garantizando que todos los integrantes trabajaran con todas las tecnologías.

**Semanas 1–2 — Lectura de requisitos y modelo de dominio**
El grupo leyó y analizó el documento de requisitos. Se definió el alcance de la práctica (CU01–CU07) y se elaboró el modelo de dominio completo del sistema, identificando todas las clases conceptuales, atributos y relaciones. Se configuró el repositorio de GitLab con la estructura de carpetas y el entorno de desarrollo (Poetry, Docker, PostgreSQL).

**Semanas 3–4 — Modelo de análisis**
Se identificaron las clases *boundary*, *control* y *entity* de cada caso de uso y se elaboraron los diagramas de clases y de secuencia de análisis para CU01–CU07. Se estableció la convención de trazabilidad: nombres de mensajes en camelCase en diagramas UML, y snake_case en el código Python.

**Semanas 5–6 — Diseño y arquitectura**
Se formalizó la arquitectura por capas (dominio, aplicación, infraestructura) y se elaboró el diagrama de paquetes. Se definieron los patrones de diseño utilizados (Repositorio, Experto en Información, JWT) y se documentaron las decisiones más relevantes.

**Semanas 7–8 — Implementación, pruebas y documentación**
Se implementaron los siete casos de uso con sus servicios, rutas, repositorios y modelos ORM. Se añadieron 41 tests automáticos (unitarios y de integración), se configuró la colección Bruno para validación manual y se completó el README.

---

# 10. Conclusiones

## Dificultades

La principal dificultad encontrada fue la **coordinación entre miembros** al compartir ficheros de infraestructura como `repositories.py`, `orm_models.py` y `conftest.py`. La ausencia de una convención de nombres única desde el principio generó inconsistencias (mezcla de camelCase y snake_case) que requirieron una sesión de refactorización conjunta antes de fusionar las ramas. Adicionalmente, la gestión de dependencias entre casos de uso (CU05 depende de que CU04 haya creado la analítica pendiente) exigió definir *fixtures* de prueba que simularan el estado previo necesario.

## Decisiones

La decisión de aplicar *vertical slicing* resultó acertada: cada miembro entregó funcionalidad completa y verificable en lugar de una capa horizontal sin tests. La adopción del Patrón Repositorio facilitó la sustitución de PostgreSQL por SQLite en memoria para los tests sin modificar ninguna lógica de negocio. El uso de JWT con el decorador `@requiere_token` centraliza la autenticación y simplifica la protección de rutas.

## Aprendizaje

La práctica ha permitido consolidar la trazabilidad entre los *workflows* de análisis, diseño e implementación: cada clase de análisis (*boundary*, *control*, *entity*) tiene su equivalente directo en el código (ruta Flask, servicio de aplicación, entidad de dominio). La separación entre modelos de dominio y modelos ORM, aunque añade código, elimina el acoplamiento a *SQLAlchemy* en la capa de negocio y simplifica enormemente las pruebas.

## Mejoras futuras

- Implementar los casos de uso CU08–CU14 (diagnóstico radiológico, biopsia, intervención quirúrgica) para completar el flujo clínico.
- Añadir paginación en los *endpoints* de listado (`/api/analiticas/pendientes`, `/api/pacientes/<id>/procedimientos`).
- Incorporar una interfaz gráfica web que consuma la API REST.
- Configurar el *pipeline* de CI/CD en GitLab (`.gitlab-ci.yml`) para ejecutar los tests automáticamente en cada *merge request*.
- Ampliar la cobertura de tests con casos límite adicionales y pruebas de carga.

---

# Anexo I

## Videodefensa

[ENLACE]