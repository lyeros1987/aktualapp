# SPEC02 — Ventas, cotización y levantamiento técnico

## Purpose

Convertir oportunidades comerciales en proyectos técnicamente viables y
rentables mediante clasificación por nicho, cotizaciones controladas,
especificaciones de materiales, rectificación de medidas y resolución de
puntos críticos.

## Contexto y objetivo

El sistema debe convertir una oportunidad comercial en una especificación técnica
viable y económicamente rentable. El proceso comprende la clasificación del lead,
la elaboración y validación de una cotización, el registro estructurado de
materiales, la rectificación de medidas en sitio y la gestión de puntos críticos
antes de liberar el proyecto a compras o producción.

El objetivo es evitar propuestas incompletas, márgenes negativos, errores de
medición y avances hacia producción con riesgos técnicos pendientes.

## Usuarios

| Usuario | Necesidad principal |
|---|---|
| Vendedor / Comercial | Registrar leads, clasificar oportunidades y preparar propuestas. |
| Project Manager | Revisar rentabilidad, coordinar decisiones y resolver bloqueos. |
| Diseñador Técnico | Capturar requerimientos, materiales, planos y medidas. |
| Medidor de Campo | Registrar las condiciones reales del sitio. |
| Director General / SuperAdmin | Aprobar excepciones de margen y decisiones críticas. |
| Cliente Final | Revisar y aprobar propuestas, diseños y especificaciones. |

## Historias de usuario

### HU-VEN-01 — Captación y clasificación por nicho

Como vendedor quiero registrar un lead con su nicho estratégico, para dirigirlo al
flujo comercial y técnico adecuado.

### HU-VEN-02 — Motor de cotización y venta rectificada

Como vendedor o Project Manager quiero calcular el margen real de una propuesta y
bloquear presupuestos no rentables, para proteger la rentabilidad del negocio.

### HU-VEN-03 — Seguimiento comercial y financiamiento

Como vendedor quiero mantener un seguimiento sistemático de cada cliente con
recordatorios y ofrecer las opciones de financiamiento disponibles, para
aumentar la conversión sin depender de la memoria personal.

### HU-DSG-01 — Requerimientos y especificación inicial de materiales

Como diseñador técnico quiero registrar materiales, acabados y requisitos
eléctricos detallados, para evitar ambigüedades antes de comprar o fabricar.

### HU-DSG-02 — Rectificación de medidas en sitio

Como medidor o diseñador quiero contrastar las medidas reales con el diseño
preliminar, para validar la viabilidad técnica antes de liberar el proyecto.

### HU-DSG-03 — Puntos críticos y bloqueo

Como Project Manager o diseñador quiero registrar y resolver incompatibilidades,
para impedir que un proyecto avance con riesgos técnicos pendientes.

## Requirements

### Requirement: RF-SAL-01 — Registro de lead

El sistema deberá permitir registrar una oportunidad comercial con la información
necesaria para iniciar su evaluación.

#### Scenario: Criterios de aceptación

- **Cuando** un vendedor registre un lead, **entonces** deberá indicar como mínimo
  la identidad y los datos de contacto definidos para la oportunidad.
- **Cuando** se registre un lead, **entonces** deberá seleccionarse obligatoriamente
  un nicho estratégico.
- **Cuando** se registre un lead, **entonces** deberá indicarse el canal de origen
  (lista comprada, anuncio digital, referencia u otro) para medir la efectividad
  comercial de cada canal.
- **Cuando** falte un dato obligatorio, **entonces** el sistema deberá impedir el
  registro y mostrar un mensaje de validación en español.
- **Cuando** se detecten datos que coincidan con una oportunidad existente,
  **entonces** el sistema deberá advertir la posible duplicidad antes de continuar.

### Requirement: RF-SAL-02 — Clasificación por nicho

El sistema deberá clasificar la oportunidad en uno de los nichos definidos por el
negocio:

1. Carpintería a medida.
2. Casa nueva / construcción.
3. Renovación integral de lujo.
4. Comercial: fachadas, herrería o césped artificial.

#### Scenario: Criterios de aceptación

- **Cuando** se seleccione un nicho, **entonces** el sistema deberá asociar el lead
  con el flujo de requerimientos correspondiente.
- **Cuando** el proyecto sea comercial y supere el umbral configurado, **entonces**
  deberá marcarse para el tratamiento comercial y logístico aplicable.
- **Cuando** un proyecto residencial sea elegible para financiamiento, **entonces**
  el sistema deberá mostrar las opciones disponibles para la propuesta.

### Requirement: RF-SAL-03 — Elaboración de cotización

El sistema deberá permitir construir una cotización con materiales, mano de obra,
servicios subcontratados y precio de venta.

#### Scenario: Criterios de aceptación

- **Cuando** se solicite el cálculo de rentabilidad, **entonces** el sistema deberá
  calcular:

  `Margen = (Precio de venta - (Materiales + Mano de obra + Subcontratas)) / Precio de venta`

- **Cuando** falte un costo requerido para el cálculo, **entonces** la cotización no
  deberá considerarse lista para emisión.
- **Cuando** el precio de venta sea cero o no permita calcular el margen, **entonces**
  el sistema deberá impedir la emisión y registrar el motivo.
- **Cuando** cambie un costo o una partida, **entonces** el sistema deberá conservar
  la versión anterior de la cotización.

### Requirement: RF-SAL-04 — Validación de rentabilidad

El sistema deberá comparar el margen calculado con el mínimo permitido para el
nicho del proyecto. En v1 el mínimo inicial es del 25 % para todos los nichos y
solo Dirección puede modificarlo.

#### Scenario: Criterios de aceptación

- **Cuando** el margen sea igual o superior al mínimo del nicho, **entonces** la
  cotización deberá poder continuar hacia revisión o envío.
- **Cuando** el margen sea inferior al mínimo del nicho, **entonces** el sistema
  deberá bloquear el envío al cliente y solicitar aprobación de una excepción.
- **Cuando** el Director General o SuperAdmin apruebe la excepción, **entonces** el
  sistema deberá registrar la persona, fecha, motivo y versión aprobada.
- **Cuando** una excepción sea rechazada, **entonces** la cotización deberá
  permanecer bloqueada.

### Requirement: RF-SAL-05 — Aprobación y congelación de la cotización

El sistema deberá conservar el importe y las condiciones de una cotización
aprobada por el cliente.

#### Scenario: Criterios de aceptación

- **Cuando** el cliente acepte una cotización, **entonces** el proyecto deberá pasar
  al estado de espera de rectificación de medidas.
- **Mientras** la cotización esté congelada, **cuando** un usuario intente modificar
  unilateralmente el precio, **entonces** el sistema deberá impedirlo.
- **Cuando** una modificación posterior afecte precio, materiales o alcance,
  **entonces** deberá quedar identificada como cambio pendiente de aprobación.

### Requirement: RF-SAL-06 — Ficha estructurada de requerimientos

El sistema deberá permitir registrar los elementos del diseño y sus especificaciones
de materiales.

#### Scenario: Criterios de aceptación

- **Cuando** un diseñador agregue un material, **entonces** deberá indicar el código
  de material, acabado y cantidad o unidad aplicable.
- **Cuando** un elemento incluya iluminación LED, **entonces** deberá indicarse si
  utiliza 12 V o 24 V.
- **Cuando** un elemento requiera una subcontrata, **entonces** deberá quedar
  vinculado a una partida de compra o trabajo externo.
- **Cuando** la ficha esté completa, **entonces** deberá poder enviarse a revisión
  del cliente con el desglose de especificaciones.
- **Cuando** una especificación se envíe a revisión, **entonces** deberá conservar
  la versión que vio el cliente.

### Requirement: RF-SAL-07 — Rectificación de medidas

El sistema deberá registrar las medidas reales del sitio y compararlas con las
medidas del diseño preliminar. La tolerancia técnica inicial es de ±5 mm para
carpintería/acabados y ±15 mm para pladur/estructuras, configurable por material.

#### Scenario: Criterios de aceptación

- **Cuando** el medidor registre una cota, ubicación de tomacorriente, plomo,
  acceso o interferencia, **entonces** deberá quedar vinculada al proyecto y a la
  versión del diseño comparada.
- **Cuando** una variación supere la tolerancia aplicable, **entonces** el sistema
  deberá exigir una modificación del plano o una desviación técnica documentada.
- **Cuando** todas las medidas requeridas estén registradas, **entonces** el
  levantamiento deberá poder ser firmado por el medidor y el cliente.
- **Cuando** el levantamiento firmado se sincronice, **entonces** el proyecto deberá
  pasar al estado de medidas rectificadas y validadas.
- **Cuando** falte una medida obligatoria o una firma, **entonces** el proyecto no
  deberá quedar liberado para producción.

### Requirement: RF-SAL-08 — Puntos críticos

El sistema deberá permitir registrar incompatibilidades estructurales, de acceso,
nivelación, medidas, materiales o diseño que puedan afectar el proyecto.

#### Scenario: Criterios de aceptación

- **Cuando** se registre un punto crítico, **entonces** deberá asociarse al proyecto,
  describirse el riesgo y asignarse un responsable.
- **Cuando** exista un punto crítico pendiente, **entonces** el proyecto deberá
  quedar bloqueado para las acciones afectadas.
- **Cuando** se intente generar una actividad de producción bloqueada, **entonces**
  el sistema deberá impedirla e informar que existe un punto crítico pendiente.
- **Cuando** se registre una solución técnica aprobada por los responsables y el
  cliente, **entonces** el punto crítico deberá pasar a resuelto.
- **Cuando** la solución cambie materiales, mano de obra o alcance, **entonces** el
  sistema deberá actualizar la información económica pendiente de aprobación.

### Requirement: RF-SAL-09 — Estados y notificaciones del proyecto

El sistema deberá conservar la evolución del proyecto desde la oportunidad hasta
la validación técnica.

#### Scenario: Criterios de aceptación

- **Cuando** el proyecto cambie de estado, **entonces** deberá registrarse el estado
  anterior, el nuevo estado, la persona responsable y la fecha UTC.
- **Cuando** una aprobación, bloqueo, rectificación o punto crítico requiera la
  intervención de otra persona, **entonces** el sistema deberá crear una
  notificación pendiente para esa persona.

### Requirement: RF-SAL-10 — Seguimiento comercial y financiamiento

El sistema deberá permitir el seguimiento sistemático de cada oportunidad y
ofrecer al cliente las opciones de financiamiento disponibles.

#### Scenario: Criterios de aceptación

- **Cuando** se registre una interacción comercial (llamada, visita, mensaje o
  reunión), **entonces** deberá quedar asociada al lead o proyecto con fecha,
  responsable y resultado.
- **Cuando** una oportunidad no reciba seguimiento dentro del plazo configurado,
  **entonces** el sistema deberá recordarlo al vendedor responsable.
- **Cuando** el vendedor prepare una propuesta para un cliente elegible,
  **entonces** el sistema deberá mostrar las opciones de financiamiento
  disponibles para ese perfil.
- **Cuando** el cliente elija una opción de financiamiento, **entonces** la
  cotización deberá reflejar el plan de pagos resultante sin alterar el precio
  base aprobado.
- **Cuando** una oportunidad se pierda, **entonces** deberá registrarse el motivo
  para el análisis comercial posterior.

## Requisitos no funcionales

1. Los cálculos monetarios y porcentajes deberán conservar precisión suficiente para
   evitar decisiones distintas por redondeo.
2. Las medidas deberán conservar su unidad y precisión de origen.
3. Las versiones aprobadas de cotizaciones, planos y fichas deberán poder
   identificarse sin sobrescribir versiones anteriores.
4. Las validaciones y mensajes visibles deberán estar en español y utilizar códigos
   de error estables.
5. Cada cambio de estado, aprobación, excepción y rectificación deberá ser
   trazable conforme a la constitución del proyecto.
6. El cálculo de una cotización tendrá un objetivo p95 de 5 segundos y la
   sincronización diferida de campo deberá completarse en un máximo de 24 horas.

## Casos límite

1. Lead duplicado con distinto correo o teléfono.
2. Lead sin nicho definido o con más de un nicho aplicable.
3. Cotización con precio cero, costo negativo o margen indefinido.
4. Cambio de costos mientras el cliente está revisando la propuesta.
5. Excepción de margen aprobada para una versión y enviada con otra.
6. Material sin código, acabado o unidad.
7. Diseño con circuitos LED de 12 V y 24 V en el mismo proyecto.
8. Medidas tomadas en unidades distintas a las del diseño.
9. Levantamiento incompleto sincronizado varias veces.
10. Dos técnicos registran valores diferentes para la misma cota.
11. Variación dentro del límite en una medida y fuera del límite en otra.
12. Punto crítico que afecta solo una zona del proyecto.
13. Punto crítico resuelto que vuelve a aparecer tras un cambio de diseño.
14. Cliente que solicita rectificación después de haber aprobado.
15. Cliente y responsable técnico firman versiones distintas de la ficha.

## Fuera de alcance

1. Emisión de órdenes de compra y control de inventario.
2. Producción de taller, instalación y control de calidad.
3. Registro contable de cobros y facturas.
4. Cálculo de impuestos específico de una jurisdicción.
5. Definición del medio concreto para capturar medidas o fotografías.
6. Diseño de planos o modelado gráfico.

## Criterios de finalización

1. HU-VEN-01 a HU-VEN-03 y HU-DSG-01 a HU-DSG-03 tienen cobertura funcional.
2. Cada nicho, estado, aprobación, bloqueo y excepción está definido.
3. La fórmula de rentabilidad y sus entradas están trazadas.
4. Las tolerancias, firmas, versiones y puntos críticos tienen criterios de
   aceptación verificables.
5. Todos los criterios de aceptación tienen pruebas automatizadas y pruebas de
   regresión para defectos, conforme a la constitución.
6. No existen transiciones a compras o producción que dependan únicamente de una
   pantalla o de una validación visual.

## Decisiones registradas

Las decisiones vigentes se detallan en `docs/decision-log.md`. Resumen:

1. Margen mínimo uniforme del 25 %, configurable por Dirección.
2. El 35 % del documento fuente era un ejemplo, no una regla vigente.
3. Margen calculado sin impuestos; descuentos y costos indirectos imputados se
   incluyen como partidas explícitas.
4. Tolerancia técnica inicial pendiente de confirmación: carpintería ±5 mm y
   pladur/estructura ±15 mm; configurable por material.
5. Conversión de lead: nombre, teléfono o correo, ubicación, nicho, canal y
   vendedor responsable obligatorios.
6. Excepciones de rentabilidad: Director General o SuperAdmin.
7. Reapertura de cotización: solo Dirección con motivo, nueva versión y auditoría.
8. Firman el levantamiento el medidor y el cliente o representante legal.
9. Punto alto bloquea compras/producción afectada; medio, la siguiente etapa de
   la zona; bajo, solo advierte.
10. Medidas y reportes de obra admiten captura offline idempotente.
11. Financiamiento mediante cuotas propias sin interés.
12. Seguimiento: lead nuevo en 48 h; cotización enviada en 5 días laborables.
