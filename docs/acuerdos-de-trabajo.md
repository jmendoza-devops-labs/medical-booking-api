# Acuerdos de trabajo — Sistema de Reservas Médicas (SRM)

## 1. Workflow del tablero

El proyecto utiliza Scrum para la gestión del trabajo y
GitHub Flow para el desarrollo de funcionalidades.

| Estado | Qué significa | Quién mueve la tarjeta y cuándo |
|---|---|---|
| To Do | Trabajo pendiente y priorizado. | El Product Owner incorpora el elemento al backlog. |
| In Progress | Trabajo en desarrollo, pruebas o revisión. | El desarrollador al iniciar la implementación. |
| Done | Trabajo terminado que cumple la Definition of Done. | Jira Automation después de la fusión del PR, previa verificación de calidad. |

### Automatizaciones activas

- **SRM – Bug entra priorizado:** asigna prioridad High y la
  etiqueta `reportado-cliente` a los bugs registrados.
- **SRM – Tomar historia:** asigna la historia al usuario que
  inicia el trabajo y genera un comentario con la rama
  sugerida y las recomendaciones de desarrollo.
- **SRM – PR fusionado → Done:** detecta la fusión de un
  Pull Request, espera 30 segundos, verifica que no existan
  PR abiertos asociados y cambia el elemento a Done.

### Flujo de desarrollo

1. Actualizar la rama main.
2. Crear una rama específica para el elemento de Jira.
3. Implementar la funcionalidad y sus pruebas.
4. Ejecutar las pruebas localmente.
5. Publicar la rama y crear un Pull Request hacia main.
6. Solicitar la revisión de un colaborador.
7. Verificar la aprobación y la ejecución exitosa del CI.
8. Fusionar el Pull Request y eliminar la rama.
9. Verificar la transición a Done en Jira.

## 2. Definition of Done

Una historia se considera terminada cuando cumple todos
los siguientes criterios:

- [ ] Cumple todos los criterios de aceptación.
- [ ] Cada criterio de aceptación cuenta con al menos una prueba automatizada.
- [ ] Todas las pruebas locales se ejecutan exitosamente.
- [ ] Los commits incluyen la clave del elemento de Jira.
- [ ] El Pull Request está vinculado con Jira.
- [ ] El Pull Request tiene al menos una aprobación de un colaborador.
- [ ] Las observaciones de la revisión fueron resueltas.
- [ ] El check obligatorio `tests` de GitHub Actions está en verde.
- [ ] El README y la documentación están actualizados cuando corresponde.
- [ ] Los cambios fueron fusionados a main.
- [ ] No existen Pull Requests abiertos asociados a la historia.
- [ ] La historia se encuentra en Done en Jira.

### Responsabilidades de validación

**GitHub**

La protección de main exige un Pull Request, al menos una
aprobación y la ejecución exitosa del check obligatorio
`tests`. Las restricciones también se aplican a los
administradores.

**Jira**

La automatización verifica la fusión del Pull Request y
la ausencia de otros PR abiertos antes de realizar la
transición automática a Done.

**Desarrollador y revisor**

Verifican el cumplimiento funcional, los criterios de
aceptación, la calidad del código, la cobertura de los
escenarios y la actualización de la documentación.

### Incumplimiento de la Definition of Done

Si una historia incumple algún criterio, permanece en
desarrollo hasta su corrección. Si el sprint finaliza,
regresa al backlog para su repriorización.

## 3. Convenciones de nombres

### Ramas

Formato: `SRM-<número>-<descripcion-en-minusculas>`

Ejemplo: `SRM-6-consultar-horarios-disponibles`

Se utilizan letras minúsculas, guiones y palabras sin
tildes en la descripción de la rama.

### Commits

Formato: `SRM-<número> <acción realizada>`

Ejemplo: `SRM-6 Implementar consulta de horarios disponibles`

Los commits deben ser descriptivos, pequeños y estar
relacionados con un único elemento de trabajo.

### Pull Requests

Formato: `SRM-<número> <descripción de la funcionalidad>`

Ejemplo: `SRM-6 Consultar horarios disponibles de un médico`

Cada Pull Request debe incluir:

- Descripción de los cambios.
- Historia de Jira relacionada.
- Requerimiento funcional, cuando corresponda.
- Criterios de aceptación.
- Evidencia de las pruebas realizadas.
- Solicitud de revisión a un colaborador.

### Smart Commits

Se incluye la clave de Jira en los commits para mantener
la trazabilidad.

Se evita utilizar Smart Commits para realizar transiciones
de estado, dado que el cierre está gestionado mediante
la automatización de Jira después del merge del PR.

## 4. Gestión del backlog

### Responsable

José Mendoza Sánchez, en el rol de Product Owner del
proyecto individual, mantiene, refina y prioriza el
Product Backlog.

### Formato de historias de usuario

Cada historia se redacta utilizando el siguiente formato:

- Como [rol].
- Quiero [funcionalidad].
- Para [beneficio].

Los criterios de aceptación se documentan utilizando
la sintaxis Gherkin:

- Dado [contexto inicial].
- Cuando [acción del usuario].
- Entonces [resultado esperado].

Cada historia debe estar vinculada con su épica y su
requerimiento funcional correspondiente.

### Priorización y estimación

El backlog se prioriza considerando:

- Valor para el usuario.
- Dependencias funcionales.
- Riesgo técnico.
- Urgencia de los defectos.

Las historias de usuario se estiman mediante Story Points
utilizando la escala de Fibonacci 1, 2, 3, 5 y 8.

La estimación considera el esfuerzo relativo, la
complejidad y la incertidumbre técnica.

Las tareas técnicas y los bugs se gestionan de manera
independiente de las historias de usuario.

## 5. Lectura de las métricas del Sprint 1

### Velocity

- Story Points comprometidos: 6.
- Story Points completados: 6.
- Cumplimiento: 100 %.
- Historias completadas: 3.

Se completó la totalidad del alcance comprometido para
el Sprint 1, correspondiente a la consulta de
disponibilidad médica.

### Burndown Chart

El trabajo pendiente disminuyó progresivamente desde
6 hasta 0 Story Points, sin cambios de alcance.

La reducción se produjo de manera escalonada conforme
se completaron las tres historias.

| Historia | Puntos | Puntos restantes |
|---|---:|---:|
| Inicio del sprint | - | 6 |
| SRM-4 | 1 | 5 |
| SRM-5 | 2 | 3 |
| SRM-6 | 3 | 0 |

### Lead Time y Cycle Time

Valores aproximados obtenidos a partir de las fechas
de creación, los comentarios automáticos de inicio
y los registros de finalización del sprint.

| Historia | Lead Time | Cycle Time | Espera en To Do |
|---|---:|---:|---:|
| SRM-4 | 11 h 35 min | 36 min | 10 h 59 min |
| SRM-5 | 11 h 54 min | 21 min | 11 h 33 min |
| SRM-6 | 12 h 38 min | 18 min | 12 h 20 min |
| Promedio | 12 h 02 min | 25 min | 11 h 37 min |

La mayor parte del tiempo transcurrido corresponde
a la espera previa al inicio del desarrollo.

El tiempo de ciclo promedio estimado fue de 25 minutos
por historia.

### Decisión para el Sprint 2

Mantener un límite de trabajo en progreso de una
historia por desarrollador, solicitar las revisiones
inmediatamente después de publicar cada PR y registrar
los tiempos de espera para identificar oportunidades
de mejora.

Utilizar los 6 Story Points completados como referencia
inicial para la planificación del siguiente sprint.

### Limitaciones de la lectura

Los resultados corresponden a un único sprint de
duración reducida y tres historias de usuario dentro
de un entorno académico.

La muestra es insuficiente para establecer tendencias
de productividad o realizar predicciones confiables
sobre futuros sprints.