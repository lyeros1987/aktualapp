# SPEC03 — Compras, inventario, facturación de proveedores y subcontratistas

## Purpose

Abastecer cada proyecto con trazabilidad de materiales, compras, facturas,
subcontratas y despachos, controlando existencias, costos reales, desviaciones y
recepción segura en obra.

## Contexto y objetivo

El sistema debe convertir la lista de materiales aprobada en abastecimiento
trazable por proyecto. Debe controlar existencias, compras externas, órdenes a
proveedores, facturas y costos reales, además de coordinar subcontratas
especializadas y despachos seguros hacia la obra.

El objetivo es evitar compras duplicadas, comprobantes no autorizados, sobrecostos
no detectados, retrasos de subcontratas y daños durante la entrega.

## Usuarios

| Usuario | Necesidad principal |
|---|---|
| Comprador / Logístico | Verificar materiales, emitir compras y coordinar entregas. |
| Diseñador Técnico | Validar que la compra corresponda a la especificación técnica. |
| Contador | Revisar facturas, costos y comprobantes. |
| Project Manager | Controlar costos, fechas y desviaciones del proyecto. |
| Proveedor | Recibir solicitudes y entregar materiales o comprobantes. |
| Subcontratista | Ejecutar trabajos externos y reportar hitos. |
| Instalador / Delivery | Transportar y entregar elementos en obra. |
| Cliente / Encargado de obra | Recibir y firmar los materiales en sitio. |

## Historias de usuario

### HU-COM-01 — Solicitud automatizada de compras

Como comprador quiero recibir el BOM aprobado y consolidado por proyecto, proveedor
y tipo de insumo, para comprar solo los faltantes necesarios.

### HU-COM-02 — Órdenes de compra y facturas

Como comprador o contador quiero emitir órdenes de compra y registrar facturas
relacionadas, para conservar trazabilidad de cada egreso.

### HU-COM-03 — Costos y sobrecostos

Como Project Manager o contador quiero comparar costos reales con el presupuesto
congelado, para detectar desviaciones antes de terminar el proyecto.

### HU-SUB-01 — Subcontratistas especializados

Como comprador o Project Manager quiero coordinar órdenes de trabajo externas con
especificaciones y fechas, para integrar subcontratas sin retrasar la obra.

### HU-LOG-01 — Despacho y entrega

Como logístico o instalador quiero preparar, proteger, transportar y entregar los
elementos terminados, para evitar daños y conservar evidencia de recepción.

## Requirements

### Requirement: RF-COM-01 — Generación del consolidado de materiales

El sistema deberá generar solicitudes de materiales a partir del BOM rectificado y
aprobado para producción.

#### Scenario: Criterios de aceptación

- **Cuando** un proyecto alcance el estado aprobado para producción, **entonces** el
  sistema deberá generar el consolidado de materiales asociado a ese proyecto.
- **Cuando** se consulte el consolidado, **entonces** los materiales deberán estar
  agrupados por proveedor y tipo de insumo.
- **Cuando** un material no tenga especificación suficiente, **entonces** el sistema
  deberá impedir que se marque como listo para compra.
- **Cuando** el BOM cambie antes de emitir la compra, **entonces** el consolidado
  deberá reflejar la versión aprobada vigente.

### Requirement: RF-COM-02 — Reserva de inventario y déficit

El sistema deberá distinguir las cantidades disponibles internamente de las
cantidades que deben comprarse externamente.

#### Scenario: Criterios de aceptación

- **Cuando** un material del BOM tenga existencias suficientes, **entonces** el
  sistema deberá reservar la cantidad requerida para el proyecto.
- **Cuando** las existencias sean inferiores a la cantidad requerida, **entonces** el
  sistema deberá reservar lo disponible y calcular el déficit pendiente de compra.
- **Cuando** no exista inventario disponible, **entonces** el sistema deberá generar
  la necesidad de compra externa por la cantidad total requerida.
- **Cuando** una reserva sea cancelada o cambie el BOM, **entonces** la cantidad
  liberada deberá quedar disponible para las reglas de inventario aplicables.

### Requirement: RF-COM-03 — Validación de solicitud de materiales

El sistema deberá permitir que comprador, diseñador y el responsable de
producción validen conjuntamente la solicitud de materiales.

#### Scenario: Criterios de aceptación

- **Cuando** la solicitud esté completa, **entonces** comprador, diseñador y el
  responsable de producción asignado deberán poder registrar su aprobación.
- **Mientras** falte una de las aprobaciones obligatorias, **entonces** la solicitud
  no deberá considerarse autorizada para compra.
- **Cuando** una persona rechace la solicitud, **entonces** deberá registrar el
  motivo y la solicitud deberá quedar pendiente de revisión.

### Requirement: RF-COM-04 — Orden de compra

El sistema deberá permitir emitir una orden de compra vinculada a un proyecto y a
los materiales autorizados.

#### Scenario: Criterios de aceptación

- **Cuando** exista una solicitud autorizada con déficit de inventario, **entonces**
  el comprador deberá poder emitir una orden de compra.
- **Cuando** se emita una orden, **entonces** deberá conservar proveedor, proyecto,
  partidas, cantidades, precios acordados y fecha prevista.
- **Cuando** una orden no tenga proyecto o solicitud autorizada, **entonces** el
  sistema deberá impedir su emisión.
- **Cuando** una orden cambie después de emitida, **entonces** deberá conservarse el
  valor anterior y la persona responsable del cambio.

### Requirement: RF-COM-05 — Registro de factura o comprobante

El sistema deberá permitir registrar el comprobante recibido por materiales o
servicios.

#### Scenario: Criterios de aceptación

- **Cuando** se reciba una compra, **entonces** el comprador o contador deberá poder
  registrar número de factura, documento digitalizado, total e ítems recibidos.
- **Cuando** se registre una factura, **entonces** deberá vincularse a una orden de
  compra aprobada y a un proyecto.
- **Cuando** falte el documento, número o total obligatorio, **entonces** el sistema
  deberá impedir el registro como comprobante completo.
- **Cuando** una factura ya registrada se vuelva a presentar, **entonces** el sistema
  deberá advertir la posible duplicidad.

### Requirement: RF-COM-06 — Conciliación de factura con orden de compra

El sistema deberá comparar cantidades y precios de la factura con la orden de compra
correspondiente.

#### Scenario: Criterios de aceptación

- **Cuando** las cantidades y precios estén dentro de la tolerancia configurada,
  **entonces** la factura deberá poder continuar hacia su imputación.
- **Cuando** una diferencia supere la tolerancia permitida, **entonces** el sistema
  deberá generar un evento de variación de compra para revisión administrativa.
- **Cuando** una factura no coincida con una orden aprobada, **entonces** el sistema
  no deberá permitir imputarla como gasto autorizado y deberá identificarla como
  comprobante no autorizado.
- **Cuando** una factura sea rechazada, **entonces** deberá conservarse el motivo,
  la persona y la fecha de la decisión.

### Requirement: RF-COM-07 — Imputación de costos

El sistema deberá imputar los costos reales a las partidas y al proyecto
correspondiente.

#### Scenario: Criterios de aceptación

- **Cuando** una factura sea validada, **entonces** el costo real acumulado del
  proyecto deberá actualizarse.
- **Cuando** una factura incluya partidas de varios proyectos, **entonces** cada
  imputación deberá quedar separada y trazable.
- **Cuando** una factura sea anulada o corregida, **entonces** el sistema deberá
  conservar el registro original y reflejar la corrección como un nuevo evento.

### Requirement: RF-COM-08 — Alerta de sobrecosto

El sistema deberá comparar el costo real acumulado con el presupuesto congelado.

#### Scenario: Criterios de aceptación

- **Cuando** el costo real de una partida supere el costo estimado permitido,
  **entonces** el sistema deberá activar una alerta de sobrecosto.
- **Cuando** se active una alerta, **entonces** deberá notificarse al Project Manager
  y al Director General.
- **Mientras** exista una alerta activa, **cuando** se solicite una compra o cambio
  adicional que incremente el presupuesto, **entonces** el sistema deberá exigir
  un adendum o aprobación de cambio antes de autorizarla.
- **Cuando** el cliente apruebe y pague el cambio requerido, **entonces** las compras
  adicionales deberán poder continuar según el nuevo presupuesto autorizado.

### Requirement: RF-COM-09 — Orden de trabajo de subcontrata

El sistema deberá permitir coordinar trabajos externos de cristales, espejos,
mármoles traslúcidos con iluminación y herrería de gran escala.

#### Scenario: Criterios de aceptación

- **Cuando** se emita una orden de subcontrata, **entonces** deberá incluir proyecto,
  alcance, especificación técnica, costo pactado y fecha límite.
- **Cuando** el trabajo requiera planos de corte o interfaces técnicas, **entonces**
  la orden deberá exigir esos documentos antes de ser autorizada.
- **Cuando** el subcontratista actualice un hito, **entonces** el Project Manager
  deberá poder consultar el estado y su impacto en la fecha prevista.
- **Cuando** se reciba el trabajo, **entonces** deberá registrarse una ficha de
  conformidad antes de autorizar el pago correspondiente.

### Requirement: RF-COM-10 — Seguimiento de subcontrata

El sistema deberá conservar el avance y los compromisos de cada trabajo externo.

#### Scenario: Criterios de aceptación

- **Cuando** un hito pase a fabricación, prueba, listo para despacho o recepción,
  **entonces** deberá quedar registrado el estado y la fecha.
- **Cuando** un hito se retrase, **entonces** deberá calcularse su impacto sobre el
  cronograma y notificarse a los responsables.
- **Cuando** el control de calidad rechace la subcontrata, **entonces** el pago no
  deberá quedar autorizado y deberá registrarse el motivo.

### Requirement: RF-LOG-01 — Preparación del despacho

El sistema deberá generar una hoja de despacho y una lista de protección para los
elementos que saldrán del taller.

#### Scenario: Criterios de aceptación

- **Cuando** un conjunto de elementos esté listo para despacho, **entonces** el
  instalador deberá poder consultar la hoja de ruta y los elementos incluidos.
- **Cuando** se prepare el vehículo, **entonces** deberán confirmarse las medidas de
  protección aplicables, incluido emplaye, esquineros, mantas y fijación de
  iluminación.
- **Cuando** una protección obligatoria no esté confirmada, **entonces** el despacho
  no deberá quedar listo para salida.
- **Cuando** la protección sea confirmada, **entonces** deberán adjuntarse las
  evidencias fotográficas requeridas.

### Requirement: RF-LOG-02 — Transporte y recepción en sitio

El sistema deberá registrar la salida, el tránsito y la recepción de los elementos.

#### Scenario: Criterios de aceptación

- **Cuando** el vehículo inicie el viaje, **entonces** el pedido deberá pasar a
  tránsito a sitio y deberá notificarse al cliente la hora estimada disponible.
- **Cuando** el equipo llegue a la propiedad, **entonces** deberá poder registrar la
  descarga y cualquier incidencia.
- **Cuando** la entrega sea aceptada, **entonces** el cliente o encargado deberá
  poder firmar la recepción de materiales en sitio.
- **Cuando** la recepción sea rechazada o incompleta, **entonces** deberá conservarse
  el motivo, los elementos afectados y la evidencia correspondiente.

## Requisitos no funcionales

1. Cada compra, factura, reserva, subcontrata y entrega deberá poder relacionarse
   con un único proyecto o con una distribución explícita entre proyectos.
2. Las cantidades, unidades, costos y diferencias deberán conservar suficiente
   precisión para evitar desviaciones por redondeo.
3. Las imputaciones financieras, reservas y cambios de estado que deban ser
   indivisibles deberán conservar consistencia ante interrupciones.
4. Los comprobantes, fotografías, firmas y fichas de conformidad deberán conservar
   su relación con la operación que justifican.
5. Los mensajes de rechazo, variación, sobrecosto y entrega deberán estar en español
   y tener códigos estables.
6. Todas las operaciones sensibles deberán quedar auditadas según la constitución.
7. **[NECESITA ACLARACIÓN]** No están definidos los tiempos máximos de notificación,
   sincronización de inventario ni actualización de costos.

## Casos límite

1. Dos proyectos reservan simultáneamente el mismo material.
2. El inventario disponible cambia después de generar una reserva.
3. Una reserva supera la existencia disponible por una actualización concurrente.
4. Un BOM aprobado cambia mientras existe una orden de compra abierta.
5. Una factura corresponde a varias órdenes o proyectos.
6. La factura tiene partidas parciales, impuestos o descuentos distintos a la orden.
7. Se recibe una factura duplicada con distinto archivo.
8. Una orden se cancela después de recibir materiales.
9. Una factura supera la tolerancia por redondeo.
10. Una compra no autorizada se presenta sin orden de compra.
11. Un proveedor entrega menos, más o distintos materiales que los ordenados.
12. Un sobrecosto se corrige posteriormente mediante crédito o devolución.
13. Un cliente no paga el adendum aprobado.
14. Una subcontrata pierde la fecha límite o cambia el alcance.
15. Una subcontrata se recibe parcialmente y con defectos.
16. La protección se confirma, pero las fotografías no se pueden cargar.
17. La entrega se realiza parcialmente o en una dirección modificada.
18. El cliente no está presente para firmar la recepción.
19. El material llega dañado durante el transporte.
20. La notificación de tránsito no se entrega al cliente.

## Fuera de alcance

1. Definición del catálogo completo de proveedores.
2. Contabilidad fiscal externa al registro operativo de compras y costos.
3. Gestión de nómina o pagos de salarios.
4. Optimización automática de rutas de transporte.
5. Contratación jurídica y evaluación legal de subcontratistas.
6. Fabricación, inspección final de taller y secuencia constructiva, que pertenecen
   al módulo de producción y ejecución en obra.

## Criterios de finalización

1. HU-COM-01 a HU-COM-03, HU-SUB-01 y HU-LOG-01 tienen requisitos trazables.
2. La relación entre BOM, reserva, compra, factura, costo, subcontrata y entrega
   queda definida.
3. Las variaciones, sobrecostos, rechazos y excepciones tienen criterios
   verificables.
4. Los registros de costos y compras no sobrescriben la historia financiera.
5. Todos los criterios de aceptación cuentan con pruebas automatizadas y de
   regresión conforme a la constitución del proyecto.
6. Las operaciones de compra y pago no pueden continuar cuando falta una
   autorización obligatoria.

## Dudas abiertas

1. **[NECESITA ACLARACIÓN]** ¿La tolerancia de diferencia de facturas es 2 %, 5 %
   u otro valor según el tipo de compra?
2. **[NECESITA ACLARACIÓN]** ¿La tolerancia se calcula por partida, por factura o
   por orden completa?
3. **[NECESITA ACLARACIÓN]** ¿Cuál es la fuente oficial de existencias y quién puede
   corregir un inventario?
4. **[NECESITA ACLARACIÓN]** ¿Se permiten reservas parciales y por cuánto tiempo?
5. **[NECESITA ACLARACIÓN]** ¿Qué estados exactos puede tener una orden de compra?
6. **[NECESITA ACLARACIÓN]** ¿Qué datos convierten una factura en comprobante fiscal
   válido para el negocio?
7. **[NECESITA ACLARACIÓN]** ¿Qué costos se incluyen en el presupuesto congelado y
   en el costo real acumulado?
8. **[NECESITA ACLARACIÓN]** ¿Quién puede aprobar un sobrecosto o un adendum?
9. **[NECESITA ACLARACIÓN]** ¿Qué evidencias son obligatorias para cada tipo de
   subcontrata?
10. **[NECESITA ACLARACIÓN]** ¿Qué ocurre con materiales devueltos, dañados o
    sobrantes?
11. **[NECESITA ACLARACIÓN]** ¿Qué ventanas horarias y datos de ubicación se deben
    comunicar al cliente?
