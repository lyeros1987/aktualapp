# Registro de decisiones de negocio y arquitectura

**Versión:** 1.0  
**Fecha:** 28 de noviembre de 2026  
**Tarea:** T-001  
**Estado:** Decisiones vigentes para la primera versión

## 1. Decisiones confirmadas por el propietario del negocio

| Tema | Decisión | Requisitos/tareas afectados |
|---|---|---|
| Margen mínimo | 25 % uniforme para todos los nichos, configurable por Dirección. | RF-SAL-04, T-024 |
| Tolerancia de facturas | 2 % máximo por línea entre factura de proveedor y orden de compra. | RF-COM-06, T-042 |
| Plan de cobro | 40 % inicial, 40 % intermedio, 20 % final. Proyectos comerciales pueden usar más hitos si suman 100 %. | RF-CNT-01, T-059 |
| Desbloqueo financiero | Compras y producción requieren el monto inicial 100 % PAGADO; un pago parcial no desbloquea. | RF-CNT-06, T-039, T-064 |
| Bloqueo por contraseña | Por cuenta: tres fallos bajo control, cuarto fallo bloquea 15 minutos. El contador se reinicia con login válido. Desbloqueo administrativo anticipado permitido. | RF-IAM-02, T-011 |
| Firmantes de NDA | Externos (instaladores, carpinteros y subcontratas) e internos con acceso a datos de clientes/proyectos. | RF-IAM-06, T-015 |
| Portal del cliente | Token válido durante 7 días, usos ilimitados hasta expirar y revocable por el emisor. | RF-IAM-08, T-017 |
| Moneda e impuestos | USD como moneda única de v1. Sales tax configurable por jurisdicción (Florida/EE. UU.). Clientes exentos con certificado. | RF-CNT-05, T-063 |
| Financiamiento | Cuotas propias sin interés reflejadas en la cotización y el plan de cobro; sin proveedor externo en v1. | RF-SAL-10, T-033 |

## 2. Decisión técnica inicial pendiente de confirmación

La pregunta sobre tolerancias de medición quedó sin respuesta. Para no bloquear
el trabajo se adopta provisionalmente:

- Carpintería y acabados: **±5 mm**.
- Pladur/shirrock y estructuras: **±15 mm**.
- Tolerancias configurables por material y especialidad.

Esta decisión deberá confirmarse o modificarse antes de T-028. No se considera
una respuesta del propietario.

## 3. Identidad, acceso y auditoría

1. El contador de intentos fallidos se reinicia con autenticación válida y al
   finalizar una ventana de bloqueo.
2. Se permiten hasta tres sesiones activas por usuario; todas son revocables.
3. Recuperación de cuenta: restablecimiento por SuperAdmin; no habrá enlace de
   autoservicio por correo en v1.
4. NDA: vigente mientras dure la relación contractual; revocable por Dirección;
   conservación del documento firmado durante 5 años desde su firma o revocación.
5. Un cliente puede representar varios proyectos; cada invitación se emite para
   un proyecto concreto.
6. Auditoría: conservación mínima de 5 años; sin borrado ordinario.
7. Auditoría, exportaciones y notificaciones no contendrán contraseñas,
   tokens, teléfonos ni correos; se utilizarán identificadores y roles.
8. Roles operativos adicionales iniciales: ayudante, artista, operador de
   máquina de corte y supervisor de obra, cada uno con permisos explícitos.
9. Disponibilidad objetivo de v1: 99 % mensual; respuesta p95 máxima de 2 s;
   copias nocturnas con RPO de 24 h y RTO de 4 h.

## 4. Ventas, cotización e ingeniería

1. Conversión lead → proyecto: nombre completo, teléfono o correo, ubicación,
   nicho, canal y vendedor responsable obligatorios.
2. Margen calculado sin impuestos; descuentos de venta reducen el precio base;
   costos indirectos imputados se incluyen como partida explícita.
3. Excepciones de rentabilidad y reapertura de cotizaciones congeladas: solo
   Director General o SuperAdmin, con motivo, nueva versión y auditoría.
4. El levantamiento lo firman el medidor y el cliente o su representante legal.
5. Punto crítico alto: bloquea compras y producción de los elementos afectados;
   medio: bloquea la siguiente etapa de la zona afectada; bajo: advierte sin
   bloquear.
6. Medidas y reportes de obra admiten captura sin conexión con cola local e
   identidad de operación idempotente.
7. Objetivos técnicos: cálculo de cotización p95 ≤ 5 s; sincronización de campo
   diferida ≤ 24 h.
8. Seguimiento comercial: lead nuevo en 48 h; cotización enviada en 5 días
   laborables.

## 5. Compras, inventario y logística

1. El libro de movimientos del sistema es la fuente oficial de existencias;
   los ajustes requieren motivo, movimiento y auditoría, nunca edición directa.
2. Se permiten reservas parciales; no expiran automáticamente en v1.
3. Estados de orden de compra: borrador, emitida, parcialmente recibida,
   recibida, facturada, cerrada y cancelada.
4. Comprobante de proveedor: número, fecha, PDF, total e ítems; retención de
   comprobantes durante 7 años.
5. Presupuesto congelado y costo real incluyen materiales, mano de obra,
   subcontratas y transporte imputado al proyecto.
6. Sobrecostos y adendums los aprueba Dirección General; si cambian el contrato
   requieren aceptación del cliente.
7. Subcontratas exigen ficha de conformidad y fotografías del trabajo; planos
   técnicos cuando la orden lo requiera.
8. Devoluciones, daños y sobrantes generan movimientos de stock y costos de
   ajuste relacionados, sin sobrescribir los originales.
9. Entregas: ventana objetivo de 2 h, aviso un día antes y al salir; dirección
   exacta y datos de acceso solo para personal autorizado.
10. Notificaciones operativas en ≤ 5 min desde el evento; inventario y costos
    se actualizan en la misma transacción de negocio.

## 6. Producción, obra y calidad

1. El Project Manager aprueba Frame, Forrado y Finishero; Dirección puede
   sustituirlo con registro del motivo.
2. Evidencias: Frame requiere fotografía de estructura con nivel/plomo visible;
   Forrado requiere fotografía de fijación; Finishero requiere acabado y área
   limpia.
3. Frentes paralelos permitidos; cada zona conserva su propia secuencia.
4. Orden de taller obligatoria: proyecto, versión de BOM, plano, despiece con
   dimensiones, voltaje LED cuando aplique, responsable y fecha prevista.
5. Tarea vencida: aviso al PM a las 24 h y a Dirección a las 72 h.
6. Reapertura de inspección: solo Project Manager con motivo; obliga a nueva
   inspección.
7. Reporte diario: mínimo dos fotografías (plano general limpio y detalle),
   JPG/PNG/HEIC, máximo 20 MB por archivo.
8. Corrección de horas aprobadas: ajuste explícito aprobado por PM, sin
   sobrescribir el reporte original.
9. Incumplimiento de política: registro y notificación a Dirección; v1 no aplica
   sanciones automáticas.
10. Disponibilidad objetivo 99 %; sincronización de campo diferida ≤ 24 h.

## 7. Cobros y cierre financiero

1. RF-CNT-01 a RF-CNT-03 implementan RN-CNT-01; RF-CNT-06 implementa
   RN-CNT-02.
2. Excepción al bloqueo de anticipo: solo Director General, con motivo, vigencia
   máxima de 72 h y auditoría.
3. Sobrepago: saldo a favor del cliente, aplicable al siguiente hito o devuelto
   mediante operación manual registrada. Devoluciones y contracargos generan
   movimientos relacionados.
4. Alerta contable si el margen real queda 5 puntos porcentuales por debajo del
   estimado.
5. Margen real v1: ingresos cobrados menos facturas de proveedores, subcontratas,
   mano de obra real y transporte imputado; impuestos y gastos generales no
   imputados quedan fuera del cálculo.
6. Modificar plan aprobado o reabrir cierre: Director General y Contador, con
   motivo y auditoría.
7. Comprobantes, pagos y cierres se conservan 7 años.
8. Disponibilidad financiera objetivo 99,5 %; conciliación por proyecto ≤ 10 s.

## 8. Administración, indicadores y presencia

1. KPIs iniciales: margen por proyecto, tareas a tiempo, reprocesos por
   proyecto, días sin seguimiento comercial y días medios de cobro.
2. Nómina v1: preparación y reporte de horas/importes para gestor externo; el
   cálculo fiscal completo queda fuera de alcance.
3. Formas de pago registrables: salario mensual, por hora y por orden de trabajo;
   internos por hora por defecto.
4. Dueño de datos maestros: SuperAdmin; revisión de duplicados trimestral.
5. Consultas: primera respuesta ≤ 24 h laborables; escalado tras 72 h sin
   respuesta.
6. Garantía estándar: 12 meses de mano de obra, configurable por proyecto y
   elemento.
7. Presencia digital: portafolio público servido por el propio sistema.
8. Una sola organización en v1; multiorganización queda fuera de alcance.
9. Objetivo inicial: 25 usuarios concurrentes, respuesta p95 ≤ 2 s.
10. KPIs y periodos de nómina se conservan 5 años.

## 9. Firma electrónica

En v1 se utiliza firma electrónica con evidencia de identidad, consentimiento,
versión del documento, fecha UTC, IP y token/sesión asociada. La revisión de su
validez jurídica específica se realizará con asesoría legal antes de producción;
no se afirma equivalencia automática con firma digital certificada.

## 10. Cambios de decisión

Toda modificación de estas reglas requiere actualizar primero la spec afectada,
este registro y las pruebas correspondientes, conforme a la constitución.
