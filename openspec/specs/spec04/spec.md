# SPEC04 — Producción de taller, pladur, ejecución en obra y calidad

## Purpose

Coordinar la fabricación y ejecución en obra con órdenes de trabajo, secuencia
obligatoria de pladur, tareas programadas, inspecciones de calidad y reportes
diarios verificables.

## Contexto y objetivo

El sistema debe coordinar la transformación de materiales aprobados en mobiliario,
paneles y trabajos de obra terminados. Debe entregar a cada responsable la
información de fabricación, imponer la secuencia de tres etapas de
pladur/shirrock, organizar tareas por proyecto y verificar la calidad antes del
despacho o cierre de la jornada.

El objetivo es reducir errores de corte, reprocesos, avances fuera de secuencia,
fallas de calidad y reportes incompletos de trabajo en sitio.

## Usuarios

| Usuario | Necesidad principal |
|---|---|
| Carpintero / Operador de máquina | Consultar despieces, fabricar y registrar avances. |
| Project Manager | Asignar tareas, aprobar etapas y controlar desviaciones. |
| Especialista Pladurero / Shirrockero | Ejecutar y reportar las tres etapas constructivas. |
| Inspector de Calidad | Verificar dimensiones, acabados, iluminación y limpieza. |
| Instalador / Equipo de campo | Registrar jornadas, evidencias y cumplimiento de políticas. |
| Ayudante / Artista / Especialista invitado | Recibir tareas asignadas y registrar su ejecución y cumplimiento. |
| Diseñador Técnico | Proporcionar planos y especificaciones rectificadas. |

## Historias de usuario

### HU-PRD-01 — Órdenes de taller y despiece

Como carpintero u operador quiero consultar el despiece rectificado y las
especificaciones del mueble, para fabricar sin depender de instrucciones verbales.

### HU-PRD-02 — Secuencia de tres etapas

Como especialista de pladur/shirrock quiero registrar el avance por etapa, para que
ningún trabajo avance sin la aprobación de la etapa anterior.

### HU-PRD-03 — Tablero y programa de actividades

Como Project Manager quiero asignar tareas con fechas, responsables y tiempos,
para controlar el avance de cada proyecto.

### HU-CAL-01 — Inspección de calidad

Como inspector quiero verificar cada mueble o panel antes de su salida, para evitar
entregar elementos defectuosos o sucios.

### HU-CAL-02 — Reporte diario y cumplimiento

Como trabajador de campo quiero registrar la jornada y sus evidencias, para
demostrar el trabajo realizado y el cumplimiento de las políticas de la empresa.

## Requirements

### Requirement: RF-PRD-01 — Orden de trabajo de taller

El sistema deberá generar y presentar una orden de trabajo con la información
rectificada y aprobada necesaria para fabricar.

#### Scenario: Criterios de aceptación

- **Cuando** un proyecto esté aprobado para producción, **entonces** el carpintero
  deberá poder consultar el despiece, las guías de ensamble y las especificaciones
  vinculadas a la versión aprobada.
- **Cuando** una orden de taller no tenga plano o especificación obligatoria,
  **entonces** no deberá quedar lista para fabricación.
- **Cuando** se complete la fabricación de un módulo, **entonces** la orden deberá
  pasar a pendiente de control de calidad.
- **Cuando** cambie el diseño rectificado después de generar la orden, **entonces**
  la orden deberá identificar la versión que se debe utilizar.

### Requirement: RF-PRD-02 — Validación de iluminación

El sistema deberá controlar que los elementos con iluminación cumplan el voltaje
definido en la especificación.

#### Scenario: Criterios de aceptación

- **Cuando** un mueble requiera iluminación, **entonces** la orden deberá indicar si
  el circuito utiliza 12 V o 24 V.
- **Cuando** el operador registre el ruteado o preparación de iluminación, **entonces**
  deberá confirmar el voltaje indicado en la especificación.
- **Cuando** el voltaje registrado no coincida con el diseño, **entonces** el sistema
  deberá impedir la finalización de la tarea y registrar la discrepancia.
- **Cuando** la prueba de iluminación falle, **entonces** el elemento deberá quedar
  pendiente de reproceso y no deberá liberarse para despacho.

### Requirement: RF-PRD-03 — Secuencia de pladur/shirrock

El sistema deberá imponer el avance secuencial de las etapas:

1. Estructura o Frame.
2. Forrado con planchas.
3. Acabado o Finishero.

#### Scenario: Criterios de aceptación

- **Cuando** un especialista intente iniciar el forrado, **entonces** el sistema
  deberá comprobar que la estructura esté aprobada por el Project Manager.
- **Cuando** la estructura no tenga aprobación y evidencia de inspección, **entonces**
  el sistema deberá bloquear el inicio del forrado.
- **Cuando** el forrado sea validado, **entonces** la etapa de acabado deberá quedar
  disponible para el especialista correspondiente.
- **Cuando** una persona intente registrar avance en una etapa posterior sin la
  aprobación anterior, **entonces** el sistema deberá rechazar la operación.
- **Cuando** una etapa aprobada deba repetirse por defecto o cambio, **entonces** las
  etapas dependientes deberán quedar condicionadas a la nueva aprobación.

### Requirement: RF-PRD-04 — Tablero de tareas

El sistema deberá organizar las tareas de cada proyecto con fecha, responsable,
rol y tiempo estimado.

#### Scenario: Criterios de aceptación

- **Cuando** el Project Manager cree una tarea, **entonces** deberá indicar un
  responsable ejecutor y un tiempo estimado.
- **Cuando** una tarea requiera coordinación, **entonces** deberá poder asociar
  responsables directos e indirectos.
- **Cuando** una tarea supere su fecha prevista sin completarse, **entonces** deberá
  marcarse como desviación de tiempo y notificarse al Project Manager.
- **Cuando** un trabajador consulte su jornada, **entonces** solo deberá ver sus
  tareas asignadas ordenadas por prioridad y horario.
- **Cuando** una tarea sea reasignada, **entonces** deberán conservarse el
  responsable anterior, el nuevo responsable y el motivo.

### Requirement: RF-CAL-01 — Inspección de calidad de taller

El sistema deberá exigir una inspección antes de liberar muebles, paneles o
elementos terminados.

#### Scenario: Criterios de aceptación

- **Cuando** se solicite la liberación de un elemento, **entonces** el inspector
  deberá evaluar exactitud dimensional, escuadras y cantos, acabados, iluminación
  cuando aplique y limpieza total.
- **Cuando** un punto de la lista sea rechazado, **entonces** el elemento deberá
  pasar a reproceso de taller y notificarse al responsable.
- **Cuando** todos los puntos sean aprobados, **entonces** el inspector deberá poder
  registrar su aprobación y habilitar el elemento para despacho.
- **Cuando** un elemento aprobado vuelva a modificarse, **entonces** deberá requerir
  una nueva inspección antes de su salida.

### Requirement: RF-CAL-02 — Evidencia y liberación

El sistema deberá conservar la evidencia de la inspección y controlar la liberación
de cada elemento.

#### Scenario: Criterios de aceptación

- **Cuando** se complete una inspección, **entonces** deberán conservarse el
  inspector, fecha UTC, resultado, observaciones y evidencias requeridas.
- **Cuando** exista un rechazo, **entonces** el sistema deberá impedir la impresión o
  emisión de una confirmación de calidad aprobada.
- **Cuando** exista una aprobación completa, **entonces** el elemento deberá poder
  identificarse como aprobado para despacho.

### Requirement: RF-CAL-03 — Reporte diario de obra

El sistema deberá permitir registrar el trabajo realizado durante cada jornada en
sitio.

#### Scenario: Criterios de aceptación

- **Cuando** un instalador o especialista cierre su jornada, **entonces** deberá
  registrar las horas, actividades y proyecto atendido.
- **Cuando** se envíe el reporte diario, **entonces** deberá incluir fotografías
  obligatorias del área limpia y organizada.
- **Cuando** el trabajador complete el reporte, **entonces** deberá confirmar el
  cumplimiento de horario, vestimenta, trato formal, confidencialidad y no oferta
  de servicios propios.
- **Cuando** el Project Manager revise el reporte, **entonces** deberá poder
  aprobarlo o devolverlo con un motivo.
- **Cuando** el reporte sea aprobado, **entonces** las horas deberán vincularse al
  costo de mano de obra del proyecto.

### Requirement: RF-CAL-04 — Cumplimiento de políticas

El sistema deberá registrar el cumplimiento o incumplimiento de las políticas
operativas de campo.

#### Scenario: Criterios de aceptación

- **Cuando** falte una confirmación obligatoria de política, **entonces** el reporte
  no deberá considerarse completo.
- **Cuando** se declare un incumplimiento, **entonces** deberá registrarse la
  política afectada, el responsable, la fecha y la observación.
- **Cuando** una evidencia sea rechazada por el Project Manager, **entonces** el
  reporte deberá volver a estado pendiente de corrección.

## Requisitos no funcionales

1. Las órdenes de taller, aprobaciones, inspecciones y reportes deberán identificar
   siempre el proyecto y la versión de la información utilizada.
2. La secuencia de etapas deberá ser determinista y no depender de una validación
   visual del tablero.
3. Las evidencias de calidad y de campo deberán conservar su relación con la
   tarea, elemento o jornada correspondiente.
4. Los mensajes de bloqueo de secuencia, reproceso y rechazo deberán estar en
   español y utilizar códigos estables.
5. Las aprobaciones y liberaciones deberán ser auditables y no deberán sobrescribir
   resultados anteriores.
6. **[NECESITA ACLARACIÓN]** No están definidos los objetivos de disponibilidad,
   tamaño máximo de evidencias ni tiempo de sincronización en campo.

## Casos límite

1. Una orden de taller se genera con un plano que luego queda obsoleto.
2. Un mueble contiene varios circuitos LED con voltajes distintos.
3. La especificación indica iluminación, pero no indica voltaje.
4. La estructura de pladur se aprueba y luego se reabre por una modificación.
5. Dos frentes del mismo proyecto avanzan en etapas diferentes.
6. Se intenta registrar una etapa posterior después de una aprobación revocada.
7. Una tarea tiene dos responsables con horarios superpuestos.
8. Una tarea vence durante una jornada que aún no ha sido reportada.
9. Un inspector rechaza solo una parte de un mueble compuesto.
10. Un mueble aprobado vuelve a modificarse antes del despacho.
11. El trabajador no puede adjuntar fotografías por falta de conexión.
12. La fotografía muestra un área limpia, pero no permite identificar el proyecto.
13. Un reporte diario se envía tarde o se corrige después de ser aprobado.
14. Dos trabajadores registran horas sobre la misma actividad.
15. El Project Manager no responde a una solicitud de aprobación.

## Fuera de alcance

1. Diseño asistido de planos o cálculo estructural.
2. Control automático de máquinas de corte.
3. Gestión de nómina o liquidación laboral.
4. Planificación de compras e inventario.
5. Cobros, facturación al cliente y cierre financiero.
6. Evaluación jurídica de las políticas de confidencialidad y no competencia.

## Criterios de finalización

1. HU-PRD-01 a HU-PRD-03 y HU-CAL-01 a HU-CAL-02 tienen requisitos trazables.
2. Las tres etapas de pladur están definidas con sus bloqueos y aprobaciones.
3. Las órdenes, tareas, inspecciones y reportes tienen responsables y estados
   verificables.
4. Ningún elemento rechazado puede quedar liberado para despacho.
5. Todos los criterios de aceptación tienen pruebas automatizadas y de regresión
   conforme a la constitución del proyecto.
6. Los cambios de estado, aprobaciones, reprocesos y evidencias se pueden auditar.

## Dudas abiertas

1. **[NECESITA ACLARACIÓN]** ¿Qué roles pueden aprobar cada etapa de pladur?
2. **[NECESITA ACLARACIÓN]** ¿Qué fotografía o evidencia es obligatoria para aprobar
   Frame y cada etapa posterior?
3. **[NECESITA ACLARACIÓN]** ¿Se permiten frentes parciales o etapas paralelas dentro
   de un mismo proyecto?
4. **[NECESITA ACLARACIÓN]** ¿Qué precisión dimensional se considera aceptable en
   cada tipo de mueble o panel?
5. **[NECESITA ACLARACIÓN]** ¿Qué campos son obligatorios en una orden de taller?
6. **[NECESITA ACLARACIÓN]** ¿Cuánto tiempo puede permanecer una tarea vencida antes
   de escalarse?
7. **[NECESITA ACLARACIÓN]** ¿Quién puede reabrir una inspección aprobada?
8. **[NECESITA ACLARACIÓN]** ¿Cuántas fotografías y qué tamaño máximo se exige en
   un reporte diario?
9. **[NECESITA ACLARACIÓN]** ¿Cómo se corrigen horas reportadas después de su
   aprobación?
10. **[NECESITA ACLARACIÓN]** ¿Qué consecuencias operativas tiene declarar un
    incumplimiento de política?
