# tasks.md — Plan de tareas maestro

**Versión:** 1.0
**Fuentes:** `plan.md` v1.1 y `openspec/specs/spec01..spec06`
**Cobertura:** 59 requisitos funcionales (RF)

## Cómo se usa este fichero

1. **El orden del fichero es el orden de dependencia.** No empieces una tarea
   con prerequisitos sin completar, aunque estén en otra fase.
2. **Una tarea = un cambio pequeño** (idealmente un commit/PR). El mensaje del
   commit referencia la tarea y los RF: `T-024 (RF-SAL-04): ...`.
3. Al marcar `- [x]`, la línea **Hecho cuando** debe ser demostrable (prueba
   automatizada, validación o artefacto citado en ella).
4. Al iniciar la implementación, cada fase se vuelca en un cambio OpenSpec
   (`openspec/changes/<fase>/tasks.md`) sin renumerar las tareas.
5. Ninguna tarea de código existe sin su RF en la spec correspondiente
   (constitución, principio 2).

**Bloqueo global:** T-001 y T-002 condicionan los umbrales y términos usados
por muchas tareas (márgenes → T-024; tolerancias → T-028; tolerancia de
facturas → T-042; anticipo → T-039/T-064; financiamiento → T-033; nómina →
T-075; retenciones → T-016).

---

## Fase 0 — Preparación

- [x] **T-001 · Decidir las dudas abiertas de las specs**
  Registrar en cada spec la decisión de todo `[NECESITA ACLARACIÓN]` (márgenes
  por nicho, tolerancias, políticas de anticipo, sesiones, financiamiento,
  impuestos, nómina, retenciones).
  - RF: habilita todos los RF con dudas abiertas (spec01–spec06).
  - Hecho cuando: las 6 specs no contienen ningún `[NECESITA ACLARACIÓN]` sin
    decisión escrita en el propio documento y `openspec validate --specs` pasa
    con 0 errores.

- [x] **T-002 · Glosario de dominio**
  Estados, roles, nichos, unidades, monedas, etapas (Frame/Forrado/Finishero)
  y códigos de error estables, en un único documento.
  - RF: transversal (mensajes en español con códigos estables, constitución 10).
  - Hecho cuando: el glosario define cada término de estado/rol/nicho/unidad
    usado en las 6 specs y ninguna spec usa un término ausente del glosario.

- [ ] **T-003 · Esqueleto del monolito modular + tooling**
  Estructura de carpetas según `plan.md` §4 (núcleo / módulos de negocio /
  adaptadores) con pytest y ruff configurados.
  - RF: ninguno (infraestructura).
  - Hecho cuando: `ruff check .` y `pytest` ejecutan en verde sobre la suite
    vacía y el árbol de directorios refleja los módulos de `plan.md` §4.

- [ ] **T-004 · Tipos de valor comunes del dominio**
  Money (decimal + moneda), Quantity (unidad + factor de conversión),
  UtcDateTime, VersionRef y ErrorCode; sin floats para dinero.
  - RF: RNF de precisión de spec02, spec03 y spec05.
  - Hecho cuando: pruebas unitarias demuestran redondeo exacto de Money,
    conversión de unidades de Quantity y normalización a UTC, sin floats.

- [ ] **T-005 · Reloj inyectable y adaptadores falsos**
  Puerto de tiempo, notificaciones y almacenamiento de evidencias con dobles
  de prueba verificables.
  - RF: soporte a RF-IAM-02, RF-LOG-01, RF-CAL-03 (determinismo).
  - Hecho cuando: dos ejecuciones idénticas de la suite producen los mismos
    resultados y ninguna prueba usa reloj real, red real ni disco no temporal.

- [ ] **T-006 · Outbox transaccional**
  Eventos de auditoría y notificaciones se escriben en la misma transacción
  que el cambio de negocio; un worker interno los procesa con reintentos.
  - RF: soporte a RF-IAM-07 y a todos los cambios de estado con notificación.
  - Hecho cuando: una prueba demuestra que al revertir la transacción no queda
    evento persistido y al confirmarla el evento se procesa exactamente una vez.

- [ ] **T-007 · Migraciones versionadas + base de pruebas**
  Esquema inicial vacío con migraciones reproducibles; la suite de integración
  se ejecuta contra PostgreSQL real.
  - RF: constitución 8 (datos persistentes y migrables).
  - Hecho cuando: migrar desde una base vacía hasta la última versión termina
    sin errores y las pruebas de integración corren contra esa base.

---

## Fase 1 — Identidad, proyecto y datos maestros mínimos (SPEC01)

- [ ] **T-008 · Datos maestros mínimos**
  Entidades Customer, Supplier, Material y Contact con identificador interno
  estable, código humano único y baja lógica.
  - RF: RF-ADM-01 (parcial; se completa en T-068).
  - Hecho cuando: la restricción de unicidad impide duplicados exactos, la baja
    lógica impide nuevos usos sin romper referencias históricas, y hay prueba
    de integración de ambos comportamientos.

- [ ] **T-009 · Usuarios, roles base y roles adicionales**
  Catálogo de los 10 roles base + alta de roles operativos adicionales
  (ayudante, artista, operador de máquina, supervisor) con permisos explícitos.
  - RF: RF-IAM-04.
  - Hecho cuando: crear un usuario interno sin rol válido se rechaza y
    registrar un rol adicional exige definir permisos y ámbito antes de
    asignarlo (pruebas de ambos caminos).

- [ ] **T-010 · Inicio de sesión y creación de sesión**
  Login con credenciales válidas → sesión con expiración máxima de 8 horas y
  registro de persona, fecha UTC e IP.
  - RF: RF-IAM-01.
  - Hecho cuando: los escenarios EARS de RF-IAM-01 tienen pruebas
    automatizadas en verde, incluida la denegación de operaciones protegidas
    sin sesión.

- [ ] **T-011 · Bloqueo por intentos fallidos**
  Tres fallos consecutivos → control; cuarto fallo → bloqueo temporal de 15
  minutos según la política decidida en T-001.
  - RF: RF-IAM-02.
  - Hecho cuando: con reloj inyectable, una prueba demuestra que durante el
    bloqueo se rechaza incluso la contraseña válida y que al expirar el plazo
    el acceso vuelve a estar disponible.

- [ ] **T-012 · Expiración, cierre y revocación de sesiones**
  Sesión expirada, cerrada o revocada (cambio de permisos o acción
  administrativa) no puede operar.
  - RF: RF-IAM-03.
  - Hecho cuando: pruebas cubren los tres caminos de rechazo y la revocación
    por cambio de rol/membresía surte efecto en la siguiente operación.

- [ ] **T-013 · Project y ProjectMembership**
  Entidad Project (cliente, nicho, estado) y membresías con usuario, rol,
  ámbito y vigencia.
  - RF: RF-IAM-05 (base).
  - Hecho cuando: una membresía vigente otorga el ámbito definido y retirar o
    expirar la membresía elimina el acceso en consultas siguientes (prueba).

- [ ] **T-014 · Autorización central por rol y proyecto**
  Política de autorización evaluada en cada caso de uso (no en pantalla):
  rol + proyecto + acción + vigencia + NDA.
  - RF: RF-IAM-05, RF-IAM-09.
  - Hecho cuando: pruebas demuestran que un carpintero no lee costos ni cobros,
    que un identificador de proyecto no autorizado no revela datos ni
    existencia, y que la descarga fuera de ámbito se deniega igual que la
    lectura.

- [ ] **T-015 · Acuerdos de confidencialidad (NDA)**
  Documento versionado por tipo de acuerdo; lectura, aceptación y firma con
  evidencia (identidad, UTC, IP, versión); bloqueo de datos protegidos sin
    firma vigente.
  - RF: RF-IAM-06.
  - Hecho cuando: un externo sin firma no puede aceptar asignación ni ver la
    dirección del cliente, y la firma registrada conserva los cinco datos de
    evidencia (pruebas).

- [ ] **T-016 · Registro de auditoría inmutable**
  AuditEntry append-only con actor, rol, proyecto, entidad, operación, valor
  anterior/nuevo, UTC, IP y correlación; consulta filtrada por permisos.
  - RF: RF-IAM-07.
  - Hecho cuando: un cambio de estado sensible genera su entrada completa y
    ninguna operación normal puede modificarla ni eliminarla (prueba que
    intenta ambas y falla).

- [ ] **T-017 · Portal del cliente con acceso temporal**
  Invitación única vinculada a identidad y proyecto, con expiración y
  revocación según T-001.
  - RF: RF-IAM-08 (acceso).
  - Hecho cuando: token válido muestra solo los documentos de su proyecto;
    token expirado, revocado o de otro cliente se rechaza (pruebas de los
    cuatro casos).

- [ ] **T-018 · Aprobación y rectificación desde el portal**
  El cliente aprueba con firma digital o solicita rectificación; ambos caminos
  actualizan el estado del proyecto y notifican a los responsables.
  - RF: RF-IAM-08 (decisión).
  - Hecho cuando: aprobar firma y mueve el proyecto al estado de aprobación con
    notificación a PM y producción; rectificar conserva la solicitud y notifica
    (pruebas).

- [ ] **T-019 · Aceptación SPEC01 completa**
  Suite EARS de RF-IAM-01 a RF-IAM-09 + pruebas de abuso (IDOR, sesión
  revocada, NDA ausente, token reenviado).
  - RF: RF-IAM-01 … RF-IAM-09.
  - Hecho cuando: cada criterio EARS de spec01 tiene al menos una prueba
    automatizada en verde y la matriz RF↔prueba de la spec está completa.

---

## Fase 2 — Ventas, cotización e ingeniería (SPEC02)

- [ ] **T-020 · Registro de lead**
  Datos obligatorios, nicho obligatorio, canal de origen (lista, anuncio
  digital, referencia, otro) y advertencia de duplicidad.
  - RF: RF-SAL-01.
  - Hecho cuando: un lead sin nicho o sin canal se rechaza con mensaje en
    español y código estable; datos coincidentes con lead existente disparan
    advertencia previa al alta.

- [ ] **T-021 · Clasificación por nicho y enrutado**
  Los cuatro nichos asocian su flujo de requerimientos; umbral comercial y
  elegibilidad de financiamiento residencial.
  - RF: RF-SAL-02.
  - Hecho cuando: una prueba parametrizada recorre los 4 nichos y verifica que
    cada uno activa su flujo, y que un proyecto comercial sobre el umbral queda
    marcado para tratamiento logístico ampliado.

- [ ] **T-022 · Cotización versionada**
  Partidas de materiales, mano de obra y subcontratas con precio de venta;
  cada cambio genera una versión nueva conservando la anterior.
  - RF: RF-SAL-03.
  - Hecho cuando: modificar una partida crea una versión nueva con la anterior
    consultable, y una cotización sin costos completos no puede marcarse lista
    para emisión.

- [ ] **T-023 · Cálculo de margen y bloqueos aritméticos**
  Fórmula de la spec con tipos Money; precio cero o margen no calculable
  bloquean la emisión.
  - RF: RF-SAL-03.
  - Hecho cuando: pruebas con valores límite (precio 0, costos 0, redondeos)
    verifican la fórmula exacta y el bloqueo con motivo registrado.

- [ ] **T-024 · Validación de rentabilidad por nicho + excepción**
  Comparación contra el margen mínimo decidido en T-001; bloqueo de envío;
  excepción aprobada por dirección con registro completo.
  - RF: RF-SAL-04.
  - Hecho cuando: margen bajo bloquea el envío; la excepción aprobada registra
    persona, fecha, motivo y versión y habilita el envío; la excepción
    rechazada mantiene el bloqueo (tres pruebas).

- [ ] **T-025 · Aprobación y congelación de la cotización**
  Aceptación del cliente → estado de espera de rectificación; precio congelado;
  cambios posteriores marcados como pendientes de aprobación.
  - RF: RF-SAL-05.
  - Hecho cuando: tras la aceptación, intentar modificar el precio se rechaza y
    un cambio de alcance queda identificado como pendiente de aprobación
    (pruebas).

- [ ] **T-026 · Ficha estructurada de requerimientos (BOM inicial)**
  Materiales con código/acabado/cantidad/unidad, circuitos LED con voltaje
    12V o 24V, subcontratas vinculadas a partida; envío a revisión con versión
    vista por el cliente.
  - RF: RF-SAL-06.
  - Hecho cuando: un elemento LED sin voltaje deja la ficha incompleta, una
    subcontrata sin partida vinculada se rechaza, y el envío a revisión congela
    la versión mostrada (pruebas).

- [ ] **T-027 · Captura de medidas en sitio**
  Cotas, tomacorrientes, plomos, accesos e interferencias vinculados al
    proyecto y a la versión de diseño comparada.
  - RF: RF-SAL-07.
  - Hecho cuando: cada medida registra la versión de diseño contra la que se
    comparó y la falta de una medida obligatoria impide liberar el proyecto.

- [ ] **T-028 · Tolerancias, desviación técnica y firmas del levantamiento**
  Variación fuera de tolerancia (valores de T-001) exige modificación de plano
    o desviación documentada; firmas de medidor y cliente → estado "medidas
    rectificadas y validadas".
  - RF: RF-SAL-07.
  - Hecho cuando: pruebas cubren variación dentro/fuera de tolerancia,
    desviación documentada, y que sin ambas firmas el proyecto no queda
    liberado para producción.

- [ ] **T-029 · Puntos críticos: registro y bloqueo**
  Registro con riesgo y responsable; bloqueo de las acciones afectadas según
    severidad (decisión de T-001).
  - RF: RF-SAL-08.
  - Hecho cuando: con un punto crítico abierto, intentar generar la operación
    de producción afectada se rechaza con mensaje y código específicos.

- [ ] **T-030 · Resolución de puntos críticos**
  Solución técnica aprobada por responsables y cliente → estado resuelto;
  cambios de materiales/mano de obra/alcance actualizan la información
    económica pendiente de aprobación.
  - RF: RF-SAL-08.
  - Hecho cuando: resolver sin aprobación registrada no cambia el estado y una
    solución que cambia costos genera la actualización económica (pruebas).

- [ ] **T-031 · Máquina de estados comercial del proyecto + notificaciones**
  Transiciones nombradas con precondiciones; cada cambio registra estado
    anterior/nuevo, responsable y UTC, y crea notificaciones pendientes.
  - RF: RF-SAL-09.
  - Hecho cuando: una transición ilegal se rechaza, cada transición legal
    audita los cuatro datos y genera la notificación pendiente (prueba por
    transición definida en el glosario).

- [ ] **T-032 · Seguimiento comercial sistemático**
  Interacciones (llamada, visita, mensaje, reunión) asociadas a lead/proyecto;
    recordatorio por falta de seguimiento en plazo; motivo obligatorio al
    perder.
  - RF: RF-SAL-10.
  - Hecho cuando: una oportunidad sin interacción en el plazo configurado
    genera recordatorio al vendedor y perderla exige motivo registrado
    (pruebas con reloj inyectable).

- [ ] **T-033 · Financiamiento al cliente**
  Mostrar opciones disponibles por perfil y reflejar el plan de pagos elegido
    en la cotización sin alterar el precio base aprobado.
  - RF: RF-SAL-10.
  - Hecho cuando: elegir financiamiento genera el plan de pagos en la
    cotización y el precio base permanece idéntico a la versión aprobada
    (prueba).

- [ ] **T-034 · Aceptación SPEC02 completa**
  Suite EARS de RF-SAL-01 a RF-SAL-10.
  - RF: RF-SAL-01 … RF-SAL-10.
  - Hecho cuando: cada criterio EARS de spec02 tiene al menos una prueba en
    verde y la matriz RF↔prueba está completa.

---

## Fase 3 — Compras y abastecimiento (SPEC03 + compuerta de anticipo)

- [ ] **T-035 · Existencias y libro de movimientos de stock**
  Saldo por material y almacén reconstruible desde movimientos append-only
    (entrada, salida, ajuste, devolución).
  - RF: RF-COM-02 (base).
  - Hecho cuando: una prueba de reconstrucción demuestra que el saldo mostrado
    equivale a la suma del libro y que ningún movimiento se sobrescribe.

- [ ] **T-036 · Reservas transaccionales**
  StockReservation con estado (parcial, completa, consumida, cancelada),
    proyecto y documento origen; reserva y liberación en una transacción.
  - RF: RF-COM-02.
  - Hecho cuando: dos reservas concurrentes sobre el mismo material no
    sobreasignan existencia (prueba de concurrencia en PostgreSQL) y cancelar
    la reserva o cambiar el BOM libera la cantidad.

- [ ] **T-037 · Consolidado de materiales desde el BOM aprobado**
  Generación al alcanzar el estado aprobado-para-producción, agrupada por
    proveedor y tipo de insumo, sobre la versión vigente del BOM.
  - RF: RF-COM-01.
  - Hecho cuando: un material sin especificación suficiente no puede marcarse
    listo para compra y cambiar el BOM antes de comprar actualiza el
    consolidado a la versión aprobada vigente (pruebas).

- [ ] **T-038 · Validación conjunta de la solicitud de materiales**
  Aprobaciones de comprador, diseñador y responsable de producción; rechazo
    motivado que deja la solicitud pendiente de revisión.
  - RF: RF-COM-03.
  - Hecho cuando: sin las tres aprobaciones obligatorias la solicitud no queda
    autorizada y un rechazo registra motivo y estado pendiente (pruebas).

- [ ] **T-039 · Compuerta financiera mínima (anticipo)**
  Hito inicial con estado de pago; compras y producción bloqueadas mientras no
    esté PAGADO; mensaje con código de regla.
  - RF: RF-CNT-01 (mínimo), RF-CNT-06 (parcial; se completa en T-064).
  - Hecho cuando: con anticipo pendiente o parcial, autorizar compra u orden de
    taller se rechaza con código estable, y al pasar a PAGADO la autorización
    funciona (pruebas).

- [ ] **T-040 · Orden de compra**
  Emisión vinculada a proyecto y solicitud autorizada con déficit; conserva
    proveedor, partidas, cantidades, precios y fecha prevista; cambios con
    histórico.
  - RF: RF-COM-04.
  - Hecho cuando: emitir sin solicitud autorizada o sin proyecto se rechaza y
    modificar una orden emitida conserva valor anterior y responsable del
    cambio (pruebas).

- [ ] **T-041 · Registro de factura o comprobante de proveedor**
  Número, documento digitalizado, total e ítems obligatorios; vínculo a orden
    aprobada y proyecto; advertencia de duplicidad.
  - RF: RF-COM-05.
  - Hecho cuando: un comprobante incompleto no se registra como válido y
    re-presentar una factura existente dispara la advertencia (pruebas).

- [ ] **T-042 · Conciliación factura ↔ orden de compra**
  Comparación de cantidades y precios contra la tolerancia configurada
    (decisión de T-001); variación fuera de tolerancia genera evento de
    revisión; factura sin orden aprobada queda como comprobante no autorizado.
  - RF: RF-COM-06.
  - Hecho cuando: pruebas cubren dentro de tolerancia, fuera de tolerancia
    (evento generado), sin orden (no autorizado) y rechazo con motivo, persona
    y fecha.

- [ ] **T-043 · Imputación de costos reales**
  CostEvent por factura validada con distribución por partida y proyecto;
  anulaciones/correcciones como nuevos eventos sin sobrescribir.
  - RF: RF-COM-07.
  - Hecho cuando: validar una factura actualiza el costo real acumulado del
    proyecto, una factura multi-proyecto se distribuye por línea, y anular
    conserva el registro original más el evento correctivo (pruebas).

- [ ] **T-044 · Alerta de sobrecosto y adendum**
  Comparación costo real vs. estimado permitido por partida; alerta notifica a
    PM y Dirección; con alerta activa, compras adicionales exigen adendum o
    aprobación de cambio.
  - RF: RF-COM-08.
  - Hecho cuando: superar el estimado genera la alerta con notificaciones y
    autorizar una compra adicional sin adendum aprobado se rechaza (pruebas).

- [ ] **T-045 · Orden de trabajo de subcontrata**
  Alcance, especificación técnica, costo pactado, fecha límite y planos de
    corte/interfaces obligatorios cuando aplique.
  - RF: RF-COM-09.
  - Hecho cuando: una orden que requiere planos y no los tiene no puede
    autorizarse y todos los campos obligatorios quedan registrados (prueba).

- [ ] **T-046 · Seguimiento de subcontrata y ficha de conformidad**
  Hitos con estado y fecha; retraso calcula impacto en cronograma y notifica;
    recepción con ficha de conformidad; rechazo de calidad bloquea el pago.
  - RF: RF-COM-09, RF-COM-10.
  - Hecho cuando: sin ficha de conformidad el pago no queda autorizado, un
    retraso registra impacto y notificación, y el rechazo conserva el motivo
    (pruebas).

- [ ] **T-047 · Aceptación SPEC03 (compras) completa**
  Suite EARS de RF-COM-01 a RF-COM-10.
  - RF: RF-COM-01 … RF-COM-10.
  - Hecho cuando: cada criterio EARS de la parte de compras de spec03 tiene al
    menos una prueba en verde y la matriz RF↔prueba está completa.

---

## Fase 4 — Logística, producción y calidad (SPEC03 logística + SPEC04)

- [ ] **T-048 · Preparación del despacho**
  Hoja de ruta con elementos, confirmación obligatoria de protecciones
    (emplaye, esquineros, mantas, fijación de iluminación) y evidencias
    fotográficas.
  - RF: RF-LOG-01.
  - Hecho cuando: sin todas las protecciones confirmadas con fotos adjuntas el
    despacho no pasa a "listo para salida" (prueba).

- [ ] **T-049 · Transporte y recepción en sitio**
  Salida → tránsito con notificación de hora estimada al cliente; recepción
    firmada por cliente o encargado; rechazo o recepción incompleta con motivo,
    elementos afectados y evidencia.
  - RF: RF-LOG-02.
  - Hecho cuando: la recepción aceptada conserva la firma y el rechazo conserva
    motivo y evidencia, y la notificación de tránsito queda registrada en el
    outbox (pruebas).

- [ ] **T-050 · Orden de trabajo de taller**
  Despiece, guías de ensamble y especificaciones de la versión rectificada y
    aprobada; orden sin plano obligatorio no queda lista para fabricación.
  - RF: RF-PRD-01.
  - Hecho cuando: una orden sin especificación obligatoria no puede iniciar
    fabricación y al cambiar el diseño la orden identifica la versión vigente a
    usar (pruebas).

- [ ] **T-051 · Validación de iluminación LED**
  Voltaje 12V/24V indicado en la orden; confirmación del operador; discrepancia
    con el diseño impide finalizar; prueba de iluminación fallida → reproceso.
  - RF: RF-PRD-02.
  - Hecho cuando: registrar un voltaje distinto al de la especificación bloquea
    la finalización de la tarea y una prueba fallida deja el elemento pendiente
    de reproceso, nunca liberado (pruebas).

- [ ] **T-052 · Secuencia obligatoria de tres etapas (pladur/shirrock)**
  Frame → Forrado → Finishero, cada una con aprobación del PM y evidencia antes
    de habilitar la siguiente; reapertura condiciona a las dependientes.
  - RF: RF-PRD-03.
  - Hecho cuando: intentar registrar Forrado sin Frame aprobada (y Finishero
    sin Forrado) se rechaza, y reabrir una etapa aprobada bloquea las
    posteriores hasta nueva aprobación (pruebas).

- [ ] **T-053 · Tablero de tareas del proyecto**
  Tareas con responsable ejecutor, tiempo estimado, prioridades, responsables
    directos e indirectos; desviación al vencer; reasignación con histórico;
    vista de jornada limitada a tareas propias.
  - RF: RF-PRD-04.
  - Hecho cuando: una tarea vencida sin completar se marca como desviación y
    notifica al PM, la reasignación conserva responsable anterior y motivo, y
    un trabajador solo ve sus tareas (pruebas).

- [ ] **T-054 · Inspección de calidad de taller**
  Checklist obligatorio (dimensiones/escuadras/cantos, acabados, iluminación
    cuando aplique, limpieza total) antes de liberar cualquier elemento.
  - RF: RF-CAL-01.
  - Hecho cuando: un punto rechazado envía el elemento a reproceso con
    notificación y un elemento aprobado que vuelve a modificarse exige nueva
    inspección (pruebas).

- [ ] **T-055 · Evidencia y liberación de calidad**
  Inspección conserva inspector, UTC, resultado, observaciones y evidencias;
    solo la aprobación completa habilita "aprobado para despacho".
  - RF: RF-CAL-02.
  - Hecho cuando: con un rechazo activo no puede emitirse confirmación de
    calidad y la aprobación completa identifica el elemento para despacho
    (pruebas).

- [ ] **T-056 · Reporte diario de obra**
  Horas, actividades y proyecto; fotografías obligatorias del área limpia;
    confirmaciones de políticas; aprobación/devolución del PM; horas aprobadas
    imputadas al costo de mano de obra.
  - RF: RF-CAL-03.
  - Hecho cuando: un reporte sin fotos o sin confirmaciones queda incompleto, y
    solo tras la aprobación del PM las horas se imputan al costo del proyecto
    (pruebas).

- [ ] **T-057 · Cumplimiento de políticas de campo**
  Confirmaciones obligatorias; incumplimiento declarado registra política,
    responsable, fecha y observación; evidencia rechazada devuelve el reporte a
    pendiente de corrección.
  - RF: RF-CAL-04.
  - Hecho cuando: faltar una confirmación impide completar el reporte y
    declarar un incumplimiento deja el registro completo auditable (pruebas).

- [ ] **T-058 · Aceptación SPEC03 (logística) + SPEC04 completa**
  Suite EARS de RF-LOG-01 a RF-LOG-02 y RF-PRD-01 a RF-PRD-04 y RF-CAL-01 a
    RF-CAL-04.
  - RF: RF-LOG-01 … RF-LOG-02, RF-PRD-01 … RF-PRD-04, RF-CAL-01 … RF-CAL-04.
  - Hecho cuando: cada criterio EARS de esas specs tiene al menos una prueba
    en verde y las matrices RF↔prueba están completas.

---

## Fase 5 — Cobros y cierre financiero (SPEC05)

- [ ] **T-059 · Plan de cobro completo**
  Hitos inicial/intermedio/final o N subdivisiones por entregables en
    proyectos comerciales; suma exactamente igual al 100 % del contrato;
    cambios con versión anterior y autorización.
  - RF: RF-CNT-01.
  - Hecho cuando: un plan que no suma 100 % no puede aprobarse (incluido el
    caso de redondeo) y modificar un plan aprobado conserva versión anterior y
    autorización (pruebas).

- [ ] **T-060 · Emisión de hitos y comprobantes**
  Emisión con proyecto, importe, porcentaje, fecha prevista y entregable;
    estado "cobro emitido"; comprobante asociado a hito y contrato.
  - RF: RF-CNT-02.
  - Hecho cuando: emitir sin plan aprobado o sin importe calculado se rechaza y
    el comprobante generado queda vinculado a hito y contrato (pruebas).

- [ ] **T-061 · Pagos parciales y totales**
  Actualización de monto pagado y saldo; estados pagado / parcialmente pagado;
    sobrepago según política de T-001; rechazo o reversión no deja saldo como
    cobrado.
  - RF: RF-CNT-03.
  - Hecho cuando: cada escenario EARS de RF-CNT-03 tiene prueba en verde,
    incluida la reversión que restaura el saldo pendiente.

- [ ] **T-062 · Idempotencia de cobros**
  Clave de idempotencia: repetición con datos iguales devuelve el resultado
    original; con datos distintos rechaza y registra la inconsistencia.
  - RF: RF-CNT-04.
  - Hecho cuando: una prueba de concurrencia con 100 reintentos simultáneos del
    mismo cobro registra exactamente un pago y la variante con datos distintos
    queda rechazada con registro.

- [ ] **T-063 · Impuestos y descuentos desglosados**
  Base, descuentos, impuestos, total y saldo por separado; regla fiscal vigente
    al emitir; comprobantes históricos inalterados ante cambios de regla.
  - RF: RF-CNT-05.
  - Hecho cuando: un comprobante muestra los cinco importes separados y
    cambiar la regla fiscal afecta solo a comprobantes nuevos (pruebas).

- [ ] **T-064 · Bloqueo por anticipo completo**
  Regla definitiva con política de excepción explícita (si T-001 la define);
    reversión de pago restablece el bloqueo para operaciones posteriores.
  - RF: RF-CNT-06.
  - Hecho cuando: anticipo parcialmente pagado mantiene el bloqueo salvo
    excepción registrada, y revertir un pago válido vuelve a bloquear compras y
    producción (pruebas).

- [ ] **T-065 · Conciliación de margen real**
  Resultado real = ingresos cobrados − (compras facturadas + subcontratas +
    mano de obra real); comparación con la cotización rectificada; alerta
    contable por umbral (T-001).
  - RF: RF-CNT-07.
  - Hecho cuando: una liquidación con datos incompletos queda en estado
    incompleto listando los faltantes y la desviación sobre el umbral genera la
    alerta contable (pruebas).

- [ ] **T-066 · Cierre financiero del proyecto**
  Solicitud de cierre con instalación finalizada y datos completos; bloqueo con
    facturas, pagos o conciliaciones pendientes; snapshot de cierre.
  - RF: RF-CNT-08.
  - Hecho cuando: cerrar con monto final sin cobrar o partidas pendientes se
    rechaza, y el cierre consumado conserva margen real, ingresos, egresos,
    alertas y aprobaciones (pruebas).

- [ ] **T-067 · Aceptación SPEC05 completa**
  Suite EARS de RF-CNT-01 a RF-CNT-08.
  - RF: RF-CNT-01 … RF-CNT-08.
  - Hecho cuando: cada criterio EARS de spec05 tiene al menos una prueba en
    verde y la matriz RF↔prueba está completa.

---

## Fase 6 — Administración, indicadores y presencia (SPEC06)

- [ ] **T-068 · Datos maestros completos**
  Advertencia de duplicidad entre módulos, auditoría de cada cambio de dato
    maestro y baja lógica que impide nuevos usos conservando el histórico.
  - RF: RF-ADM-01.
  - Hecho cuando: modificar un dato maestro genera auditoría con valor
    anterior/nuevo y un registro desactivado no puede seleccionarse en
    documentos nuevos (pruebas).

- [ ] **T-069 · Indicadores financieros consolidados**
  Panel con ingresos cobrados, egresos imputados, por cobrar, por pagar y
    margen por proyecto, calculado desde documentos confirmados.
  - RF: RF-ADM-02.
  - Hecho cuando: cada cifra del panel permite navegar hasta los documentos
    fuente y una corrección de documento se refleja en el indicador siguiente
    sin alterar el histórico anterior (pruebas).

- [ ] **T-070 · KPIs operativos**
  Definición con fórmula, periodo, responsable y umbral; visibilidad por
    ámbito; notificación al superar el umbral; histórico por periodo.
  - RF: RF-ADM-03.
  - Hecho cuando: superar el umbral notifica a responsable y dirección y la
    consulta de un periodo pasado devuelve el valor vigente en ese periodo, no
    un recálculo actual (pruebas).

- [ ] **T-071 · Consulta de inventario transversal**
  Disponible, reservado y pendiente de compra por material, consistente bajo
    concurrencia.
  - RF: RF-ADM-04.
  - Hecho cuando: consultas simultáneas sobre el mismo material devuelven la
    misma foto consistente y una compra iniciada desde la consulta queda
    vinculada a la solicitud generada (prueba).

- [ ] **T-072 · Tareas transversales y recordatorios**
  Tareas fuera de un módulo operativo con responsable, fecha límite, ámbito y
    criterio de cierre; vencimiento escala a superior; agenda unificada por
    usuario.
  - RF: RF-ADM-05.
  - Hecho cuando: una tarea vencida notifica a responsable y superior
    configurado y la agenda de un usuario lista sus tareas de todos los módulos
    ordenadas por fecha (pruebas).

- [ ] **T-073 · Consultas y reclamos de clientes**
  Registro vinculado a cliente y proyecto, tiempo de respuesta con escalado,
    cierre con solución y responsable, estado visible en portal, vínculo a
    garantía.
  - RF: RF-ADM-06.
  - Hecho cuando: superar el tiempo de respuesta escala al responsable
    designado y cerrar un reclamo de garantía deja el vínculo y la solución
    registrados (pruebas).

- [ ] **T-074 · Presupuestos por área y proyecto**
  Aprobación con ámbito, periodo y monto; alerta por umbral; gasto que supera
    100 % exige ampliación aprobada; ampliaciones versionadas.
  - RF: RF-ADM-07.
  - Hecho cuando: agotar el presupuesto bloquea nuevas imputaciones sin
    ampliación aprobada y ampliar conserva la versión anterior (pruebas).

- [ ] **T-075 · Personal y nómina**
  Registro de personal con rol, relación y forma de pago; cierre de periodo
    solo desde reportes diarios y horas aprobadas; correcciones posteriores
    como ajustes explícitos.
  - RF: RF-ADM-08.
  - Hecho cuando: un cierre de nómina excluye horas no aprobadas y una
    corrección posterior genera un movimiento de ajuste sin sobrescribir el
    cierre (pruebas).

- [ ] **T-076 · Garantías y mantenimientos**
  Garantías registradas a la entrega con alcance y vencimiento; mantenimientos
    programados; recordatorios con antelación configurable; ejecución con
    evidencias e imputación de costo.
  - RF: RF-ADM-09.
  - Hecho cuando: el recordatorio se dispara con la antelación configurada
    (reloj inyectable) y el costo de un mantenimiento de garantía queda
    imputado al proyecto (pruebas).

- [ ] **T-077 · Presencia digital y portafolio**
  Publicación solo de proyectos autorizados por dirección; retirada registrada;
    separación estricta de datos públicos y privados.
  - RF: RF-ADM-10.
  - Hecho cuando: un proyecto sin autorización no puede aparecer en el sitio
    público (prueba) y publicar o retirar registra quién y cuándo.

- [ ] **T-078 · Operación multiusuario segura y concurrente**
  Resolución de conflictos sin pérdida silenciosa, integridad transaccional
    bajo interrupción y denegación de accesos no autorizados según SPEC01.
  - RF: RF-ADM-11.
  - Hecho cuando: dos usuarios editando el mismo registro no pierden datos
    (el segundo recibe conflicto explícito) y una interrupción a mitad de una
    transacción confirmada no deja estados inconsistentes (pruebas en
    PostgreSQL).

- [ ] **T-079 · Precio de venta orientativo**
  Sugerencia desde el costo real promedio de partidas equivalentes del nicho,
    respetando el margen mínimo de SPEC02; sin historial se declara
    explícitamente.
  - RF: RF-ADM-12.
  - Hecho cuando: la sugerencia muestra el desglose de costos usado y respeta
    el margen mínimo, y sin historial suficiente el sistema lo indica en lugar
    de sugerir (pruebas).

- [ ] **T-080 · Aceptación SPEC06 completa**
  Suite EARS de RF-ADM-01 a RF-ADM-12.
  - RF: RF-ADM-01 … RF-ADM-12.
  - Hecho cuando: cada criterio EARS de spec06 tiene al menos una prueba en
    verde y la matriz RF↔prueba está completa.

---

## Fase 7 — Endurecimiento y cierre del plan

- [ ] **T-081 · Reportes prioritarios**
  Los 12 reportes de `plan.md` §12 como consultas de lectura sobre documentos
    confirmados, con permisos por fuente.
  - RF: consume RF-ADM-02, RF-ADM-03, RF-CNT-07 y documentos de spec02–05.
  - Hecho cuando: los 12 reportes funcionan sobre datos reales de prueba y un
    usuario sin permiso no puede ver el detalle que no le corresponde
    (pruebas).

- [ ] **T-082 · Revisión integral de permisos**
  Matriz rol × acción × ámbito para los seis módulos, verificada caso de uso
    por caso de uso.
  - RF: RF-IAM-05, RF-IAM-09 y todos los RF con restricción de acceso.
  - Hecho cuando: el 100 % de las combinaciones de la matriz tiene prueba
    automatizada y no existe caso de uso sin verificación de política.

- [ ] **T-083 · Pruebas de concurrencia y carga de flujos críticos**
  Reservas de stock, cobros idempotentes, aprobaciones de etapa y cierres
    simultáneos.
  - RF: RF-COM-02, RF-CNT-04, RF-PRD-03, RF-CNT-08, RF-ADM-11.
  - Hecho cuando: las pruebas de concurrencia sobre PostgreSQL pasan sin
    corrupción de datos ni estados inconsistentes.

- [ ] **T-084 · Migraciones: instalación limpia y actualización**
  Instalación desde base vacía, actualización desde versión anterior con datos
    y rollback documentado.
  - RF: constitución 8.
  - Hecho cuando: ambos caminos de migración terminan sin errores y la suite
    completa pasa contra el esquema resultante.

- [ ] **T-085 · Reconstrucción de totales desde la auditoría**
  Verificación de que saldos, márgenes y costos almacenados se pueden
    recalcular desde eventos y documentos fuente.
  - RF: RF-ADM-02, RF-CNT-07, RF-COM-07.
  - Hecho cuando: un chequeo automatizado reconstruye márgenes y saldos y
    cualquier discrepancia contra los valores almacenados falla la prueba.

- [ ] **T-086 · Matriz de cobertura RF ↔ pruebas**
  Documento o reporte generado que mapea los 59 RF con sus pruebas
    automatizadas.
  - RF: todos (constitución 6).
  - Hecho cuando: los 59 RF tienen al menos una prueba mapeada en verde y
    `openspec validate --specs` pasa con 0 errores.

- [ ] **T-087 · Revisión final contra la constitución**
  Checklist de las 7 comprobaciones de `docs/constitution.md` sobre una muestra
    de cambios integrados.
  - RF: constitución completa.
  - Hecho cuando: la checklist pasa para la muestra revisada y toda desviación
    detectada está documentada y aprobada.

---

## Resumen

| Fase | Tareas | Especificaciones |
|---|---|---|
| 0 — Preparación | T-001 … T-007 | transversal |
| 1 — Identidad y proyecto | T-008 … T-019 | spec01 (+ RF-ADM-01 parcial) |
| 2 — Ventas e ingeniería | T-020 … T-034 | spec02 |
| 3 — Compras | T-035 … T-047 | spec03 (+ RF-CNT-01/06 parcial) |
| 4 — Logística, producción y calidad | T-048 … T-058 | spec03 (logística) + spec04 |
| 5 — Cobros y cierre | T-059 … T-067 | spec05 |
| 6 — Administración | T-068 … T-080 | spec06 |
| 7 — Endurecimiento | T-081 … T-087 | transversal |

**Total:** 87 tareas · 59 RF cubiertos · orden = dependencia.
