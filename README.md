# Práctica DIAS Grupo kilo

## Integrantes
- Daniel del Pozo Gómez
- Jorge López Rodríguez
- Daniel Fernández Varona

## Repositorio
https://gitlab.inf.uva.es/daferna/dias2526-kilo.git

# 1. Introducción
Breve descripción del sistema y del objetivo de la práctica.

# 2. Alcance del trabajo
## Funcionalidad trabajada
- CU01 Iniciar sesión
- CU02 Registrar paciente

## Decisiones sobre el alcance funcional
Indicar qué aspectos de los casos de uso se han simplificado, omitido o adaptado durante el desarrollo.

# 3. Modelo de dominio
## 3.1 Clases identificadas
Descripción de las principales clases del dominio.

## 3.2 Diagrama de dominio
![Dominio](docs/diagramas/ModeloDominio.png)

## 3.3 Comentarios
A la hora de la creación del modelo de dominio se han tomado las decisiones:

- **Claves Naturales vs Sustitutos**: hemos mantenido el `dni` como identificador para `Especialista` y `Paciente`, pero hemos introducido `id` para gestionar la clave primaria.
- **Tipos de datos**: para el atributo `telefono` hemos decidido usar `str` en lugar de `int` para evitar la pérdida de 0's a la izquierda y el `+` para los prefijos internacionales.
- **Variables delegadas**: las validaciones de los datos recaen únicamente en los objetos del dominio, cumpliendo el patrón Experto en Información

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

## 4.2 Clases de análisis
### CU01: Iniciar sesión
Se han identificado 3 clases: 
  - *boundary*: **VistaLogin**: Interfaz responsable de capturar las credenciales y mostrar los mensajes de éxito o error.
  - *controller*: **ControladorLogin**: Gestiona la lógica de la petición, coordinando la búsqueda del especialista y la validación de la clave.
  - *entity*: **Especialista**: Representa al profesional en el sistema y contiene la lógica para verificar si una contraseña es correcta.

![Análisis](docs/diagramas/images/cd_CU01.png)

### CU02: Registrar paciente
Se han identificado 3 clases de análisis: 

- *boundary*: **VistaRegistroPaciente**: Interfaz encargada de capturar los datos del formulario y mostrar los mensajes de confirmación o los errores de validación.
- *controller*: **ControladorRegistroPaciente**: Orquesta el flujo del registro, coordinando la validación de los datos y la posterior creación de la entidad.
- *entity*: **Paciente**: Representa al sujeto clínico y encapsula la lógica necesaria para validar que los datos introducidos cumplen con las reglas del dominio (formatos de DNI, obligatoriedad de campos, etc.).

![Análisis](docs/diagramas/images/cd_CU02.png)

### CU03: Crear Procedimiento Clínico
Se han identificado 4 clases:
- *boundary*: **PantallaProcedimiento**: Interfaz responsable de capturar la selección del paciente y mostrar los mensajes de éxito o error.
- *controller*: **ControladorCrearProcedimiento**: Gestiona la lógica de la petición, coordinando la comprobación de estado del paciente y la creación del nuevo procedimiento.
- *entity*: **Paciente**: Representa al sujeto clínico en el sistema y contiene la lógica para verificar si ya dispone de un procedimiento activo.
- *entity*: **ProcedimientoClinico**: Representa el nuevo registro que será instanciado en el sistema en caso de cumplir las condiciones.
![Análisis](docs/diagramas/images/cd_CU03.png)

### CU04: Registrar Informe Clínico Inicial
Se han identificado 6 clases:
- *boundary*: **VistaInformeClinico**: Interfaz responsable de capturar los datos clínicos (antecedentes, síntomas y exploración) y confirmar el registro.
- *controller*: **ControladorRegistrarInforme**: Gestiona la lógica de la petición, coordinando el almacenamiento del informe y la generación automatizada de la orden analítica.
- *entity*: **ProcedimientoClinico**: Representa el contenedor activo del paciente donde se deben anexar y persistir los nuevos registros médicos.
- *entity*: **InformeClinicoInicial**: Representa el documento con los datos de la exploración clínica que se instancia en el sistema.
- *entity*: **Analitica**: Representa la solicitud de prueba médica que se genera de manera obligatoria y automatizada en estado pendiente.
- *entity*: **Urologo**: Representa al profesional facultativo responsable para salvaguardar la trazabilidad de la firma del informe y la solicitud.
![Análisis](docs/diagramas/images/cd_CU04.png)

## 4.3 Diagramas de secuencia
### CU01: Iniciar sesión:
![Secuencia](docs/diagramas/images/sd_CU01.png)

### CU02: Registrar paciente:
![Secuencia](docs/diagramas/images/sd_CU02.png)

### CU03: Crear Procedimiento Clínico
![Secuencia](docs/diagramas/images/sd_CU03.png)

### CU04: Registrar Informe Clínico Inicial
![Secuencia](docs/diagramas/images/sd_CU04.png)

## 4.4 Comentarios
Para asegurar una trazabilidad correcta entre la fase de análisis y la implementación, se ha decidido que los mensajes de los diagramas de secuencia (`checkPassword`, `validData`, `getEspecialista`) tengan los nombres de los métodos en el código. Esto garantiza que cualquier cambio en la lógica se refleje entre la documentación y el código.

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
- **Seguridad y JWT**: El hashing de contraseñas hemos decidido que se haga con `werkzeug.security` dentro de la entidad `Especialista`, y la generación del token JWT exigido por los requisitos se ha implementado en el servicio de aplicación correspondiente.
- **Variables de entorno**: Los datos sensibles (credenciales de BD, `SECRET_KEY`) se inyectan mediante `python-dotenv` y un archivo `.env`.

# 6. Implementación
## 6.1 Estructura del código
- `docs/`: contiene los enunciados y los diagramas.
- `src/domain`: entidades centrales (`models.py`) implementadas con `@dataclass`.
- `src/application`: servicios que implementan los casos de uso.
- `src/infrastructure`: configuración de la base de datos, modelos SQLAlchemy y persistencia.

## 6.2 Tecnologías
- **Lenguaje**: Python >= 3.12
- **Gestión de dependencias**: Poetry
- **Framework Web**: Flask (Werkzeug)
- **Base de datos**: PostgreSQL 16 (vía Docker)
- **ORM y drivers**: Flask-SQLAlchemy, psycopg2-binary
- **Seguridad**: PyJWT, python-dotenv

## 6.3 Descripción
Cómo se ha implementado la funcionalidad.

## 6.4 Ejecución
### Instalación
```bash
poetry install
poetry run python -m app.main #Este es un ejemplo
```

# 7. Pruebas
## 7.1 Estrategia
La estrategia de pruebas se ha diseñado en dos niveles para garantizar la máxima robustez del código:
- **Pruebas Unitarias de Dominio:** Se aísla la lógica de negocio (entidades) para comprobar que las reglas de validación funcionan correctamente sin depender de frameworks ni bases de datos.
- **Pruebas de Integración (API y Rutas):** Se simulan peticiones HTTP utilizando el cliente de pruebas de Flask. Para cumplir con los requisitos y aislar el entorno, se ha configurado un *fixture* en `conftest.py` que intercepta la inicialización de la aplicación y sustituye PostgreSQL por una base de datos temporal en memoria RAM (`sqlite:///:memory:`). Esto permite pruebas ultrarrápidas y seguras sin afectar al entorno de desarrollo.

## 7.2 Tests implementados
Se ha implementado una batería total de **!!!!20!!!!** tests automáticos:

- **`conftest.py`:** Configuración del entorno de pruebas, inyección de la base de datos en RAM y creación de un Especialista (Urólogo) simulado para los tests de autorización.
- **Dominio (`test_models.py`):** Comprueban el correcto funcionamiento y múltiples casos de error.
- **Rutas de API (`test_routes.py`):** Tests para validar los endpoints:

## 7.3 Ejecución
## 7.3 Ejecución
Para ejecutar la batería completa de pruebas con nivel de detalle:
```bash
poetry run pytest -v
```

Para ejecutar únicamente los tests lógicos de dominio:
```bash
poetry run pytest tests/test_models.py -v
```

Para ejecutar las pruebas de integración de la API REST:
```bash
poetry run pytest tests/test_routes.py -v
```

## 7.4 Cobertura (opcional)
Se ha alcanzado un **100% de cobertura efectiva** sobre el código implicado en los casos de uso CU01 y CU02, verificando que se entra en todas las ramificaciones condicionales de validación y control de errores.

# 8. Trazabilidad
| **Caso de uso** | **Dominio** | **Análisis** | **Diseño** | **Código** | **Test** |
|---|---|---|---|---|---|
| **CU01** | `Especialista` | `ControladorLogin` | `LoginService` | `src/domain/models.py`, `src/application/login_service.py`, `src/infrastructure/login_routes.py` | `tests/test_routes.py` |
| **CU02** | `Paciente`, `Urologo` | `ControladorRegistroPaciente` | `RegistroPacienteService` | `src/domain/models.py`, `src/application/registro_paciente_service.py`, `src/infrastructure/registro_paciente_routes.py` | `tests/test_models.py`, `tests/test_routes.py` |

# 9. Planificación
Explicar cómo se ha organizado el trabajo durante las 8 semanas.

# 10. Conclusiones
- Dificultades
- Decisiones
- Aprendizaje
- Mejoras futuras

# Anexo I
## Videodefensa
<Enlace a la videodefensa>