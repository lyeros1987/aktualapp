# Plan técnico y de implementación

**Estado:** Propuesto  
**Versión:** 1.1  
**Idioma del documento:** Español  
**Especificaciones cubiertas:** SPEC01, SPEC02, SPEC03, SPEC04, SPEC05 y SPEC06  
**Requisitos funcionales cubiertos:** 59

## 1. Propósito

Este plan convierte las cinco especificaciones del proyecto en una referencia
técnica y operativa para construir un sistema integral de gestión de proyectos de
carpintería de alto nivel, renovación residencial de lujo y obras comerciales de
gran escala.

El eje del sistema será el **proyecto**. Toda cotización, especificación técnica,
medición, compra, factura, subcontrata, tarea, inspección, cobro y evidencia
deberá poder relacionarse con un proyecto y con la versión del documento que le
dio origen.

Este documento define:

1. La estructura de módulos.
2. Las entidades principales y sus relaciones.
3. La estrategia para evitar inconsistencias.
4. Las decisiones técnicas y sus alternativas descartadas.
5. Los flujos de negocio y sus puntos de bloqueo.
6. La estrategia de pruebas.
7. La secuencia de construcción y los criterios de preparación y finalización.

No constituye autorización para implementar funcionalidades fuera de las cinco
especificaciones ni sustituye sus criterios de aceptación.

## 2. Fuentes y restricciones

### 2.1 Fuentes utilizadas

- `docs/constitution.md`, constitución vigente del proyecto.
- `openspec/AGENTS.MD`, metodología de trabajo SDD para agentes.
- `openspec/specs/spec01/spec.md` a `openspec/specs/spec06/spec.md`.
- `C:\Users\LYS\Downloads\reglas del nogocio-1.pdf`.
- ERPNext, repositorio de referencia:
  `https://github.com/frappe/erpnext.git`.
- Snapshot consultado: rama `develop`, commit `917f6d8`, 27 de noviembre de
  2026.

### 2.2 Restricciones constitucionales

1. Se mantendrá un monolito modular y una base de datos relacional.
2. La especificación será el contrato previo y posterior al código.
3. Las reglas de negocio vivirán en el dominio y en los casos de uso, nunca
   únicamente en la interfaz.
4. Los detalles de persistencia, HTTP, proveedores y UI serán adaptadores.
5. Las transiciones críticas se bloquearán con invariantes de dominio.
6. Cada criterio de aceptación tendrá pruebas automatizadas.
7. Las pruebas deberán ser deterministas, aisladas y ejecutables en limpio.
8. Los datos deberán ser persistentes, migrables y consistentes.
9. Las operaciones sensibles serán auditables e inmutables.
10. Los identificadores técnicos estarán en inglés y los mensajes visibles en
    español.

### 2.3 Uso de ERPNext como referencia

ERPNext se utilizará únicamente como referencia conceptual y técnica. Su
repositorio declara licencia GPLv3; por tanto, no se copiarán clases, código,
plantillas ni fragmentos protegidos en este proyecto. Se reutilizarán patrones
de modelado y razonamientos arquitectónicos, no su implementación.

## 3. Qué enseña ERPNext y qué se aprovechará

### 3.1 Modularización por dominio

ERPNext separa áreas como Projects, Selling, Buying, Stock, Manufacturing,
Subcontracting, Quality Management y Accounts. Cada área contiene documentos,
validaciones, reportes y pruebas cercanos a su responsabilidad.

**Aplicación al proyecto:** se mantendrán módulos de negocio separados, con un
núcleo compartido pequeño. Las dependencias deberán avanzar desde módulos
generales hacia casos de uso específicos, evitando que compras conozca detalles
internos de producción o que la interfaz contenga reglas financieras.

### 3.2 Documento con metadatos, enlaces y tablas hijas

Los documentos de ERPNext describen campos, enlaces a otros documentos y
colecciones de líneas. Por ejemplo, Project enlaza con Customer, Company,
Sales Order y usuarios del proyecto; BOM contiene materiales y operaciones;
Purchase Order contiene líneas relacionadas con solicitudes previas.

**Aplicación al proyecto:** las entidades tendrán relaciones explícitas y
tipadas. Se evitarán grandes documentos JSON sin estructura para información que
necesite integridad referencial, búsquedas, auditoría o cálculos.

### 3.3 Dos dimensiones de estado

ERPNext combina el ciclo documental (`Draft`, `Submitted`, `Cancelled`) con
estados de negocio como `To Receive`, `Completed`, `On Hold` o `Partly Paid`.
Esto permite distinguir una corrección administrativa de un avance operativo.

**Aplicación al proyecto:** cada documento importante tendrá:

- Un estado de ciclo de vida: borrador, confirmado, cancelado o sustituido.
- Un estado de negocio: por ejemplo, pendiente de medida, bloqueado, en
  producción o listo para entrega.

No se usará un único campo de texto para representar todos los significados.

### 3.4 Validación contra documentos anteriores

En Purchase Order, Purchase Invoice, Subcontracting Order y otros documentos,
ERPNext compara referencias anteriores, proyecto, proveedor, cantidades, unidades
y precios antes de permitir el envío. La relación no es solo informativa: es una
restricción de consistencia.

**Aplicación al proyecto:** una factura deberá derivar de una orden válida; una
orden deberá derivar de una solicitud autorizada; una producción deberá derivar
de una especificación rectificada y un BOM aprobado.

### 3.5 Actualización de documentos relacionados

El patrón `status_updater` mantiene cantidades recibidas, facturadas, entregadas
o pendientes a partir de documentos enlazados. También impide operar sobre líneas
cerradas o superar las cantidades permitidas.

**Aplicación al proyecto:** los documentos conservarán referencias a la línea
origen y la línea destino. Los totales derivados se recalcularán desde esas
relaciones, no mediante ediciones manuales aisladas.

### 3.6 Proyecto como dimensión de costos

El módulo de Projects agrega tiempos, compras, materiales y facturación por
proyecto. El código de Project Costing declara que sus importes se calculan
desde documentos contabilizados cuando se consulta la vista, en lugar de confiar
únicamente en totales almacenados en Project.

**Aplicación al proyecto:** el panel financiero será una proyección calculable a
partir de eventos y documentos fuente. Los totales almacenados serán cachés
reconstruibles, nunca la única fuente de verdad.

### 3.7 Reservas de inventario

Stock Reservation Entry relaciona material, almacén, documento origen, proyecto,
cantidad reservada, cantidad utilizada y estado. La cancelación libera la
reserva y actualiza el saldo disponible. El sistema distingue reservas parciales,
completas, entregadas y canceladas.

**Aplicación al proyecto:** las reservas serán entidades propias con estados
explícitos y referencias al proyecto, solicitud y orden que las originan. La
reserva se realizará dentro de una operación transaccional para evitar
comprometer dos veces la misma existencia.

### 3.8 Libros de movimientos

El stock ledger conserva entradas ordenadas por fecha y hora de contabilización,
maneja cancelaciones, periodos congelados, valores futuros y reprocesos de
valoración. Los movimientos no se corrigen silenciosamente sobrescribiendo el
pasado.

**Aplicación al proyecto:** inventario, costos y auditoría utilizarán registros
append-only o correcciones explícitas. Una devolución, anulación o ajuste será
un nuevo movimiento relacionado con el anterior.

### 3.9 BOM, órdenes de trabajo y calidad

BOM mantiene materiales, cantidades, unidades, operaciones, versiones activas,
costos, tolerancias, inspección y relación con un proyecto. Work Order referencia
el BOM, el proyecto, cantidades, operaciones, materiales requeridos y estados.
Quality Inspection se relaciona con el documento y la línea inspeccionada, puede
usar plantillas y evita cancelar inspecciones ya utilizadas.

**Aplicación al proyecto:** la especificación técnica será versionada; la orden
de taller guardará la versión aprobada que utiliza; la inspección estará ligada
al elemento y a la orden concreta, no solamente al proyecto general.

### 3.10 Usuarios de proyecto y permisos

ERPNext utiliza una tabla de usuarios asociados al proyecto y comparte acceso
al documento cuando se agregan o retiran usuarios. Es un patrón útil para la
asignación de colaboración, pero no cubre por sí solo la matriz de diez roles,
los permisos por etapa ni el bloqueo por NDA.

**Aplicación al proyecto:** se usará una entidad explícita de membresía de
proyecto con usuario, rol, ámbito, vigencia y capacidades. La autorización se
comprobará en cada caso de uso, no solo en la pantalla del documento.

### 3.11 Pruebas próximas al dominio

ERPNext mantiene pruebas junto a muchos DocTypes y prueba relaciones, estados,
permisos, cálculos, reservas y casos de error. Sus pruebas de reservas, BOM y
Project muestran una preferencia por preparar datos reales de dominio y verificar
el resultado persistido.

**Aplicación al proyecto:** cada módulo tendrá pruebas de reglas puras,
integración con la base de datos, permisos, transiciones y aceptación. Las
pruebas no dependerán de la interfaz para verificar invariantes.

## 4. Estructura propuesta de módulos

```text
Núcleo compartido
  Identidad y acceso
  Proyecto y membresías
  Auditoría
  Evidencias y documentos
  Notificaciones
  Valores comunes: dinero, cantidades, fechas, versiones y estados

Módulos de negocio
  Ventas y levantamiento técnico
  Compras e inventario
  Subcontratistas y logística
  Producción y ejecución en obra
  Calidad
  Cobros y cierre financiero

Adaptadores
  Interfaz web interna
  Portal del cliente
  Captura de campo
  Persistencia
  Mensajería y almacenamiento de evidencias
  Reportes
```

### 4.1 Núcleo compartido

#### Identidad y acceso

Responsabilidades:

- Usuarios, roles, sesiones, invitaciones y acuerdos firmados.
- Membresías de proyecto y permisos por etapa.
- Restricción de acceso a clientes, externos y empleados.
- Registro de inicio de sesión, bloqueo y revocación.

No será responsable de calcular márgenes, cantidades de stock o estados de
producción.

#### Proyecto y membresías

Responsabilidades:

- Identidad del proyecto, cliente, nicho y organización propietaria.
- Ciclo de vida general.
- Equipo, roles, vigencia y ámbito de cada miembro.
- Referencia común para documentos y costos.

El proyecto será un centro de coordinación, no un agregado gigante que contenga
toda la lógica de compras, producción y contabilidad.

#### Auditoría

Responsabilidades:

- Eventos inmutables de operaciones sensibles.
- Actor, rol, proyecto, entidad, valores anterior/nuevo, fecha UTC, IP y
  correlación.
- Consulta filtrada por permisos.
- Registro de correcciones como nuevos eventos.

#### Evidencias y documentos

Responsabilidades:

- Metadatos de fotos, planos, PDFs, firmas y comprobantes.
- Hash, tipo, tamaño, propietario, proyecto y documento vinculado.
- Control de visibilidad y retención.

#### Notificaciones

Responsabilidades:

- Notificaciones pendientes.
- Preferencias y destinatarios.
- Reintentos y errores de entrega.
- Relación con la transición que originó la notificación.

### 4.2 Ventas y levantamiento técnico

Responsabilidades:

- Lead, nicho y conversión a proyecto.
- Cotización y versiones de venta rectificada.
- Margen y aprobación de excepciones.
- Requerimientos, BOM inicial y especificaciones LED.
- Diseño, mediciones, desviaciones y firmas de campo.
- Puntos críticos y bloqueos técnicos.

No emitirá órdenes de compra ni moverá stock.

### 4.3 Compras e inventario

Responsabilidades:

- Solicitudes de materiales por proyecto.
- Consolidación del BOM.
- Existencias y reservas.
- Órdenes de compra y recepción.
- Facturas de proveedor y conciliación.
- Costos reales y alertas de sobrecosto.

No decidirá si una cotización es rentable ni aprobará una etapa de producción.

### 4.4 Subcontratistas y logística

Responsabilidades:

- Orden de trabajo externa.
- Documentos técnicos y hitos de subcontrata.
- Ficha de conformidad.
- Hoja de despacho, protección, transporte y recepción.
- Evidencia de entrega y daños.

### 4.5 Producción y ejecución en obra

Responsabilidades:

- Orden de taller y despiece.
- Validación de iluminación de 12 V y 24 V.
- Tareas, dependencias, responsables y fechas.
- Secuencia Frame, Forrado y Finishero.
- Avance de campo y reportes diarios.

### 4.6 Calidad

Responsabilidades:

- Plantillas de inspección.
- Checklist dimensional, de acabados, iluminación y limpieza.
- Rechazo, reproceso, aprobación y liberación.
- Evidencias y firma del inspector.

### 4.7 Cobros y cierre financiero

Responsabilidades:

- Contrato y plan de cobro.
- Hitos, facturas, pagos y saldos.
- Idempotencia y reversos.
- Impuestos y descuentos.
- Bloqueo por anticipo.
- Conciliación del margen real y cierre.

### 4.8 Administración, indicadores y datos maestros

Responsabilidades:

- Catálogo maestro único de clientes, proveedores, contactos y materiales.
- Indicadores financieros consolidados y KPIs operativos por rol y proyecto.
- Tareas transversales, consultas y reclamos de clientes.
- Presupuestos por área y control de gasto.
- Registro de personal y preparación de nómina desde horas aprobadas.
- Garantías, mantenimientos programados y recordatorios.
- Presencia digital y portafolio público autorizado.

Este módulo **consume** los documentos confirmados del resto; ningún módulo
operativo dependerá de él para ejecutar sus transiciones.

## 5. Modelo centrado en el proyecto

### 5.1 Entidades principales

| Entidad | Papel | Relación con Project |
|---|---|---|
| Customer | Cliente legal o propietario de la obra. | Un cliente puede tener varios proyectos. |
| Lead | Oportunidad comercial previa. | Puede convertirse en un proyecto. |
| Project | Centro de coordinación, alcance y rentabilidad. | Es la referencia principal de los documentos. |
| ProjectMembership | Usuario, rol, ámbito y vigencia. | Une personas con un proyecto de forma explícita. |
| Quote | Propuesta comercial. | Tiene varias versiones; una versión puede ser aprobada. |
| RequirementSheet | Requerimientos y materiales iniciales. | Pertenece a una versión del proyecto. |
| DesignVersion | Diseño o plano entregable. | Se aprueba y luego se rectifica o sustituye. |
| MeasurementVisit | Levantamiento en sitio. | Compara una versión de diseño con medidas reales. |
| CriticalPoint | Riesgo técnico pendiente. | Puede bloquear una o varias etapas del proyecto. |
| MaterialRequest | Necesidad de materiales. | Se deriva del BOM aprobado. |
| StockReservation | Compromiso de existencia. | Relaciona material, cantidad, almacén y proyecto. |
| PurchaseOrder | Compra autorizada. | Contiene líneas vinculadas a una solicitud. |
| SupplierInvoice | Factura o comprobante de proveedor. | Cada línea se imputa a una orden y proyecto. |
| SubcontractOrder | Trabajo externo. | Relaciona proveedor, entregable, costo y proyecto. |
| Delivery | Despacho y recepción. | Contiene elementos, protección, evidencias y firma. |
| WorkOrder | Orden de fabricación. | Usa una versión concreta del BOM. |
| ProjectTask | Actividad con dependencia y responsable. | Tiene fechas, etapa y costo de trabajo. |
| StageExecution | Avance de Frame, Forrado o Finishero. | Obliga el orden de las etapas. |
| QualityInspection | Resultado de control. | Se liga a un elemento o línea concreta. |
| DailyReport | Jornada y cumplimiento en obra. | Imputa horas y evidencias al proyecto. |
| PaymentPlan | Hitos de cobro del contrato. | La suma debe representar el contrato completo. |
| Milestone | Obligación de cobro. | Se relaciona con un entregable o fase. |
| CustomerPayment | Cobro recibido. | Puede ser parcial, total, revertido o duplicado. |
| CostEvent | Compra, mano de obra, subcontrata o material consumido. | Alimenta el margen real. |
| Reconciliation | Comparación de ingresos y egresos. | Permite el cierre financiero. |
| Contact | Dato maestro de clientes, proveedores y personas. | Referencia única compartida por todos los módulos. |
| BusinessKpi | Definición y valores históricos de indicadores. | Se calcula por proyecto, rol o área desde documentos confirmados. |
| Warranty | Garantía entregada y mantenimiento programado. | Vincula reclamos posteriores al proyecto entregado. |
| AuditEntry | Evidencia de operación sensible. | Relaciona actor, proyecto, entidad y versión. |

### 5.2 Relaciones esenciales

```text
Lead
  --> Project
      --> Quote --> QuoteVersion --> Contract / PaymentPlan
      --> RequirementSheet --> DesignVersion --> MeasurementVisit
      --> CriticalPoint
      --> MaterialRequest --> PurchaseOrder --> SupplierInvoice
      --> StockReservation --> MaterialMovement
      --> WorkOrder --> ProjectTask / StageExecution --> QualityInspection
      --> SubcontractOrder --> ConformityRecord
      --> Delivery --> CustomerReceipt
      --> Milestone --> CustomerInvoice --> CustomerPayment
      --> CostEvent --> Reconciliation --> ProjectClosure
```

### 5.3 Reglas de relación

1. Todo documento transaccional tendrá una referencia explícita a Project.
2. Cuando una operación pueda mezclar proyectos, sus líneas tendrán la referencia
   de proyecto propia; el encabezado no podrá ocultar esa distribución.
3. Ninguna factura de proveedor podrá imputarse sin una línea de orden o una
   excepción autorizada registrada.
4. Ninguna orden de taller podrá usar una versión de BOM que no esté aprobada y
   vinculada al proyecto.
5. Ninguna etapa podrá avanzar si la etapa anterior o el requisito económico
   correspondiente no está aprobado.
6. Ningún pago podrá modificar silenciosamente el saldo: cada ajuste será un
   movimiento relacionado.
7. Toda corrección de un documento confirmado creará una revisión, anulación,
   devolución o ajuste; no se sobrescribirá el hecho histórico.

## 6. Cómo se evitará la inconsistencia de datos

### 6.1 Integridad relacional

- Claves foráneas para Project, Customer, User, Supplier y documentos origen.
- Restricciones únicas para códigos de proyecto, versiones, claves de idempotencia
  y referencias de documentos.
- Restricciones de no negatividad para cantidades y saldos.
- Restricciones de suma para porcentajes de PaymentPlan.
- Fechas de inicio y fin coherentes.
- Un solo estado vigente por transición.

### 6.2 Transacciones de negocio

Cada caso de uso que cambie varias entidades relacionadas tendrá una única
frontera transaccional. Ejemplos:

- Confirmar una reserva actualiza la reserva, el saldo disponible y la auditoría.
- Registrar un pago actualiza pago, hito, saldo, bloqueo del proyecto y auditoría.
- Aprobar una medición actualiza medición, estado del proyecto, dependencias y
  notificación.
- Liberar calidad actualiza la inspección, la orden y la disponibilidad para
  despacho.

Una notificación externa no confirmará por sí sola una operación financiera. La
operación se guarda primero y la notificación se procesa después.

### 6.3 Invariantes de dominio

Las siguientes reglas deberán ejecutarse en el dominio o caso de uso, incluso si
la operación llega sin interfaz:

- Permiso válido para usuario, rol y proyecto.
- NDA vigente antes de exponer datos protegidos.
- Margen mínimo antes de emitir cotización.
- Medidas rectificadas y puntos críticos resueltos antes de producción.
- Anticipo pagado antes de compras y taller.
- Frame aprobado antes de Forrado.
- Forrado aprobado antes de Finishero.
- Inspección completa antes de despacho.
- Factura conciliada con orden antes de imputación autorizada.
- Clave de idempotencia única para cada cobro.
- Pago final y conciliación completa antes del cierre.

### 6.4 Versiones y documentos confirmados

Se aplicará el siguiente patrón:

1. El borrador puede editarse.
2. La confirmación fija la versión utilizada por el siguiente proceso.
3. Un cambio posterior crea una nueva versión o un documento de corrección.
4. Los documentos posteriores conservan la referencia a la versión exacta.
5. La cancelación no borra el documento; registra la razón y libera únicamente
   lo que corresponda.

### 6.5 Totales derivados

Los totales de proyecto, progreso, costo y margen podrán almacenarse para lectura
rápida, pero deberán poder reconstruirse desde:

- Documentos confirmados.
- Movimientos de stock.
- Costos de mano de obra.
- Facturas y pagos.
- Ajustes autorizados.

No habrá una edición manual que cambie un total sin dejar un evento de auditoría
y sin conservar la causa.

### 6.6 Concurrencia

- Se utilizará bloqueo transaccional para reservar stock, aplicar pagos y liberar
  etapas.
- Se utilizará control optimista de versión para documentos editables.
- Un segundo guardado sobre una versión antigua deberá rechazarse, no sobrescribir
  el cambio más reciente.
- Las operaciones repetidas deberán ser seguras mediante claves de idempotencia o
  identificadores de operación.

### 6.7 Auditoría

Cada AuditEntry incluirá:

- Actor y rol efectivo.
- Proyecto y organización.
- Entidad y operación.
- Valor anterior y valor nuevo.
- Fecha y hora UTC.
- Dirección IP cuando aplique.
- Identificador de correlación.
- Referencia a la solicitud o documento origen.

La auditoría será append-only. Para detectar manipulaciones directas se podrá
mantener una huella encadenada entre eventos; no se utilizará una cadena de
bloques ni un sistema distribuido.

## 7. Flujos de negocio y puntos de bloqueo

### 7.1 Flujo general

```text
Lead
  --> Clasificación
  --> Cotización rentable
  --> Aprobación del cliente
  --> Diseño y BOM
  --> Medición rectificada
  --> Resolución de puntos críticos
  --> Anticipo pagado
  --> Compras y subcontratas
  --> Producción y ejecución
  --> Calidad
  --> Despacho y recepción
  --> Cobros restantes
  --> Conciliación
  --> Cierre
```

### 7.2 Ganchos de entrada y salida

| Puerta | Entrada requerida | Salida producida |
|---|---|---|
| Comercial | Lead con nicho y datos obligatorios. | Cotización versionada. |
| Rentabilidad | Costos completos y margen calculable. | Cotización aprobable o excepción. |
| Cliente | Cotización y diseño disponibles. | Aprobación firmada o rectificación. |
| Ingeniería | Diseño, materiales y medidas. | BOM y medición rectificada. |
| Riesgo técnico | Puntos críticos registrados y resueltos. | Proyecto habilitado para continuar. |
| Finanzas iniciales | Plan de cobro válido y anticipo pagado. | Compras y producción liberadas. |
| Abastecimiento | Solicitud autorizada y stock evaluado. | Orden de compra o reserva. |
| Producción | BOM y orden de trabajo aprobados. | Elemento fabricado pendiente de calidad. |
| Calidad | Checklist y evidencias completas. | Elemento liberado o reproceso. |
| Entrega | Protección confirmada y hoja de ruta. | Recepción firmada o incidencia. |
| Cierre | Ingresos, egresos y saldo final conciliados. | Proyecto cerrado o finiquito pendiente. |

### 7.3 Máquina de estados de proyecto

Los nombres definitivos deben mantenerse alineados con las specs, pero el plan
propone separar los siguientes estados de negocio:

1. Captado.
2. En evaluación comercial.
3. Cotizado.
4. Aprobado por cliente.
5. En diseño.
6. Pendiente de rectificación.
7. Bloqueado por punto crítico.
8. Medidas validadas.
9. Pendiente de anticipo.
10. Aprobado para compras y producción.
11. En ejecución.
12. Pendiente de calidad o entrega.
13. Pendiente de finiquito financiero.
14. Cerrado.
15. Cancelado.

El estado no reemplazará los estados propios de cotización, compra, producción,
calidad y pago. Cada módulo conservará su máquina local y el proyecto mostrará el
estado agregado.

## 8. Decisiones técnicas

### D-01 — Monolito modular

**Decisión:** construir un solo despliegue con módulos de dominio, casos de uso,
adaptadores y una base de datos compartida con límites claros.

**Justificación:** el negocio requiere transacciones que cruzan proyecto,
inventario, producción y cobros. El monolito reduce complejidad operativa y
permite aplicar una transacción local en cada puerta de negocio.

**Alternativa descartada:** microservicios desde el inicio.

**Motivo del descarte:** añade redes, despliegues, observabilidad y consistencia
distribuida antes de demostrar que el volumen lo exige; contradice el stack
mínimo de la constitución.

### D-02 — Python 3.12 y frontera HTTP única

**Decisión:** usar Python 3.12. FastAPI será la frontera HTTP y FastHTML se
utilizará únicamente para las pantallas web server-rendered necesarias, dentro
del mismo despliegue. No habrá una aplicación SPA independiente en la primera
versión.

**Justificación:** coincide con la dirección técnica inicial, mantiene una sola
familia de herramientas y permite servir operaciones internas, portal y captura
de campo sin duplicar lógica de negocio.

**Alternativa descartada:** frontend SPA separado con un backend adicional o
adoptar directamente el stack completo de ERPNext/Frappe.

**Motivo del descarte:** el primer caso añade un segundo ciclo de build y
despliegue; el segundo acoplaría el dominio a una plataforma externa y a sus
decisiones de licencia, modelo de datos y operación.

**Nota de referencia:** el snapshot actual de ERPNext declara Python igual o
superior a 3.14 y depende de Frappe 17; esa versión no se adopta como requisito
del proyecto.

### D-03 — PostgreSQL como fuente relacional

**Decisión:** utilizar PostgreSQL como fuente de verdad para entidades,
relaciones, estados, auditoría, movimientos y metadatos de evidencias.

**Justificación:** soporta claves foráneas, restricciones, transacciones,
bloqueos, consultas por proyecto y datos monetarios con precisión.

**Alternativa descartada:** base de datos documental como fuente principal.

**Motivo del descarte:** hace más débil la integridad de relaciones entre
proyecto, órdenes, líneas, facturas, pagos y estados; obligaría a replicar
validaciones en más lugares.

### D-04 — SQLAlchemy y migraciones versionadas solo en infraestructura

**Decisión:** usar un adaptador de persistencia relacional con SQLAlchemy y
migraciones versionadas con Alembic. El dominio no importará ORM ni detalles de
tablas.

**Justificación:** mantiene la dirección de dependencias de la constitución,
permite probar reglas sin base de datos y hace explícitos los cambios de esquema.

**Alternativa descartada:** importar el ORM directamente en las entidades de
dominio o generar el esquema desde formularios.

**Motivo del descarte:** mezcla persistencia con reglas de negocio y dificulta
reemplazar adaptadores, revisar migraciones y probar invariantes de forma aislada.

### D-05 — Proyecto como agregado de coordinación, no como agregado gigante

**Decisión:** Project será el centro de alcance, acceso, estado y dimensión
financiera. Quote, MeasurementVisit, PurchaseOrder, WorkOrder, PaymentPlan y
otros documentos mantendrán sus propias invariantes y referencias al proyecto.

**Justificación:** conserva una vista integral sin convertir un único objeto en
el dueño de cada operación. Es la adaptación del patrón de Project Costing de
ERPNext al dominio específico.

**Alternativa descartada:** guardar todas las líneas comerciales, técnicas,
compras, producción y finanzas dentro de un único documento Project.

**Motivo del descarte:** provoca actualizaciones grandes, conflictos de edición,
permisos imprecisos y dificultad para versionar documentos confirmados.

### D-06 — Identidad interna estable y códigos humanos

**Decisión:** cada entidad tendrá un identificador interno estable y un código o
nombre humano único cuando el negocio lo necesite. Las relaciones usarán el
identificador estable.

**Justificación:** evita que renombrar un proyecto rompa facturas, evidencias,
auditoría o referencias externas.

**Alternativa descartada:** utilizar el nombre visible como clave principal.

**Motivo del descarte:** los nombres cambian, pueden colisionar y no expresan la
identidad histórica del documento.

### D-07 — Dinero, cantidades y fechas como valores explícitos

**Decisión:** representar dinero con precisión decimal y moneda explícita;
cantidades con unidad y factor de conversión; fechas de auditoría en UTC y fechas
de obra con zona horaria del proyecto.

**Justificación:** evita errores de coma flotante, mezcla de unidades y
desacuerdos entre hora local y auditoría.

**Alternativa descartada:** números binarios, unidades implícitas y hora local
del dispositivo.

**Motivo del descarte:** produce márgenes, saldos, tolerancias y fechas no
reproducibles.

### D-08 — Documentos confirmados y movimientos correctivos

**Decisión:** después de confirmar una cotización, compra, factura, pago,
inspección o cierre, no se editará el hecho histórico de forma destructiva. Las
correcciones usarán una nueva versión, devolución, anulación o ajuste relacionado.

**Justificación:** sigue el patrón de docstatus, cancelación, enmiendas y libros
de movimientos observado en ERPNext, adaptado a la auditoría constitucional.

**Alternativa descartada:** permitir editar cualquier documento y recalcular sus
totales sin historial.

**Motivo del descarte:** elimina la trazabilidad y permite que el margen actual
no pueda explicarse con los datos que lo originaron.

### D-09 — Ledger de costos y proyecciones reconstruibles

**Decisión:** registrar CostEvent para compras, materiales consumidos,
subcontratas, mano de obra, devoluciones y ajustes. El margen, costo real y
salud del proyecto se calcularán desde esos eventos.

**Justificación:** permite reconstruir saldos, auditar el origen y recalcular
proyecciones sin depender de un total manual.

**Alternativa descartada:** guardar únicamente totales acumulados en Project.

**Motivo del descarte:** una corrección parcial o un fallo de sincronización
dejaría el total inconsistente con facturas y movimientos.

### D-10 — RBAC más ámbito de proyecto

**Decisión:** separar el rol global de la membresía concreta del proyecto. La
autorización evaluará usuario, rol, proyecto, etapa, acción, vigencia y estado
del NDA.

**Justificación:** la necesidad no es solo “qué rol tiene la persona”, sino
“qué puede hacer esa persona en este proyecto y en esta etapa”. Es una
extensión del patrón de usuarios por proyecto de ERPNext.

**Alternativa descartada:** solo RBAC global o una lista de permisos escrita en
cada pantalla.

**Motivo del descarte:** permitiría que un carpintero con el rol correcto vea
costos de cualquier proyecto o que una pantalla omita una restricción.

### D-11 — Sesiones revocables, no JWT totalmente estateless

**Decisión:** utilizar tokens de acceso de corta duración asociados a una sesión
persistida, con expiración, revocación y control de rol. La duración máxima de la
spec será de ocho horas.

**Justificación:** permite revocar sesiones cuando cambia un rol, se retira una
asignación, vence un NDA o se detecta un intento de abuso.

**Alternativa descartada:** token totalmente autónomo sin registro de sesión.

**Motivo del descarte:** no permite revocación inmediata ni control fiable de
sesiones múltiples.

### D-12 — Máquina de estados explícita

**Decisión:** cada transición crítica será una operación nombrada con
precondiciones, resultado, actor y evento de auditoría. Los estados no serán
valores libres.

**Justificación:** hace visible la lógica de bloqueo de ERPNext y evita que una
pantalla cambie un estado sin ejecutar sus reglas.

**Alternativa descartada:** aceptar cualquier transición enviada por el cliente o
un motor de workflow genérico para todo desde el primer día.

**Motivo del descarte:** el primero es inseguro; el segundo oculta las
invariantes específicas de mediciones, anticipo, pladur y calidad.

### D-13 — Reservas transaccionales

**Decisión:** StockReservation tendrá estado, cantidad solicitada, reservada,
consumida, entregada, almacén, proyecto y documento origen. Las reservas y
liberaciones actualizarán el saldo en una transacción.

**Justificación:** aprovecha el patrón de Stock Reservation Entry y evita la doble
asignación cuando dos proyectos compiten por el mismo material.

**Alternativa descartada:** restar existencias directamente al crear una
solicitud.

**Motivo del descarte:** confunde reserva con consumo y dificulta cancelaciones,
entregas parciales y devoluciones.

### D-14 — Outbox transaccional sin broker externo

**Decisión:** auditoría y notificaciones pendientes se registrarán en la misma
transacción que el cambio de negocio. Un trabajador del mismo monolito procesará
los envíos con reintentos.

**Justificación:** garantiza que una aprobación no quede guardada sin su auditoría
o notificación pendiente, sin introducir Redis, Kafka u otro servicio.

**Alternativa descartada:** llamar directamente a email, SMS o portal externo
antes de confirmar la transacción.

**Motivo del descarte:** un fallo externo podría dejar el negocio a medias; un
broker adicional contradice la simplicidad del stack inicial.

### D-15 — Evidencias con metadatos relacionales

**Decisión:** guardar en la base relacional el vínculo, hash, tipo, tamaño,
visibilidad, proyecto, entidad y autor de cada evidencia. El contenido se servirá
a través de un adaptador de almacenamiento privado; la primera versión usará un
almacenamiento local durable.

**Justificación:** conserva integridad y permisos sin cargar toda la lógica de
documentos en una pantalla. Permite sustituir el almacenamiento sin cambiar el
dominio.

**Alternativa descartada:** guardar archivos sin metadatos o introducir un
servicio externo de objetos desde el inicio.

**Motivo del descarte:** la primera opción impide auditar; la segunda aumenta
operación y dependencias antes de conocer el volumen.

### D-16 — Captura de campo con cola local e idempotencia

**Decisión:** las mediciones, reportes diarios, fotos y recepción podrán quedar
pendientes localmente cuando no haya conexión y sincronizarse después con una
identidad de operación única.

**Justificación:** las necesidades de obra no garantizan conectividad continua.
La idempotencia evita duplicar firmas, horas, medidas o entregas al reintentar.

**Alternativa descartada:** exigir conexión permanente para toda captura.

**Motivo del descarte:** haría inviable el uso en sitios con señal limitada y
contradiría los casos de campo de las specs.

### D-17 — FastAPI/FastHTML sin cliente móvil nativo inicial

**Decisión:** portal, interfaz interna y captura de campo comenzarán como
interfaces web adaptadas al dispositivo. Una futura aplicación móvil será un
adaptador de los mismos casos de uso.

**Justificación:** reduce duplicación y conserva una sola fuente de reglas. El
modo offline de campo queda concentrado en operaciones concretas.

**Alternativa descartada:** tres clientes independientes desde el inicio:
web interna, portal y aplicación móvil nativa.

**Motivo del descarte:** triplica contratos, pruebas y mantenimiento antes de
validar los flujos.

### D-18 — Pruebas con el mismo motor relacional

**Decisión:** las pruebas de integración usarán PostgreSQL, con base aislada y
migraciones desde cero.

**Justificación:** las restricciones, bloqueos, tipos monetarios y consultas
críticas deben comportarse igual en pruebas y en producción.

**Alternativa descartada:** usar SQLite como sustituto universal en pruebas.

**Motivo del descarte:** puede ocultar diferencias de concurrencia, tipos,
índices, restricciones y consultas.

### D-19 — Herramientas de calidad pequeñas y obligatorias

**Decisión:** pytest será la herramienta de pruebas y ruff la de formato y
calidad estática inicial. Los identificadores técnicos, nombres de módulos,
pruebas y comentarios estarán en inglés; mensajes y documentación de negocio,
en español.

**Justificación:** satisface la constitución sin añadir un conjunto amplio de
herramientas en la primera fase.

**Alternativa descartada:** incorporar varios linters, generadores y plataformas
de calidad antes de establecer la suite de dominio.

**Motivo del descarte:** aumenta ruido de mantenimiento y no sustituye criterios
de aceptación bien definidos.

## 9. Estrategia de pruebas

### 9.1 Pirámide de pruebas

| Nivel | Propósito | Ejemplos |
|---|---|---|
| Unitarias de dominio | Probar reglas puras sin HTTP, UI ni base de datos. | Margen mínimo, suma de hitos, secuencia de pladur, estados. |
| Integración de aplicación | Probar casos de uso, repositorios, transacciones y auditoría. | Reserva de stock, factura contra orden, pago que libera anticipo. |
| Integración relacional | Probar claves, restricciones, migraciones, bloqueos y concurrencia. | Dos reservas simultáneas, idempotencia, versión obsoleta. |
| Contrato de interfaz | Probar entradas, permisos, respuestas y códigos de error. | Acceso 401/403, portal, mensajes en español. |
| Aceptación EARS | Verificar cada escenario de las cinco specs. | Una prueba por criterio o escenario verificable. |
| Seguridad | Probar aislamiento y abuso. | Proyecto ajeno, NDA ausente, sesión revocada, descarga no autorizada. |
| Regresión | Evitar que un defecto vuelva a aparecer. | Cada defecto corregido añade un caso permanente. |
| Migración | Verificar instalación limpia y actualización. | Esquema vacío, migración incremental, rollback documentado. |

### 9.2 Cobertura obligatoria por regla

Cada requisito deberá tener:

1. Una prueba del camino válido.
2. Una prueba de rechazo por precondición.
3. Una prueba de permisos cuando afecte a acceso.
4. Una prueba de auditoría cuando cambie datos sensibles.
5. Una prueba de repetición o concurrencia cuando cambie stock, saldo o estado.

### 9.3 Casos críticos

#### Identidad y acceso

- Inicio válido, inválido y expirado.
- Cuarto intento fallido y bloqueo de quince minutos.
- Revocación de rol con sesión activa.
- Usuario con varios proyectos y roles.
- NDA sin firmar, firmado y revocado.
- Cliente con token expirado o proyecto ajeno.

#### Comercial e ingeniería

- Cotización bajo y sobre el margen.
- Margen con cero, redondeos y moneda.
- Aprobación que congela una versión.
- Medida dentro y fuera de tolerancia.
- Medición duplicada por sincronización.
- Punto crítico que bloquea y luego se resuelve.

#### Compras y logística

- Stock suficiente, parcial y agotado.
- Dos reservas simultáneas.
- Factura contra orden válida, desfasada, duplicada y huérfana.
- Corrección por devolución o nota de crédito.
- Subcontrata parcial y ficha de conformidad rechazada.
- Entrega parcial, dañada o sin firma.

#### Producción y calidad

- Orden con BOM aprobado y obsoleto.
- Voltaje 12 V y 24 V coincidente y discrepante.
- Frame aprobado antes de Forrado.
- Reapertura de etapa y reproceso.
- Checklist completo, incompleto y rechazado.
- Reporte sin foto o con sincronización repetida.

#### Finanzas

- Hitos que suman 100 % y que no suman 100 %.
- Pago total, parcial, duplicado, sobrepago y reverso.
- Reutilización de clave de idempotencia con datos distintos.
- Anticipo pagado, parcial y revertido.
- Margen real positivo, cero y negativo.
- Cierre con saldo final pendiente.

### 9.4 Pruebas deterministas

- El tiempo se inyectará mediante un reloj controlable.
- Las notificaciones usarán un adaptador falso verificable.
- El almacenamiento de evidencias tendrá un adaptador de prueba.
- Los pagos externos no se llamarán durante pruebas de dominio.
- Los datos de prueba se crearán mediante builders explícitos y mínimos.
- Cada prueba limpiará su contexto o usará una transacción aislada.

### 9.5 Puerta de integración

Un cambio no podrá integrarse si:

1. Falta la referencia a la spec modificada.
2. Existe un criterio sin prueba.
3. Hay una prueba fallida, omitida o deshabilitada.
4. El dominio importa UI, HTTP, ORM o proveedor externo.
5. Falta migración para un cambio persistente.
6. Falta auditoría para una operación sensible.
7. Se sobrescribe una transacción confirmada.

## 10. Matriz de cobertura de requisitos

| Especificación | Requisitos funcionales | Módulos responsables |
|---|---|---|
| SPEC01 | RF-IAM-01 a RF-IAM-09 | Identidad, acceso, proyecto, auditoría, portal |
| SPEC02 | RF-SAL-01 a RF-SAL-10 | Ventas, cotización, ingeniería, medición, seguimiento comercial |
| SPEC03 | RF-COM-01 a RF-COM-10; RF-LOG-01 a RF-LOG-02 | Compras, stock, proveedores, subcontratas, logística |
| SPEC04 | RF-PRD-01 a RF-PRD-04; RF-CAL-01 a RF-CAL-04 | Taller, obra, tareas, calidad, reportes |
| SPEC05 | RF-CNT-01 a RF-CNT-08 | Contratos, hitos, pagos, conciliación, cierre |
| SPEC06 | RF-ADM-01 a RF-ADM-12 | Datos maestros, KPIs, presupuestos, nómina, garantías, presencia digital |

La matriz de implementación deberá mantener una fila adicional por cada RF,
criterio de aceptación, prueba y transición que lo cubra. Ningún RF podrá
considerarse terminado solo porque exista una pantalla que lo represente.

## 11. Fases de construcción

### Fase 0 — Preparación

- Confirmar las dudas abiertas de las cinco specs.
- Fijar glosario de estados, roles, unidades, monedas y errores.
- Confirmar estructura modular y límites de dependencia.
- Preparar migraciones vacías, reloj de prueba, auditoría y entorno de pruebas.

### Fase 1 — Identidad y proyecto

- Implementar usuarios, roles, sesiones y membresías.
- Implementar NDA, portal restringido y auditoría.
- Crear Project, Customer, Lead mínimo y estados generales.
- Cubrir RF-IAM-01 a RF-IAM-09.

### Fase 2 — Ventas e ingeniería

- Lead y clasificación por nicho con canal de origen.
- Cotizaciones versionadas y margen.
- Requerimientos, BOM inicial y especificaciones LED.
- Mediciones, firmas y puntos críticos.
- Seguimiento comercial y financiamiento.
- Cubrir RF-SAL-01 a RF-SAL-10.

### Fase 3 — Compras y abastecimiento

- Solicitud de materiales y reservas.
- Órdenes de compra, recepción y facturas.
- CostEvent y alertas de sobrecosto.
- Subcontratas y conformidad.
- Cubrir RF-COM-01 a RF-COM-10.

### Fase 4 — Logística, producción y calidad

- Despacho, protección y recepción.
- Órdenes de taller y etapas LED.
- Secuencia de pladur.
- Tablero, tareas, inspecciones y reportes diarios.
- Cubrir RF-LOG-01 a RF-LOG-02, RF-PRD-01 a RF-PRD-04 y
  RF-CAL-01 a RF-CAL-04.

### Fase 5 — Cobros y cierre

- Plan de hitos.
- Facturas, pagos e idempotencia.
- Bloqueo por anticipo.
- Reconciliación y cierre.
- Cubrir RF-CNT-01 a RF-CNT-08.

### Fase 6 — Administración, indicadores y presencia

- Datos maestros únicos (clientes, proveedores, contactos, materiales).
- Indicadores financieros y KPIs operativos desde documentos confirmados.
- Tareas transversales, consultas y reclamos de clientes.
- Presupuestos por área y alertas de gasto.
- Registro de personal y preparación de nómina desde horas aprobadas.
- Garantías, mantenimientos y recordatorios.
- Presencia digital y portafolio autorizado.
- Cubrir RF-ADM-01 a RF-ADM-12.

### Fase 7 — Endurecimiento

- Pruebas de concurrencia y seguridad.
- Revisión de permisos de todos los módulos.
- Pruebas de migraciones desde cero y actualización.
- Verificación de auditoría y reconstrucción de totales.
- Revisión completa contra la constitución.

## 12. Reportes y lecturas

Los reportes se construirán como consultas de lectura sobre documentos
confirmados y movimientos, no como modificaciones de los agregados.

Reportes prioritarios:

1. Estado general del proyecto.
2. Proyecto por nicho y etapa.
3. Margen estimado frente a margen real.
4. BOM, reservas y faltantes.
5. Compras, facturas y variaciones.
6. Subcontratas retrasadas.
7. Tareas vencidas y puntos críticos.
8. Calidad y reprocesos.
9. Cobros por hito y saldo pendiente.
10. Auditoría filtrada por proyecto, usuario, fecha y operación.
11. KPIs operativos por persona, equipo y proyecto.
12. Presupuestos por área frente a gasto acumulado.

Cada reporte deberá respetar los permisos de los documentos fuente. Ver un total
de proyecto no implica necesariamente poder abrir el detalle financiero de cada
proveedor o trabajador.

## 13. Seguridad, privacidad y operación

### Seguridad

- Contraseñas almacenadas mediante hash seguro; nunca en texto recuperable.
- Sesiones revocables y expirables.
- Límite de intentos fallidos.
- Verificación de permisos en cada caso de uso.
- NDA obligatorio antes de datos de cliente para los roles definidos.
- Separación de datos por proyecto.
- Descarga de evidencias protegida por el mismo ámbito de lectura.

### Privacidad

- Las direcciones, planos, fotografías y datos financieros se tratarán como
  información restringida.
- La auditoría conservará la trazabilidad exigida, pero el acceso a datos
  personales quedará limitado.
- **[NECESITA ACLARACIÓN]** Quedan por definir retención, anonimización y
  eliminación exigidas por la jurisdicción aplicable.

### Observabilidad

- Cada operación tendrá un identificador de correlación.
- Los errores de dominio tendrán códigos estables y mensajes en español.
- Los reintentos de notificación y sincronización quedarán registrados.
- Los fallos de auditoría bloquearán la operación sensible en vez de ocultarse.

### Copias y recuperación

- Las migraciones serán versionadas y reproducibles.
- Se realizarán copias de la base de datos y del almacenamiento de evidencias.
- Se probará periódicamente la restauración, no solo la creación de copias.
- **[NECESITA ACLARACIÓN]** Quedan por definir RPO, RTO y frecuencia de copias.

## 14. Preparación y finalización

### Definition of Ready

Una funcionalidad estará lista para construcción cuando:

1. Tiene una historia y RF identificados.
2. Sus escenarios EARS están aprobados.
3. Sus entidades y relaciones están definidas.
4. Sus permisos y transiciones están definidos.
5. Sus casos límite importantes están identificados.
6. Sus dudas no bloqueantes están separadas de las decisiones obligatorias.
7. Existe una estrategia de prueba para cada criterio.

### Definition of Done

Una funcionalidad estará terminada cuando:

1. Cumple todos sus criterios de aceptación.
2. Sus invariantes se ejecutan fuera de la interfaz.
3. Sus datos tienen migración y restricciones necesarias.
4. Sus operaciones sensibles generan auditoría.
5. Sus pruebas unitarias, integración, aceptación y seguridad pasan.
6. Se verifican permisos de lectura, escritura, descarga y transición.
7. Los mensajes visibles están en español y los códigos son estables.
8. Las correcciones conservan el historial.
9. La documentación y la spec permanecen sincronizadas.
10. `openspec validate` y la revisión de calidad no presentan fallos.

## 15. Decisiones pendientes

Estas decisiones no deben resolverse implícitamente durante la implementación:

1. **[NECESITA ACLARACIÓN]** Margen mínimo por nicho y si el 35 % es una regla
   real o un ejemplo.
2. **[NECESITA ACLARACIÓN]** Tolerancias definitivas de medidas por material y
   especialidad.
3. **[NECESITA ACLARACIÓN]** Tolerancia de facturas: el documento de negocio
   contiene referencias al 2 % y al 5 %.
4. **[NECESITA ACLARACIÓN]** Roles que deben firmar NDA y no competencia.
5. **[NECESITA ACLARACIÓN]** Duración y reutilización del acceso temporal del
   cliente.
6. **[NECESITA ACLARACIÓN]** Política de sesiones simultáneas y recuperación de
   cuentas.
7. **[NECESITA ACLARACIÓN]** Monedas, tipos de cambio, impuestos y jurisdicción.
8. **[NECESITA ACLARACIÓN]** Porcentaje de anticipo que permite liberar compras y
   producción.
9. **[NECESITA ACLARACIÓN]** Política de sobrepagos, devoluciones y contracargos.
10. **[NECESITA ACLARACIÓN]** Componentes exactos del margen real y umbral de alerta.
11. **[NECESITA ACLARACIÓN]** Roles que pueden reabrir estados, inspecciones o
    cierres.
12. **[NECESITA ACLARACIÓN]** Retención de auditoría, comprobantes, fotos, planos
    y firmas.
13. **[NECESITA ACLARACIÓN]** Volumen esperado de proyectos, usuarios, archivos y
    operaciones concurrentes.
14. **[NECESITA ACLARACIÓN]** Requisitos legales para firma electrónica y
    conservación de acuerdos.

## 16. Riesgos y mitigaciones de diseño

| Riesgo | Impacto | Mitigación prevista |
|---|---|---|
| Convertir Project en un agregado gigante. | Cambios lentos y conflictos de datos. | Agregados por documento con Project como dimensión común. |
| Copiar ERPNext sin ajustar el dominio. | Complejidad y reglas irrelevantes. | Usarlo como catálogo de patrones, no como dependencia. |
| Permisos solo en UI. | Exposición de costos y datos privados. | Políticas en casos de uso y pruebas de aislamiento. |
| Totales manuales. | Margen y saldos no reproducibles. | CostEvent, movimientos append-only y reconstrucción. |
| Eventos externos dentro de la transacción. | Estados incompletos ante fallos. | Outbox transaccional y reintentos. |
| Uso de estado libre. | Saltos de etapa y producción inválida. | Transiciones explícitas e invariantes. |
| Offline sin idempotencia. | Duplicados de medidas, horas o pagos. | Identidad de operación y cola de sincronización. |
| Exceso de dependencias. | Operación y mantenimiento costosos. | Monolito modular y revisión obligatoria de nuevas dependencias. |
| Datos sensibles en reportes. | Incumplimiento de confidencialidad. | Permisos por fuente y clasificación de información. |

## 17. Resultado esperado

El resultado de seguir este plan será un sistema que:

1. Usa el proyecto como eje de relaciones, permisos, costos y trazabilidad.
2. Separa lógica de negocio, persistencia e interfaces.
3. Mantiene documentos confirmados y movimientos financieros explicables.
4. Impide avanzar cuando faltan medidas, aprobaciones, calidad o pagos exigidos.
5. Permite reconstruir costos, saldos y auditoría.
6. Puede crecer por nichos sin duplicar el núcleo de proyectos.
7. Puede incorporar nuevas interfaces sin reescribir las reglas.
8. Tiene una prueba automatizada para cada comportamiento especificado.
