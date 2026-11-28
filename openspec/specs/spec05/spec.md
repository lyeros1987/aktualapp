# SPEC05 — Contabilidad, cobros por hitos y cierre financiero

## Purpose

Proteger el flujo de caja mediante planes de cobro por hitos, registro de pagos
sin duplicados, bloqueo financiero del avance y conciliación del margen real al
cierre de cada proyecto.

## Contexto y objetivo

El sistema debe proteger el flujo de caja del negocio mediante planes de cobro
estructurados, registro transparente de pagos y conciliación entre ingresos y
egresos reales. Debe impedir que compras o producción avancen sin el anticipo
requerido y debe permitir conocer la rentabilidad real al cerrar una obra.

El objetivo es evitar cobros duplicados, saldos incorrectos, producción sin
respaldo financiero y cierres con obligaciones pendientes.

## Usuarios

| Usuario | Necesidad principal |
|---|---|
| Contador / Financiero | Configurar hitos, registrar cobros y conciliar resultados. |
| Project Manager | Consultar condiciones financieras y bloqueos de avance. |
| Director General | Revisar excepciones, márgenes y cierre de obra. |
| Cliente Final | Consultar obligaciones y realizar pagos o aprobaciones. |
| Vendedor / Comercial | Consultar el estado financiero que afecta al contrato. |

## Historias de usuario

### HU-CNT-01 — Plan de cobro por hitos

Como contador o Project Manager quiero dividir el contrato en hitos de cobro, para
respaldar financieramente cada etapa de la obra.

### HU-CNT-01.1 — Bloqueo por anticipo no pagado

Como responsable del negocio quiero impedir compras y producción cuando el monto
inicial no esté pagado, para proteger el flujo de caja.

### HU-CNT-02 — Cobros, facturación e idempotencia

Como contador quiero registrar pagos parciales o totales y evitar duplicados, para
mantener un saldo confiable.

### HU-CNT-03 — Conciliación y cierre

Como Director General o contador quiero comparar ingresos cobrados con egresos
imputados y cerrar la obra, para conocer la rentabilidad real.

## Requirements

### Requirement: RF-CNT-01 — Plan de cobro

El sistema deberá permitir configurar el plan de cobro de un contrato.

#### Scenario: Criterios de aceptación

- **Cuando** se cree un plan de cobro, **entonces** deberá incluir monto inicial,
  monto intermedio y monto final, salvo que el tipo de proyecto permita otra
  subdivisión.
- **Cuando** se utilicen porcentajes o montos parciales, **entonces** la suma deberá
  equivaler exactamente al cien por ciento del contrato.
- **Cuando** el proyecto sea comercial y requiera más de tres cobros, **entonces**
  deberá poder definirse un número de hitos asociado a entregables concretos.
- **Cuando** un plan no complete el total contratado, **entonces** el sistema deberá
  impedir su aprobación.
- **Cuando** un plan aprobado cambie, **entonces** deberá conservar la versión
  anterior y la autorización del cambio.

### Requirement: RF-CNT-02 — Emisión de hito y factura

El sistema deberá permitir emitir la obligación de cobro correspondiente a cada
hito.

#### Scenario: Criterios de aceptación

- **Cuando** un hito esté listo para emitir, **entonces** deberá conservar el
  proyecto, importe, porcentaje, fecha prevista y entregable relacionado.
- **Cuando** se emita un hito, **entonces** deberá pasar al estado de cobro emitido.
- **Cuando** falte el plan aprobado o el importe calculado, **entonces** el sistema
  deberá impedir la emisión.
- **Cuando** se genere un comprobante, **entonces** deberá asociarse al hito y al
  contrato correspondiente.

### Requirement: RF-CNT-03 — Registro de pagos parciales y totales

El sistema deberá registrar pagos y mantener el saldo pendiente del contrato.

#### Scenario: Criterios de aceptación

- **Cuando** se registre un pago de un hito emitido, **entonces** el sistema deberá
  actualizar el monto pagado y el saldo pendiente.
- **Cuando** el pago cubra completamente el hito, **entonces** el hito deberá pasar a
  estado pagado.
- **Cuando** el pago cubra solo una parte, **entonces** el hito deberá pasar a
  estado parcialmente pagado.
- **Cuando** el importe recibido supere el saldo pendiente, **entonces** el sistema
  deberá impedir o identificar el sobrepago según la política vigente.
- **Cuando** el pago sea rechazado, fallido o revertido, **entonces** el saldo no
  deberá permanecer como cobrado.

### Requirement: RF-CNT-04 — Idempotencia de cobros

El sistema deberá evitar que un mismo cobro se registre dos veces como consecuencia
de reintentos o duplicación de solicitudes.

#### Scenario: Criterios de aceptación

- **Cuando** se reciba un cobro con una clave de idempotencia ya procesada y los
  datos sean iguales, **entonces** el sistema deberá devolver el resultado original
  sin crear un nuevo pago.
- **Cuando** se reciba una clave ya utilizada con datos diferentes, **entonces** el
  sistema deberá rechazar la operación y registrar la inconsistencia.
- **Cuando** un cobro no incluya la información necesaria para identificarlo,
  **entonces** el sistema deberá impedir su registro automático.
- **Cuando** un cobro esté pendiente de confirmación, **entonces** no deberá
  considerarse pagado hasta que exista confirmación válida.

### Requirement: RF-CNT-05 — Cálculo de impuestos y descuentos

El sistema deberá calcular subtotales, descuentos e impuestos aplicables sin
mezclarlos con el importe base del contrato.

#### Scenario: Criterios de aceptación

- **Cuando** se emita un comprobante, **entonces** el sistema deberá mostrar base,
  descuentos, impuestos, total y saldo de forma separada.
- **Cuando** cambie la regla fiscal aplicable, **entonces** los comprobantes nuevos
  deberán utilizar la regla vigente sin alterar los comprobantes históricos.
- **Cuando** falte la información fiscal obligatoria, **entonces** el sistema deberá
  impedir la emisión del comprobante.

### Requirement: RF-CNT-06 — Bloqueo por anticipo

El sistema deberá impedir el paso a compras y producción cuando el monto inicial no
esté verificado como pagado.

#### Scenario: Criterios de aceptación

- **Cuando** el monto inicial no esté en estado pagado, **entonces** el sistema
  deberá bloquear la autorización de compras y fabricación.
- **Cuando** el monto inicial esté parcialmente pagado, **entonces** el sistema
  deberá mantener el bloqueo salvo que exista una política explícita de excepción.
- **Cuando** el monto inicial pase a pagado, **entonces** el proyecto deberá poder
  continuar hacia las etapas permitidas.
- **Cuando** un pago inicialmente válido sea revertido, **entonces** el bloqueo
  deberá restablecerse para las operaciones posteriores.
- **Cuando** una persona intente avanzar durante el bloqueo, **entonces** el sistema
  deberá mostrar un mensaje en español con el código de regla correspondiente.

### Requirement: RF-CNT-07 — Conciliación de margen real

El sistema deberá calcular el margen real de un proyecto a partir de ingresos
cobrados y egresos imputados.

#### Scenario: Criterios de aceptación

- **Cuando** se solicite una liquidación, **entonces** el sistema deberá calcular:

  `Resultado real = Ingresos cobrados - (Compras facturadas + Subcontratas + Mano de obra real)`

- **Cuando** se calcule el resultado real, **entonces** deberá poder compararse con
  la cotización rectificada aprobada.
- **Cuando** la desviación entre margen real y margen estimado supere el umbral
  permitido, **entonces** el sistema deberá generar una alerta contable.
- **Cuando** el proyecto no tenga costos o ingresos necesarios para el cálculo,
  **entonces** la liquidación deberá quedar incompleta y explicar los faltantes.

### Requirement: RF-CNT-08 — Cierre financiero

El sistema deberá controlar las condiciones necesarias para cerrar formalmente una
obra.

#### Scenario: Criterios de aceptación

- **Cuando** la instalación esté finalizada y los datos financieros estén completos,
  **entonces** el Director General o contador deberá poder solicitar el cierre.
- **Cuando** el monto final no esté cobrado, **entonces** el proyecto deberá
  permanecer en estado pendiente de finiquito financiero.
- **Cuando** existan facturas, pagos o conciliaciones pendientes, **entonces** el
  sistema deberá impedir el cierre definitivo.
- **Cuando** se cierre el proyecto, **entonces** deberá conservarse el margen real,
  los ingresos, los egresos, las alertas y las aprobaciones del cierre.

## Requisitos no funcionales

1. Los importes monetarios, porcentajes, impuestos y saldos deberán conservar
   precisión suficiente para que los totales sean reproducibles.
2. Las operaciones que actualicen pagos, saldos y estados de hitos deberán conservar
   consistencia ante reintentos o interrupciones.
3. Los pagos, facturas, cambios de plan, alertas y cierres deberán ser auditables y
   no deberán sobrescribir la historia financiera.
4. Cada saldo deberá poder explicarse mediante sus cobros, devoluciones, ajustes y
   egresos asociados.
5. Los mensajes de bloqueo, duplicidad, saldo y cierre deberán estar en español y
   utilizar códigos estables.
6. La información financiera deberá quedar restringida a los roles autorizados.
7. La disponibilidad financiera objetivo será 99,5 %, la conciliación por proyecto
   durará como máximo 10 segundos y los documentos fiscales se conservarán 7 años.

## Casos límite

1. Los porcentajes de los hitos suman cien por ciento antes y después del redondeo
   monetario.
2. Un plan contiene un hito de importe cero.
3. El cliente realiza un pago parcial del monto inicial.
4. Un pago llega dos veces con claves distintas.
5. Una misma clave de idempotencia se utiliza con datos diferentes.
6. Un pago queda pendiente y después es rechazado.
7. Un pago confirmado se revierte después de liberar compras.
8. El cliente paga de más o solicita una devolución.
9. Un hito se factura con una tasa fiscal distinta a la vigente.
10. El contrato cambia de moneda o jurisdicción fiscal.
11. Una factura de proveedor se imputa después de solicitar la liquidación.
12. El margen real es negativo o no puede calcularse.
13. El margen estimado cambia después de iniciar la obra.
14. El monto final se cobra después de que el cierre quedó pendiente.
15. Una obra cerrada recibe una factura o devolución posterior.
16. Dos personas intentan cerrar el mismo proyecto simultáneamente.
17. Un pago se confirma mientras otra operación intenta liberar producción.

## Fuera de alcance

1. Declaraciones fiscales ante organismos externos.
2. Contabilidad general de la empresa fuera de cada proyecto.
3. Administración de cuentas bancarias.
4. Negociación contractual con clientes.
5. Cálculo de costos de materiales, subcontratas y mano de obra, definido en los
   módulos operativos correspondientes.
6. Definición del proveedor concreto de pagos o facturación electrónica.

## Criterios de finalización

1. HU-CNT-01, HU-CNT-01.1, HU-CNT-02 y HU-CNT-03 tienen requisitos trazables.
2. Los planes de cobro, estados de pago, saldos, bloqueos y cierres están definidos.
3. Los pagos duplicados, parciales, revertidos y pendientes tienen criterios
   verificables.
4. El cálculo de margen real y sus componentes está trazado a los registros de
   ingresos y egresos.
5. Todos los criterios de aceptación tienen pruebas automatizadas y de regresión
   conforme a la constitución del proyecto.
6. Ninguna operación financiera sensible puede sobrescribir su historial.

## Decisiones registradas

Las decisiones vigentes se detallan en `docs/decision-log.md`. Resumen:

1. RF-CNT-01 a RF-CNT-03 implementan RN-CNT-01; RF-CNT-06 implementa RN-CNT-02.
2. Compras y producción requieren el anticipo inicial 100 % PAGADO.
3. Excepción al bloqueo: solo Dirección General, con motivo, auditoría y máximo
   72 horas de vigencia.
4. Moneda única USD en v1; no se aplican tipos de cambio.
5. Jurisdicción inicial Florida/EE. UU.; sales tax configurable y exenciones con
   certificado.
6. Sobrepago: saldo a favor; devoluciones y contracargos mediante movimientos
   relacionados, sin sobrescribir.
7. Alerta al quedar el margen real 5 puntos por debajo del estimado.
8. Margen real: cobros menos facturas, subcontratas, mano de obra y transporte;
   impuestos y gastos generales no imputados quedan fuera en v1.
9. Planes y cierres solo los modifican Dirección General y Contador con motivo y
   auditoría.
10. Comprobantes, pagos y evidencias de cierre se conservan 7 años.
