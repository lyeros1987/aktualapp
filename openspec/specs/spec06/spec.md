# SPEC06 — Administración del negocio, indicadores y datos maestros

## Purpose

Proveer la capa transversal de gestión del negocio: datos maestros unificados,
indicadores financieros y operativos, seguimiento de tareas y consultas de
clientes, presupuestos, nómina, recordatorios de mantenimiento y presencia
digital, de modo que la dirección pueda operar el sistema como el centro único
de información de la empresa.

## Contexto y objetivo

El negocio opera múltiples nichos (carpintería a medida, renovación residencial
de lujo, proyectos comerciales de gran escala) con un mismo sistema. La
dirección necesita una vista consolidada de salud financiera, inventario,
facturación, cobros, desempeño por proyecto y por persona, sin depender de
hojas de cálculo paralelas ni de la memoria del dueño.

Esta especificación define las capacidades de administración que atraviesan
todos los módulos: un catálogo único de clientes, proveedores, contactos y
materiales; indicadores y KPIs calculados desde los documentos confirmados;
seguimiento de tareas y consultas; presupuestos por área; registro de personal
y nómina; recordatorios de mantenimiento y garantías; y la presencia digital
pública del negocio.

El objetivo es que toda decisión de dirección pueda tomarse con datos del
sistema, verificables y auditables, y que la operación multiusuario sea
segura, concurrente y escalable.

## Usuarios

| Usuario | Necesidad principal |
|---|---|
| Director General / SuperAdmin | Ver KPIs globales, presupuestos y salud financiera. |
| Project Manager | Seguimiento transversal de tareas, hitos y desviaciones. |
| Contador / Financiero | Indicadores financieros, conciliaciones y nómina. |
| Vendedor / Comercial | Datos maestros de clientes y seguimiento comercial. |
| Comprador / Logístico | Datos maestros de proveedores y materiales. |
| Cualquier rol interno | Consultar sus tareas, recordatorios y responsabilidades. |
| Cliente Final | Registrar consultas y recibir seguimiento. |
| Público general | Consultar la presencia digital y el portafolio del negocio. |

## Historias de usuario

### HU-ADM-01 — Datos maestros unificados

Como director quiero un catálogo único de clientes, proveedores, contactos y
materiales, para que todos los módulos trabajen sobre la misma información sin
duplicados ni versiones contradictorias.

### HU-ADM-02 — Indicadores y KPIs del negocio

Como director quiero ver indicadores financieros y operativos calculados desde
los documentos confirmados, para decidir sin depender de reportes manuales.

### HU-ADM-03 — Seguimiento de tareas transversales

Como Project Manager quiero asignar y dar seguimiento a tareas que cruzan
módulos y proyectos, con responsables y fechas, para que nada quede sin dueño.

### HU-ADM-04 — Consultas y reclamos de clientes

Como vendedor o director quiero registrar y dar seguimiento a cada consulta o
reclamo de cliente hasta su cierre, para no perder oportunidades ni dejar
problemas sin respuesta.

### HU-ADM-05 — Presupuestos y control de gasto

Como contador o director quiero definir presupuestos por área o proyecto y
recibir alertas de gasto, para controlar el dinero antes de que se consuma.

### HU-ADM-06 — Personal y nómina

Como contador quiero mantener el registro de personal y calcular los pagos del
periodo a partir de las horas y trabajos reportados, para cerrar la nómina sin
recalcular a mano.

### HU-ADM-07 — Mantenimientos y garantías

Como Project Manager quiero registrar mantenimientos programados y garantías
vigentes con recordatorios, para cumplir los compromisos posteriores a la
entrega.

### HU-ADM-08 — Presencia digital y portafolio

Como director quiero publicar en la web del negocio el portafolio de proyectos
autorizado, para atraer clientes de los nichos objetivo sin exposición de
datos confidenciales.

## Requirements

### Requirement: RF-ADM-01 — Catálogo único de datos maestros

El sistema deberá mantener un registro único por cliente, proveedor, contacto
y material, compartido por todos los módulos.

#### Scenario: Criterios de aceptación

- **Cuando** cualquier módulo necesite referenciar un cliente, proveedor o
  material, **entonces** deberá hacerlo contra el registro maestro
  correspondiente y no contra una copia local.
- **Cuando** se intente crear un registro maestro con datos que coincidan con
  uno existente, **entonces** el sistema deberá advertir la posible duplicidad
  antes de continuar.
- **Cuando** un registro maestro se modifique, **entonces** los módulos que lo
  referencien deberán ver la información actualizada y el cambio deberá quedar
  auditado.
- **Cuando** un registro maestro se desactive, **entonces** no deberá poder
  usarse en documentos nuevos, pero deberá conservar su relación con los
  documentos históricos.
- **Cuando** un usuario sin permiso intente editar un dato maestro, **entonces**
  el sistema deberá denegar la operación y registrar el intento.

### Requirement: RF-ADM-02 — Indicadores financieros consolidados

El sistema deberá calcular los indicadores financieros del negocio a partir de
los documentos confirmados de todos los módulos.

#### Scenario: Criterios de aceptación

- **Cuando** un usuario autorizado consulte el panel financiero, **entonces**
  el sistema deberá mostrar como mínimo: ingresos cobrados, egresos imputados,
  saldo por cobrar, saldo por pagar y margen por proyecto.
- **Cuando** se calcule un indicador, **entonces** el resultado deberá poder
  rastrearse hasta los documentos confirmados que lo originan.
- **Cuando** un documento fuente se anule o corrija, **entonces** los
  indicadores siguientes deberán reflejar la corrección sin sobrescribir el
  histórico anterior.
- **Cuando** un usuario sin permiso financiero consulte el panel, **entonces**
  el sistema deberá ocultar los importes que no le correspondan.

### Requirement: RF-ADM-03 — KPIs operativos por rol y proyecto

El sistema deberá exponer KPIs operativos medibles por persona, equipo y
proyecto.

#### Scenario: Criterios de aceptación

- **Cuando** se configure un KPI (por ejemplo, tareas a tiempo, reprocesos de
  calidad, puntualidad de entregas o desviación de costos), **entonces** deberá
  definirse su fórmula, su periodo y su responsable.
- **Cuando** un responsable consulte sus KPIs, **entonces** solo deberá ver los
  indicadores de su ámbito autorizado.
- **Cuando** un KPI supere el umbral de alerta configurado, **entonces** el
  sistema deberá generar una notificación al responsable y a la dirección.
- **Cuando** se consulte un KPI histórico, **entonces** el valor mostrado
  deberá corresponder a los datos vigentes en ese periodo, no a un recálculo
  con datos posteriores.

### Requirement: RF-ADM-04 — Inventario y existencias consultables

El sistema deberá permitir consultar en todo momento la cantidad disponible,
reservada y pendiente de compra de cada material.

#### Scenario: Criterios de aceptación

- **Cuando** un usuario autorizado consulte un material, **entonces** el
  sistema deberá mostrar existencia disponible, cantidad reservada por
  proyecto y déficit pendiente de compra.
- **Cuando** dos proyectos consulten el mismo material simultáneamente,
  **entonces** ambos deberán ver la misma cifra consistente en ese momento.
- **Cuando** una consulta de inventario se use para decidir una compra,
  **entonces** la decisión deberá quedar vinculada a la solicitud generada.

### Requirement: RF-ADM-05 — Tareas transversales y recordatorios

El sistema deberá permitir crear tareas y recordatorios que no pertenezcan a
un único módulo operativo.

#### Scenario: Criterios de aceptación

- **Cuando** se cree una tarea transversal, **entonces** deberá tener
  responsable, fecha límite, proyecto o área asociada y criterio de cierre.
- **Cuando** una tarea transversal venza sin completarse, **entonces** el
  sistema deberá notificar al responsable y a su superior jerárquico
  configurado.
- **Cuando** una tarea se complete, **entonces** deberá registrarse quién la
  cerró, cuándo y con qué evidencia si aplica.
- **Cuando** se consulte la agenda de un usuario, **entonces** deberán
  aparecer sus tareas de todos los módulos ordenadas por fecha y prioridad.

### Requirement: RF-ADM-06 — Consultas y reclamos de clientes

El sistema deberá registrar cada consulta o reclamo de cliente con seguimiento
hasta su cierre.

#### Scenario: Criterios de aceptación

- **Cuando** se registre una consulta o reclamo, **entonces** deberá asociarse
  al cliente y, si aplica, al proyecto y documento relacionados.
- **Cuando** una consulta supere el tiempo de respuesta configurado,
  **entonces** el sistema deberá escalarla al responsable designado.
- **Cuando** una consulta se cierre, **entonces** deberá registrarse la
  solución, el responsable y la fecha; el cliente deberá poder ver el estado
  de su consulta desde el portal.
- **Cuando** un reclamo implique garantía, **entonces** deberá vincularse al
  registro de garantía correspondiente.

### Requirement: RF-ADM-07 — Presupuestos por área y proyecto

El sistema deberá permitir definir presupuestos y controlar el gasto contra
ellos.

#### Scenario: Criterios de aceptación

- **Cuando** se apruebe un presupuesto, **entonces** deberá indicar ámbito
  (área o proyecto), periodo, monto y responsable.
- **Cuando** el gasto acumulado alcance el umbral de alerta del presupuesto,
  **entonces** el sistema deberá notificar al responsable y al contador.
- **Cuando** el gasto supere el cien por ciento del presupuesto, **entonces**
  el sistema deberá exigir una ampliación aprobada para seguir imputando
  gastos al mismo.
- **Cuando** un presupuesto se amplíe, **entonces** deberá conservarse la
  versión anterior y la aprobación del cambio.

### Requirement: RF-ADM-08 — Registro de personal y nómina

El sistema deberá mantener el registro de personal y calcular los pagos del
periodo desde las horas y trabajos reportados y aprobados.

#### Scenario: Criterios de aceptación

- **Cuando** se registre una persona en el sistema, **entonces** deberá
  indicarse su rol, su relación con la empresa y su forma de pago aplicable.
- **Cuando** se cierre un periodo de nómina, **entonces** el cálculo deberá
  partir únicamente de reportes diarios y horas aprobadas por el responsable.
- **Cuando** una hora reportada sea rechazada o corregida después del cálculo,
  **entonces** el periodo deberá recalcularse o ajustarse con un movimiento
  explícito, sin sobrescribir el cierre anterior.
- **Cuando** se consulte un pago de nómina, **entonces** deberá poder
  rastrearse hasta los reportes y aprobaciones que lo originan.
- **[NECESITA ACLARACIÓN]** El alcance exacto de nómina (impuestos laborales,
  deducciones, anticipos) se definirá con el contador antes de implementar.

### Requirement: RF-ADM-09 — Mantenimientos programados y garantías

El sistema deberá registrar garantías entregadas y mantenimientos programados
con sus recordatorios.

#### Scenario: Criterios de aceptación

- **Cuando** se entregue un proyecto, **entonces** deberán registrarse las
  garantías aplicables con su alcance y fecha de vencimiento.
- **Cuando** se acerque el vencimiento de una garantía o la fecha de un
  mantenimiento programado, **entonces** el sistema deberá notificar al
  responsable con la antelación configurada.
- **Cuando** se ejecute un mantenimiento, **entonces** deberá registrarse la
  fecha, el responsable, las acciones y las evidencias, y deberá imputarse al
  proyecto o área correspondiente.
- **Cuando** un reclamo de garantía se resuelva, **entonces** el costo asociado
  deberá quedar imputado para su análisis posterior.

### Requirement: RF-ADM-10 — Presencia digital y portafolio público

El sistema deberá permitir publicar contenido público del negocio sin exponer
información confidencial.

#### Scenario: Criterios de aceptación

- **Cuando** la dirección autorice un proyecto para el portafolio, **entonces**
  su contenido público (imágenes y descripción) deberá poder publicarse en la
  presencia digital del negocio.
- **Cuando** un proyecto no esté autorizado para publicación, **entonces** el
  sistema deberá impedir que sus datos o imágenes aparezcan en el sitio
  público.
- **Cuando** un cliente solicite la retirada de imágenes de su proyecto,
  **entonces** la retirada deberá poder ejecutarse y quedar registrada.
- **Cuando** se publique contenido, **entonces** deberá registrarse quién lo
  autorizó y cuándo.

### Requirement: RF-ADM-11 — Operación multiusuario segura y concurrente

El sistema deberá permitir que múltiples usuarios registren transacciones y
consulten datos simultáneamente sin corromper la información.

#### Scenario: Criterios de aceptación

- **Cuando** dos usuarios operen sobre el mismo registro al mismo tiempo,
  **entonces** el sistema deberá resolver el conflicto sin pérdida silenciosa
  de datos y notificar al usuario afectado.
- **Cuando** el volumen de usuarios o proyectos crezca, **entonces** las
  operaciones habituales deberán mantener su comportamiento correcto sin
  intervención manual sobre los datos.
- **Cuando** se detecte un acceso no autorizado, **entonces** el sistema deberá
  denegarlo, registrarlo en la auditoría y aplicar los bloqueos definidos en
  SPEC01.
- **Cuando** el sistema esté bajo carga de varios usuarios concurrentes,
  **entonces** ninguna transacción confirmada deberá quedar en estado
  inconsistente ante una interrupción.

### Requirement: RF-ADM-12 — Precio de venta orientativo por costos reales

El sistema deberá poder sugerir precios de venta a partir del costo real
observado de materiales, maquinaria y mano de obra.

#### Scenario: Criterios de aceptación

- **Cuando** un vendedor prepare una cotización de un nicho con historial,
  **entonces** el sistema deberá poder mostrar el costo real promedio
  observado de partidas equivalentes.
- **Cuando** se calcule un precio orientativo, **entonces** deberá respetar el
  margen mínimo del nicho definido en SPEC02 y mostrar el desglose de costos
  utilizado.
- **Cuando** no exista historial suficiente, **entonces** el sistema deberá
  indicarlo explícitamente en lugar de sugerir un precio sin datos.

## Requisitos no funcionales

1. Todos los indicadores y KPIs deberán calcularse desde documentos
   confirmados; ningún panel mostrará datos editados a mano sin trazabilidad.
2. La operación multiusuario deberá mantener consistencia bajo concurrencia y
   ante interrupciones, conforme a la constitución del proyecto.
3. Los datos maestros deberán tener dueño responsable y cambios auditados.
4. La presencia digital deberá separar físicamente o lógicamente los datos
   públicos de los privados.
5. Los mensajes visibles estarán en español con códigos de error estables; los
   identificadores técnicos en inglés.
6. **[NECESITA ACLARACIÓN]** No están definidos el volumen objetivo de
   usuarios concurrentes ni los tiempos de respuesta aceptables por operación.
7. **[NECESITA ACLARACIÓN]** No está definida la retención histórica de KPIs y
   periodos de nómina.

## Casos límite

1. Un cliente existe a la vez como lead antiguo y como contacto de otro
   proyecto.
2. Dos proveedores comparten razón social parecida pero son entidades
   distintas.
3. Un material se desactiva mientras existen reservas activas sobre él.
4. Un KPI se consulta durante un recálculo masivo de costos.
5. Una tarea transversal queda huérfana cuando su responsable abandona la
   empresa.
6. Un reclamo se registra contra un proyecto ya cerrado financieramente.
7. Un presupuesto se agota exactamente en una operación multipartida.
8. Horas reportadas en dos proyectos distintos por la misma persona el mismo
   día.
9. Un periodo de nómina se cierra y luego llega una corrección de horas.
10. Una garantía vence el mismo día en que entra un reclamo.
11. Un proyecto autorizado para portafolio se cancela después de publicado.
12. Dos directivos editan simultáneamente el mismo presupuesto.
13. Una consulta de inventario devuelve cifras distintas a la reserva
    confirmada segundos antes por concurrencia.

## Fuera de alcance

1. Contabilidad fiscal externa y declaraciones ante autoridades.
2. Marketing automatizado, campañas publicitarias y gestión de redes sociales.
3. Comercio electrónico y ventas en línea directas.
4. Gestión de activos fijos y depreciación contable.
5. Telefonía, mensajería externa y correo masivo como canales propios.
6. Las reglas operativas de compras, producción, calidad y cobros, definidas
   en SPEC03, SPEC04 y SPEC05; esta especificación solo las consume como
   fuente de datos.

## Criterios de finalización

1. HU-ADM-01 a HU-ADM-08 tienen requisitos funcionales trazables.
2. Los datos maestros son la única fuente de referencia entre módulos.
3. Todo indicador mostrado puede rastrearse a documentos confirmados.
4. Las tareas, consultas, presupuestos, nómina, garantías y mantenimiento
   tienen responsables, estados y auditoría.
5. La operación concurrente está probada sin corrupción de datos.
6. La publicación pública está separada de los datos privados y sujeta a
   autorización.
7. Cada criterio de aceptación tiene pruebas automatizadas conforme a la
   constitución del proyecto.
8. Las dudas `[NECESITA ACLARACIÓN]` tienen decisión registrada antes del
   cierre.

## Dudas abiertas

1. **[NECESITA ACLARACIÓN]** ¿Qué KPIs concretos son prioritarios para la
   dirección en la primera versión?
2. **[NECESITA ACLARACIÓN]** ¿La nómina se calculará completa en el sistema o
   solo se preparará para un gestor externo?
3. **[NECESITA ACLARACIÓN]** ¿Qué forma de pago aplica a cada rol (salario
   fijo, por hora, por destajo)?
4. **[NECESITA ACLARACIÓN]** ¿Quién es el dueño de cada dato maestro y con qué
   frecuencia se depuran duplicados?
5. **[NECESITA ACLARACIÓN]** ¿Qué tiempo de respuesta y escalado aplica a
   consultas y reclamos?
6. **[NECESITA ACLARACIÓN]** ¿Qué garantías estándar se ofrecen por nicho y
   por cuánto tiempo?
7. **[NECESITA ACLARACIÓN]** ¿La presencia digital será un sitio propio del
   sistema o una integración con una web existente?
8. **[NECESITA ACLARACIÓN]** ¿Se requiere multiorganización o multisucursal en
   la primera versión?
