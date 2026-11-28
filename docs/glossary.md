# Glosario de dominio

**Versión:** 1.0  
**Tarea:** T-002  
**Ámbito:** SPEC01–SPEC06 y plan técnico v1.1

Los identificadores técnicos se escriben en inglés y los textos visibles para
usuarios en español. Este documento es la única fuente para nombres de estados,
roles, nichos, unidades y códigos de error.

## 1. Nichos de proyecto

| Identificador | Nombre visible |
|---|---|
| `CUSTOM_CARPENTRY` | Carpintería a medida |
| `NEW_HOME` | Casa nueva / construcción |
| `LUXURY_RENOVATION` | Renovación integral de lujo |
| `COMMERCIAL` | Comercial: fachadas, herrería o césped artificial |

## 2. Roles base

| Identificador | Nombre visible | Responsabilidad principal |
|---|---|---|
| `SUPER_ADMIN` | SuperAdmin / Director General | Administración global y excepciones. |
| `PROJECT_MANAGER` | Project Manager | Cronograma, tareas, etapas y puntos críticos. |
| `SALESPERSON` | Vendedor / Comercial | Leads, propuestas, seguimiento y contratos. |
| `DESIGNER` | Diseñador Técnico | Requerimientos, materiales, diseño y medidas. |
| `BUYER` | Comprador / Logístico | Materiales, compras, facturas y despachos. |
| `CARPENTER` | Carpintero / Fabricante | Fabricación y avance de taller. |
| `INSTALLER` | Instalador / Delivery | Instalación, entrega y reportes de campo. |
| `DRYWALL_SPECIALIST` | Especialista Pladurero / Shirrockero | Frame, Forrado y Finishero. |
| `ACCOUNTANT` | Contador / Financiero | Cobros, comprobantes y conciliación. |
| `CLIENT` | Cliente Final | Revisión y aprobación de sus proyectos. |

## 3. Roles operativos adicionales

| Identificador | Nombre visible |
|---|---|
| `HELPER` | Ayudante |
| `ARTIST` | Artista |
| `MACHINE_OPERATOR` | Operador de máquina de corte |
| `SITE_SUPERVISOR` | Supervisor de obra |
| `QUALITY_INSPECTOR` | Inspector de calidad |
| `MEASUREMENT_TECHNICIAN` | Medidor de campo |
| `SUBCONTRACTOR` | Subcontratista externo |
| `DELIVERY_DRIVER` | Responsable de transporte |

Los roles adicionales no alteran los diez roles base y requieren permisos,
responsabilidades y ámbito explícitos antes de asignarse.

## 4. Ciclo documental

| Identificador | Nombre visible | Significado |
|---|---|---|
| `DRAFT` | Borrador | Editable, todavía no confirmado. |
| `CONFIRMED` | Confirmado | Versión fijada para procesos posteriores. |
| `CANCELLED` | Cancelado | Anulado sin borrar su historia. |
| `SUPERSEDED` | Sustituido | Reemplazado por una versión posterior. |

## 5. Estados generales del proyecto

| Identificador | Nombre visible |
|---|---|
| `LEAD_CAPTURED` | Captado |
| `COMMERCIAL_EVALUATION` | En evaluación comercial |
| `QUOTED` | Cotizado |
| `CLIENT_APPROVED` | Aprobado por cliente |
| `IN_DESIGN` | En diseño |
| `PENDING_MEASUREMENTS` | Pendiente de rectificación |
| `BLOCKED_BY_CRITICAL_POINT` | Bloqueado por punto crítico |
| `MEASUREMENTS_VALIDATED` | Medidas validadas |
| `PENDING_ADVANCE_PAYMENT` | Pendiente de anticipo |
| `APPROVED_FOR_PRODUCTION` | Aprobado para compras y producción |
| `IN_EXECUTION` | En ejecución |
| `PENDING_QUALITY_OR_DELIVERY` | Pendiente de calidad o entrega |
| `PENDING_FINANCIAL_CLOSING` | Pendiente de finiquito financiero |
| `CLOSED` | Cerrado |
| `CANCELLED` | Cancelado |

El estado general es una proyección: no reemplaza los estados propios de cada
documento comercial, de compra, producción, calidad o pago.

## 6. Estados de negocio por documento

### Cotizaciones y diseño

| Identificador | Nombre visible |
|---|---|
| `DRAFT` | Borrador |
| `IN_REVIEW` | En revisión |
| `BLOCKED_BY_MARGIN` | Bloqueada por margen |
| `EXCEPTION_PENDING` | Excepción pendiente |
| `EXCEPTION_APPROVED` | Excepción aprobada |
| `SENT_TO_CLIENT` | Enviada al cliente |
| `RECTIFICATION_REQUESTED` | Rectificación solicitada |
| `FROZEN` | Congelada por aprobación |

### Medidas y puntos críticos

| Identificador | Nombre visible |
|---|---|
| `PENDING` | Pendiente |
| `MEASURED` | Medido |
| `RECTIFIED` | Rectificado |
| `VALIDATED` | Validado |
| `OPEN` | Abierto |
| `RESOLVED` | Resuelto |
| `REOPENED` | Reabierto |

Severidad de punto crítico: `HIGH` (alto), `MEDIUM` (medio), `LOW` (bajo).

### Compras y subcontratas

| Identificador | Nombre visible |
|---|---|
| `DRAFT` | Borrador |
| `ISSUED` | Emitida |
| `PARTIALLY_RECEIVED` | Parcialmente recibida |
| `RECEIVED` | Recibida |
| `BILLED` | Facturada |
| `CLOSED` | Cerrada |
| `CANCELLED` | Cancelada |
| `UNAUTHORIZED` | No autorizada |
| `UNDER_REVIEW` | En revisión |

### Inventario y reservas

| Identificador | Nombre visible |
|---|---|
| `PARTIALLY_RESERVED` | Parcialmente reservada |
| `RESERVED` | Reservada |
| `PARTIALLY_CONSUMED` | Parcialmente consumida |
| `CONSUMED` | Consumida |
| `DELIVERED` | Entregada |
| `CANCELLED` | Cancelada |

### Producción y calidad

| Identificador | Nombre visible |
|---|---|
| `NOT_STARTED` | No iniciada |
| `IN_PROGRESS` | En proceso |
| `PENDING_APPROVAL` | Pendiente de aprobación |
| `PENDING_INSPECTION` | Pendiente de inspección |
| `APPROVED` | Aprobada |
| `REWORK_REQUIRED` | Reproceso requerido |
| `READY_FOR_DISPATCH` | Lista para despacho |
| `COMPLETED` | Completada |
| `OVERDUE` | Vencida |

Etapas de pladur/shirrock: `FRAME` (estructura), `BOARDING` (forrado con
planchas) y `FINISHING` (acabado/Finishero).

### Logística

| Identificador | Nombre visible |
|---|---|
| `PREPARING` | En preparación |
| `READY_FOR_DISPATCH` | Lista para salida |
| `IN_TRANSIT` | En tránsito a sitio |
| `RECEIVED` | Recibida |
| `PARTIALLY_RECEIVED` | Parcialmente recibida |
| `REJECTED` | Rechazada |

### Hitos, cobros y cierre

| Identificador | Nombre visible |
|---|---|
| `PLANNED` | Planificado |
| `ISSUED` | Emitido |
| `PARTIALLY_PAID` | Parcialmente pagado |
| `PAID` | Pagado |
| `PENDING_CONFIRMATION` | Pendiente de confirmación |
| `REVERSED` | Revertido |
| `OVERPAID` | Sobrepagado |
| `RECONCILED` | Conciliado |
| `PENDING_SETTLEMENT` | Pendiente de finiquito financiero |
| `CLOSED` | Cerrado |

### Consultas, presupuestos y garantías

| Identificador | Nombre visible |
|---|---|
| `OPEN` | Abierta |
| `IN_PROGRESS` | En curso |
| `ESCALATED` | Escalada |
| `RESOLVED` | Resuelta |
| `CLOSED` | Cerrada |
| `ACTIVE` | Activa |
| `EXPIRED` | Vencida |
| `EXHAUSTED` | Agotada |

## 7. Unidades, moneda y valores

| Tema | Convención |
|---|---|
| Moneda v1 | `USD`; importes decimales con dos posiciones. |
| Longitudes de diseño | Milímetro (`mm`) como unidad base; metros (`m`) para presentación. |
| Tolerancia carpintería | ±5 mm (decisión técnica inicial). |
| Tolerancia pladur/estructura | ±15 mm (decisión técnica inicial). |
| Tiempo de trabajo | Horas decimales (`h`). |
| Cantidades de materiales | Unidad explícita (`unit`, `m`, `m2`, `kg`, `box`, etc.). |
| Voltaje LED | Solo `12V` o `24V` en v1. |
| Fechas de auditoría | Instante UTC con zona horaria explícita. |
| Fechas locales de obra | Fecha y zona horaria del proyecto, nunca hora implícita del dispositivo. |
| Porcentajes | Decimal exacto; 25 % se expresa como `0.25` en cálculos internos. |

## 8. Códigos de error estables

Formato técnico: `ERR-<DOMINIO>-<NNN>`. El código es estable y no cambia con el
texto. El mensaje visible se escribe en español.

| Código | Situación |
|---|---|
| `ERR-IAM-001` | Credenciales inválidas. |
| `ERR-IAM-002` | Cuenta bloqueada temporalmente. |
| `ERR-IAM-003` | Sesión expirada, cerrada o revocada. |
| `ERR-IAM-004` | Operación no autorizada para el rol/proyecto. |
| `ERR-IAM-005` | Acuerdo de confidencialidad pendiente. |
| `ERR-IAM-006` | Invitación/token inválido, expirado o revocado. |
| `ERR-IAM-007` | Versión de NDA no vigente. |
| `ERR-SAL-001` | Margen inferior al mínimo permitido. |
| `ERR-SAL-002` | Faltan medidas o firmas obligatorias. |
| `ERR-SAL-003` | Punto crítico pendiente que bloquea el avance. |
| `ERR-SAL-004` | Documento congelado o versión no editable. |
| `ERR-SAL-005` | Tolerancia de medición superada. |
| `ERR-COM-001` | Solicitud de materiales no autorizada. |
| `ERR-COM-002` | Existencia insuficiente para la reserva. |
| `ERR-COM-003` | Factura sin orden aprobada. |
| `ERR-COM-004` | Diferencia de factura superior al 2 % por línea. |
| `ERR-COM-005` | Comprobante duplicado o incompleto. |
| `ERR-PRD-001` | Etapa anterior no aprobada. |
| `ERR-PRD-002` | Voltaje LED distinto de la especificación. |
| `ERR-CAL-001` | Checklist de calidad incompleto o rechazado. |
| `ERR-CAL-002` | Evidencias obligatorias ausentes. |
| `ERR-CNT-001` | Anticipo inicial no pagado completamente. |
| `ERR-CNT-002` | Clave de idempotencia reutilizada con datos distintos. |
| `ERR-CNT-003` | Plan de cobro que no suma 100 %. |
| `ERR-CNT-004` | Cierre con saldos o conciliaciones pendientes. |
| `ERR-ADM-001` | Dato maestro duplicado o desactivado. |
| `ERR-ADM-002` | Presupuesto agotado sin ampliación aprobada. |
| `ERR-ADM-003` | Conflicto de edición concurrente. |

## 9. Términos funcionales

| Término | Definición |
|---|---|
| Lead | Oportunidad comercial previa a un proyecto. |
| BOM | Lista estructurada de materiales y operaciones de un diseño. |
| Rectificación | Contraste del diseño con las condiciones reales del sitio. |
| Punto crítico | Riesgo técnico que bloquea o condiciona el avance. |
| CostEvent | Movimiento de costo imputado a un proyecto. |
| Outbox | Registro transaccional de eventos pendientes de publicación. |
| Evidencia | Fotografía, plano, PDF, firma o comprobante vinculado a una operación. |
| Adendum | Cambio de alcance/costo aprobado por las partes. |
| Finiquito | Cierre financiero y operativo del proyecto. |
| Frame | Primera etapa: estructura de pladur/shirrock. |
| Forrado | Segunda etapa: instalación de planchas. |
| Finishero | Tercera etapa: acabado final. |
| Anticipo | Monto inicial del plan de cobro. |
| Idempotencia | Repetición segura de una operación sin duplicar su efecto. |
| RPO | Pérdida máxima de datos admitida: 24 h en v1. |
| RTO | Tiempo objetivo de recuperación: 4 h en v1. |
