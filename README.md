# Medical Booking API

API REST para la gestión de reservas médicas, desarrollada con
Python y FastAPI, aplicando prácticas DevOps, integración continua
y desarrollo colaborativo mediante GitHub Flow.

## 1. Información del proyecto

| Campo | Descripción |
|---|---|
| Proyecto | Sistema de Reservas Médicas |
| Clave Jira | SRM |
| Autor | José Mendoza Sánchez |
| Curso | DevOps & Project Management Fundamentals |
| Metodología | Scrum |
| Estrategia de desarrollo | GitHub Flow |

## 2. Problemática

Una clínica requiere digitalizar la gestión de citas médicas
para reducir los tiempos de espera, evitar reservas duplicadas
y mejorar la administración de los horarios de atención.

## 3. Objetivo

Desarrollar una API REST que permita a los pacientes consultar
especialidades, médicos y horarios disponibles, así como
gestionar sus reservas médicas.

## 4. Tecnologías

| Tecnología | Uso |
|---|---|
| Python 3.14 | Lenguaje de programación |
| FastAPI | Desarrollo de API REST |
| Uvicorn | Servidor ASGI |
| Pytest | Pruebas automatizadas |
| HTTPX | Cliente HTTP para pruebas |
| JSON | Almacenamiento inicial de datos |
| GitHub | Control de versiones |
| GitHub Actions | Integración continua prevista |
| Jira | Gestión del backlog y seguimiento |

## 5. Estructura del proyecto

```text
medical-booking-api/
├── datos/
│   ├── especialidades.json
│   ├── medicos.json
│   └── horarios.json
├── docs/
│   └── requerimientos.md
├── tests/
│   └── test_health.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## 6. Requisitos previos

- Python 3.14
- Git
- pip

## 7. Instalación

### Clonar el repositorio

```bash
git clone https://github.com/jmendoza-devops-labs/medical-booking-api.git
cd medical-booking-api
```

### Crear el entorno virtual

```bash
python -m venv .venv
```

### Activar el entorno virtual

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### Instalar dependencias

```bash
python -m pip install -r requirements.txt
```

## 8. Ejecución del proyecto

```bash
python -m uvicorn main:app --reload
```

### Servicios disponibles

| Recurso | URL |
|---|---|
| Health Check | http://127.0.0.1:8000/health |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

## 9. Funciones disponibles

| Historia | Funcionalidad | Método | Endpoint |
|---|---|---|---|
| Técnica | Verificar el estado de la API | GET | `/health` |
| SRM-4 | Consultar especialidades médicas activas | GET | `/especialidades` |
| SRM-5 | Consultar médicos activos por especialidad | GET | `/especialidades/{especialidad_id}/medicos` |
| SRM-6 | Consultar horarios disponibles por médico y fecha | GET | `/medicos/{medico_id}/horarios?fecha=YYYY-MM-DD` |

### Ejemplo de respuesta

```json
{
    "estado": "ok"
}
```

## 10. Pruebas automatizadas

Ejecutar todas las pruebas desde la raíz del proyecto.

```bash
python -m pytest -v
```

## 11. Requerimientos funcionales

Los requerimientos funcionales y su relación con las historias
de usuario se encuentran documentados en:

- [Requerimientos funcionales](docs/requerimientos.md)

## 12. Convenciones de desarrollo

- [Acuerdos de trabajo y Definition of Done](docs/acuerdos-de-trabajo.md).
- Tests: se ejecutan en cada PR con GitHub Actions (workflow CI, job tests).

### Ramas

Formato:

```text
<CLAVE>-<numero>-<descripcion-corta>
```

Ejemplo:

```text
SRM-4-consultar-especialidades
```

### Commits

Los mensajes deben incluir la clave de Jira correspondiente.

Ejemplo:

```text
SRM-4 Implementar consulta de especialidades médicas
```

### Pull Requests

Los títulos deben incluir la clave de la historia de usuario.

Ejemplo:

```text
SRM-4 Consultar especialidades médicas
```

Cada Pull Request deberá incluir:

- Descripción de los cambios.
- Historia de usuario relacionada.
- Criterios de aceptación cubiertos.
- Pruebas realizadas.
- Revisión y aprobación de un colaborador.

## 13. Flujo de trabajo

1. Seleccionar una historia del Sprint en Jira.
2. Mover la historia a In Progress.
3. Crear una rama desde main actualizada.
4. Implementar la funcionalidad.
5. Desarrollar las pruebas automatizadas.
6. Ejecutar las pruebas localmente.
7. Registrar los cambios mediante commits.
8. Publicar la rama en GitHub.
9. Crear un Pull Request.
10. Solicitar la revisión de un colaborador.
11. Verificar los controles de calidad configurados.
12. Fusionar los cambios en main.
13. Verificar el cierre de la historia en Jira.

## 14. Consideraciones

Proyecto desarrollado con fines académicos.

Todos los datos utilizados son ficticios y no contienen
información real de pacientes.

