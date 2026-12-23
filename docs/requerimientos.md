# Requerimientos funcionales

## 1. Información del proyecto

- **Proyecto:** Sistema de Reservas Médicas
- **Clave Jira:** SRM
- **Repositorio:** medical-booking-api
- **Autor:** José Mendoza Sánchez
- **Versión:** 1.0.0

## 2. Contexto del negocio

Una clínica necesita digitalizar la gestión de sus citas médicas.
Actualmente, los pacientes deben comunicarse telefónicamente
para consultar la disponibilidad de los médicos y realizar reservas,
lo que genera tiempos de espera, duplicidad de citas y dificultades
para administrar los horarios de atención.

Se requiere desarrollar una API REST que permita centralizar
la consulta de disponibilidad médica y la gestión de reservas.

## 3. Objetivo

Facilitar la consulta de disponibilidad médica y la gestión de citas,
optimizando los tiempos de atención y evitando la duplicidad
de reservas.

## 4. Actores

| Actor | Responsabilidad |
|---|---|
| Paciente | Consultar disponibilidad y gestionar sus citas. |
| Administrador | Gestionar los horarios de atención médica. |

## 5. Requerimientos funcionales

### RF-01 - Consultar especialidades médicas

El sistema deberá permitir consultar las especialidades médicas
activas, mostrando su identificador y nombre.

- Actor: Paciente
- Historia Jira: SRM-4
- Prioridad: Alta

### RF-02 - Consultar médicos por especialidad

El sistema deberá permitir consultar los médicos activos
pertenecientes a una especialidad determinada.

- Actor: Paciente
- Historia Jira: SRM-5
- Prioridad: Alta

### RF-03 - Consultar horarios disponibles

El sistema deberá permitir consultar los horarios disponibles
de un médico para una fecha determinada, excluyendo horarios
reservados, bloqueados y fechas pasadas.

- Actor: Paciente
- Historia Jira: SRM-6
- Prioridad: Alta

### RF-04 - Reservar una cita médica

El sistema deberá permitir registrar una cita médica en un horario
disponible, generando un código único de reserva y evitando
la duplicidad de citas.

- Actor: Paciente
- Historia Jira: SRM-7
- Prioridad: Alta

### RF-05 - Consultar mis citas médicas

El sistema deberá permitir al paciente consultar sus citas
registradas, mostrando el médico, especialidad, fecha,
hora y estado de la reserva.

- Actor: Paciente
- Historia Jira: SRM-8
- Prioridad: Alta

### RF-06 - Cancelar una cita médica

El sistema deberá permitir cancelar una cita médica futura
confirmada, liberando el horario para nuevas reservas.

- Actor: Paciente
- Historia Jira: SRM-9
- Prioridad: Media

### RF-07 - Reprogramar una cita médica

El sistema deberá permitir modificar la fecha y hora de una
cita confirmada, siempre que exista disponibilidad.

- Actor: Paciente
- Historia Jira: SRM-10
- Prioridad: Media

### RF-08 - Registrar horarios de atención

El sistema deberá permitir registrar los horarios de atención
de los médicos, validando que no existan superposiciones.

- Actor: Administrador
- Historia Jira: SRM-11
- Prioridad: Alta

### RF-09 - Actualizar horarios de atención

El sistema deberá permitir modificar los horarios de atención
que no tengan reservas confirmadas.

- Actor: Administrador
- Historia Jira: SRM-12
- Prioridad: Media

### RF-10 - Bloquear horarios de atención

El sistema deberá permitir bloquear horarios disponibles
por ausencia del médico u otros motivos administrativos.

- Actor: Administrador
- Historia Jira: SRM-13
- Prioridad: Media

## 6. Matriz de trazabilidad funcional

| Requerimiento | Historia Jira | Épica | Story Points |
|---|---|---|---:|
| RF-01 | SRM-4 | SRM-1 | 1 |
| RF-02 | SRM-5 | SRM-1 | 2 |
| RF-03 | SRM-6 | SRM-1 | 3 |
| RF-04 | SRM-7 | SRM-2 | 3 |
| RF-05 | SRM-8 | SRM-2 | 2 |
| RF-06 | SRM-9 | SRM-2 | 2 |
| RF-07 | SRM-10 | SRM-2 | 3 |
| RF-08 | SRM-11 | SRM-3 | 3 |
| RF-09 | SRM-12 | SRM-3 | 2 |
| RF-10 | SRM-13 | SRM-3 | 2 |

## 7. Reglas de negocio

- RN-01: Solo se mostrarán especialidades y médicos activos.
- RN-02: No se permitirán reservas en fechas pasadas.
- RN-03: Un horario no podrá tener dos reservas activas.
- RN-04: Los horarios bloqueados no estarán disponibles.
- RN-05: Solamente se podrán cancelar citas futuras confirmadas.
- RN-06: La reprogramación deberá conservar el código de reserva.
- RN-07: No se permitirá la superposición de horarios de un médico.

## 8. Alcance del Sprint 1

Permitir que los pacientes consulten las especialidades médicas,
los profesionales disponibles y sus horarios de atención.

| Historia | Requerimiento | Story Points |
|---|---|---:|
| SRM-4 | RF-01 | 1 |
| SRM-5 | RF-02 | 2 |
| SRM-6 | RF-03 | 3 |
| Total | | 6 |

## 9. Consideraciones técnicas

- Lenguaje: Python 3.14
- Framework: FastAPI
- Servidor: Uvicorn
- Pruebas automatizadas: Pytest
- Persistencia inicial: Archivos JSON
- Control de versiones: GitHub
- Integración continua: GitHub Actions
- Gestión del proyecto: Jira
- Metodología: Scrum
- Estrategia de desarrollo: GitHub Flow

El proyecto tiene fines académicos y utiliza exclusivamente
datos ficticios, sin información real de pacientes.