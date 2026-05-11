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
![Dominio](docs/diagramas/dominio.png)

## 3.3 Comentarios
Explicación de decisiones tomadas.

# 4. Modelo de análisis
## 4.1 Casos de uso
### CU01: Iniciar sesión
Este caso de uso permite que cualquier Especialista acceda al sistema validando su identidad.

### CU02: Registrar paciente
Este caso de uso permite que el Urólogo dé de alta a un nuevo paciente en el sistema introduciendo sus datos personales (nombre, apellidos, DNI, fecha de nacimiento, dirección y teléfono).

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

## 4.3 Diagramas de secuencia
### CU01: Iniciar sesión:
![Secuencia](docs/diagramas/images/sd_CU01.png)

### CU02: Registrar paciente:
![Secuencia](docs/diagramas/images/sd_CU02.png)

## 4.4 Comentarios
Decisiones importantes.

# 5. Diseño
## 5.1 Arquitectura
Describir la arquitectura del sistema basada en la separación en capas (domain, application, infrastructure).
- el papel de cada capa
- las responsabilidades principales
- cómo se relacionan entre sí

## 5.2 Diagrama de arquitectura
![Arquitectura](docs/diagramas/arquitectura.png)

## 5.3 Diseño de clases
![Clases](docs/diagramas/diseno_clases.png)

## 5.4 Decisiones de diseño
Describir las principales decisiones de diseño adoptadas, incluyendo:
- uso de patrones (si aplica)
- asignación de responsabilidades entre clases y capas
- organización del código

Por cada decisión relevante, justificar:
- qué problema resuelve
- cómo se relaciona con los casos de uso y el modelo de análisis
- qué impacto tiene en la implementación

# 6. Implementación
## 6.1 Estructura del código
Explicación de carpetas.

## 6.2 Tecnologías
Lenguaje, librerías, herramientas.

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
Qué se prueba y por qué.

## 7.2 Tests implementados
Descripción breve.

## 7.3 Ejecución
```bash
poetry run pytest # Esto es un ejemplo
```

## 7.4 Cobertura (opcional)

# 8. Trazabilidad
| **Caso de uso** | **Dominio** | **Análisis** | **Diseño** | **Código** | **Test** |
|---|---|---|---|---|---|
| CUxx | Clase X | Secuencia Y | Servicio Z | modulo.py | test_modulo.py |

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