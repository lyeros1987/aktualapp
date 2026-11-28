# SPEC01 — Identidad, acceso, gobernanza y seguridad

## Purpose

Proteger la información del negocio mediante acceso autenticado, permisos
deterministas por rol y proyecto, acuerdos de confidencialidad, auditoría
inmutable y aprobación restringida del cliente.

## Contexto y objetivo

El sistema necesita proteger información comercial, técnica, financiera y personal
de proyectos de carpintería, renovación de lujo y construcción comercial. Esta
especificación define cómo se autentican las personas, cómo se limita su acceso
por rol y proyecto, cómo se exige la aceptación de acuerdos de confidencialidad,
cómo se registra la actividad sensible y cómo el cliente aprueba información
desde un acceso restringido.

El objetivo es que cada persona vea y modifique únicamente la información que
necesita para su responsabilidad, y que las operaciones relevantes puedan
demostrarse posteriormente.

## Usuarios

| Rol | Necesidad principal |
|---|---|
| SuperAdmin / Director General | Administrar el sistema, aprobar excepciones y consultar la auditoría global. |
| Project Manager | Gestionar proyectos asignados, tareas, hitos y puntos críticos. |
| Vendedor / Comercial | Gestionar leads, propuestas, financiamiento y contratos. |
| Diseñador Técnico | Registrar requerimientos, materiales, planos y rectificaciones. |
| Comprador / Logístico | Gestionar materiales, compras, facturas y despachos. |
| Carpintero / Fabricante | Consultar órdenes de taller y registrar fabricación. |
| Instalador / Equipo de Delivery | Consultar asignaciones, entregar materiales y reportar trabajo. |
| Especialista Pladurero / Shirrockero | Registrar el avance de las etapas constructivas asignadas. |
| Contador / Financiero | Gestionar cobros, comprobantes y conciliación financiera. |
| Cliente Final | Consultar y aprobar propuestas, diseños y especificaciones de sus proyectos. |

## Historias de usuario

### HU-IAM-01 — Autenticación y sesiones seguras

Como usuario registrado quiero autenticarme de forma segura, conservar una sesión
válida durante el periodo permitido y quedar protegido frente a intentos de fuerza
bruta, para acceder únicamente a las funciones autorizadas.

### HU-IAM-02 — Control de acceso RBAC y ABAC

Como administrador o Project Manager quiero asignar roles y ámbitos de proyecto,
para que cada persona pueda consultar y modificar únicamente la información
necesaria para su responsabilidad.

### HU-IAM-03 — Firma de acuerdos de confidencialidad

Como responsable del negocio quiero exigir la aceptación y firma del acuerdo de
confidencialidad, privacidad y no competencia antes de exponer datos protegidos,
para evitar el uso indebido de información de clientes y proyectos.

### HU-IAM-04 — Registro de auditoría inmutable

Como Director General o auditor quiero consultar un registro completo e inalterable
de las operaciones sensibles, para comprobar quién realizó cada cambio y qué
valores fueron afectados.

### HU-IAM-05 — Portal restringido del cliente

Como cliente final quiero acceder temporalmente a la información de mi proyecto,
aprobarla con firma o solicitar una rectificación, para validar formalmente el
alcance antes de que continúe el trabajo.

## Requirements

### Requirement: RF-IAM-01 — Inicio de sesión

El sistema deberá permitir el inicio de sesión de una persona registrada mediante
credenciales válidas.

#### Scenario: Criterios de aceptación

- **Cuando** una persona introduce credenciales válidas, **entonces** el sistema
  deberá conceder una sesión de acceso con una expiración máxima de ocho horas.
- **Cuando** una persona introduce credenciales inválidas, **entonces** el sistema
  deberá denegar el acceso y registrar el intento fallido.
- **Cuando** una persona inicia sesión correctamente, **entonces** el sistema deberá
  registrar la persona, la fecha y hora UTC y la dirección IP del acceso.
- **Cuando** una persona sin sesión solicite una operación protegida, **entonces**
  el sistema deberá denegar la operación con el estado de no autenticación
  correspondiente.

### Requirement: RF-IAM-02 — Bloqueo por intentos fallidos

El sistema deberá controlar los intentos fallidos consecutivos para reducir el
riesgo de acceso por fuerza bruta.

#### Scenario: Criterios de aceptación

- **Cuando** una persona acumule tres intentos consecutivos de contraseña fallidos,
  **entonces** el sistema deberá mantener la cuenta bajo control de intentos.
- **Cuando** esa persona realice un cuarto intento incorrecto consecutivo,
  **entonces** el sistema deberá bloquear temporalmente la cuenta durante quince
  minutos.
- **Mientras** una cuenta esté bloqueada, **cuando** se intente iniciar sesión,
  **entonces** el sistema deberá impedir el acceso aunque la contraseña sea válida.
- **Cuando** una persona complete un inicio de sesión válido, **entonces** el sistema
  deberá determinar si la secuencia de intentos fallidos debe reiniciarse según la
  política aprobada.

### Requirement: RF-IAM-03 — Expiración y control de sesiones

El sistema deberá impedir el uso de sesiones expiradas o inválidas.

#### Scenario: Criterios de aceptación

- **Cuando** una sesión supere su tiempo máximo de validez, **entonces** el sistema
  deberá rechazar las operaciones protegidas.
- **Cuando** una persona cierre su sesión, **entonces** el sistema deberá impedir
  nuevos usos de esa sesión.
- **Cuando** una sesión sea revocada por un cambio de permisos o por una acción
  administrativa, **entonces** el sistema deberá impedir nuevas operaciones con
  ella.

### Requirement: RF-IAM-04 — Catálogo de roles

El sistema deberá reconocer los diez roles base definidos en este documento,
distinguir sus responsabilidades y permitir roles operativos adicionales sin
alterar los base.

#### Scenario: Criterios de aceptación

- **Cuando** se cree o actualice un usuario interno, **entonces** deberá asociarse al
  menos un rol permitido del catálogo.
- **Cuando** un usuario consulte sus permisos, **entonces** el sistema deberá
  mostrar el rol o los roles que determinan su acceso.
- **Cuando** un rol deje de estar vigente, **entonces** el sistema deberá impedir
  que se utilice para nuevas operaciones.
- **Cuando** el negocio necesite un rol operativo adicional (por ejemplo,
  ayudante, artista, operador de máquina de corte o supervisor de obra),
  **entonces** el catálogo deberá permitir registrarlo con permisos explícitos
  sin modificar los diez roles base.
- **Cuando** se registre un rol adicional, **entonces** deberán definirse sus
  permisos, sus responsabilidades directas e indirectas y su ámbito de acceso
  antes de asignarlo a una persona.

### Requirement: RF-IAM-05 — Permisos por proyecto

El sistema deberá limitar las operaciones según el rol y los proyectos asignados.

#### Scenario: Criterios de aceptación

- **Cuando** un instalador consulte sus proyectos, **entonces** solo deberá ver los
  proyectos en los que esté asignado como responsable o integrante activo.
- **Cuando** un Project Manager sea asignado a un proyecto, **entonces** deberá
  recibir los permisos correspondientes para modificar su cronograma y aprobar sus
  tareas.
- **Cuando** un carpintero intente consultar costos de compras o cobros de clientes,
  **entonces** el sistema deberá denegar la operación.
- **Cuando** un usuario solicite datos de un proyecto no asignado, **entonces** el
  sistema deberá ocultar esos datos y denegar la operación de modificación.
- **Cuando** el cliente final acceda al portal, **entonces** solo deberá ver los
  proyectos y documentos vinculados a su identidad.

### Requirement: RF-IAM-06 — Restricción por acuerdo no firmado

El sistema deberá impedir la exposición de información protegida a una persona
externa que no haya firmado el acuerdo obligatorio.

#### Scenario: Criterios de aceptación

- **Cuando** un instalador, carpintero o subcontratista externo acceda por primera
  vez, **entonces** el sistema deberá exigir la lectura y aceptación del acuerdo
  aplicable.
- **Mientras** el acuerdo obligatorio no esté firmado, **cuando** la persona
  intente aceptar una asignación o consultar la dirección del cliente, **entonces**
  el sistema deberá impedir el acceso a esos datos.
- **Cuando** una persona firme el acuerdo, **entonces** el sistema deberá conservar
  la identidad, fecha y hora UTC, dirección IP, versión del documento y evidencia
  de la aceptación.
- **Cuando** el acuerdo firmado sea requerido para una asignación, **entonces** el
  sistema deberá permitir continuar únicamente después de registrar la firma.

### Requirement: RF-IAM-07 — Auditoría de operaciones sensibles

El sistema deberá registrar de forma inmutable las operaciones sensibles.

#### Scenario: Criterios de aceptación

- **Cuando** cambie el estado de un proyecto, **entonces** el sistema deberá
  registrar usuario, rol, fecha UTC, entidad, valor anterior y valor nuevo.
- **Cuando** se modifique una lista de materiales, un costo, una compra, una
  aprobación, una firma o un cobro, **entonces** el sistema deberá crear un evento
  de auditoría relacionado con la operación.
- **Cuando** una persona autorizada consulte la auditoría, **entonces** deberá poder
  filtrar por proyecto, fecha, usuario y tipo de evento.
- **Cuando** un evento de auditoría ya esté registrado, **entonces** ninguna persona
  deberá poder sobrescribirlo ni eliminarlo mediante una operación normal.

### Requirement: RF-IAM-08 — Acceso temporal del cliente

El sistema deberá permitir el acceso temporal del cliente mediante una invitación
vinculada a su identidad y proyecto.

#### Scenario: Criterios de aceptación

- **Cuando** el vendedor invite a un cliente con un proyecto disponible para revisión,
  **entonces** el sistema deberá generar un acceso temporal único.
- **Cuando** el cliente utilice el acceso temporal válido, **entonces** deberá poder
  consultar únicamente propuestas, diseños y especificaciones de su proyecto.
- **Cuando** el cliente utilice el acceso expirado, revocado o inválido, **entonces**
  el sistema deberá impedir la consulta.
- **Cuando** el cliente revise un documento disponible para aprobación, **entonces**
  deberá poder elegir entre aprobar con firma digital o solicitar rectificación.
- **Cuando** el cliente apruebe y firme el diseño, **entonces** el proyecto deberá
  pasar al estado de aprobación del cliente y se deberá notificar al Project Manager
  y al equipo de producción.
- **Cuando** el cliente solicite una rectificación, **entonces** el proyecto deberá
  conservar la solicitud y notificar a los responsables correspondientes.

### Requirement: RF-IAM-09 — Aislamiento de información

El sistema deberá impedir que un usuario obtenga información de otra persona,
proyecto o cliente fuera de su ámbito autorizado.

#### Scenario: Criterios de aceptación

- **Cuando** una consulta incluya un identificador de un proyecto no autorizado,
  **entonces** el sistema no deberá revelar sus datos.
- **Cuando** un usuario intente descargar un documento fuera de su ámbito,
  **entonces** el sistema deberá denegar también la descarga, aunque conozca el
  identificador.
- **Cuando** una autorización cambie, **entonces** las consultas posteriores deberán
  aplicar el ámbito actualizado.

## Requisitos no funcionales

1. La protección de datos deberá aplicar por igual a consultas, modificaciones,
   descargas, firmas y exportaciones.
2. Los permisos deberán poder comprobarse de forma determinista a partir de la
   identidad, el rol y el ámbito de proyecto vigentes.
3. Los registros de auditoría deberán conservar la fecha y hora en UTC y no deberán
   depender de la hora local del dispositivo.
4. Los mensajes visibles de autenticación, autorización, NDA y portal deberán estar
   redactados en español y disponer de códigos de error estables.
5. La solución deberá poder demostrar la relación entre una operación sensible y su
   usuario, rol, proyecto y documento afectado.
6. **[NECESITA ACLARACIÓN]** No están definidos los objetivos de disponibilidad,
   tiempo de respuesta, retención de auditoría ni recuperación ante pérdida de datos.

## Casos límite

1. Una cuenta recibe intentos simultáneos desde varias direcciones IP.
2. La sesión expira mientras se está completando una firma.
3. Se retira un rol mientras la persona conserva una sesión activa.
4. El mismo usuario es asignado a varios proyectos con roles distintos.
5. Una persona externa firma una versión antigua del acuerdo.
6. Un cliente reenvía su invitación temporal a otra persona.
7. Dos representantes intentan aprobar simultáneamente el mismo diseño.
8. Un evento de negocio se revierte después de haber generado auditoría.
9. Una persona pierde permisos después de abrir un documento pero antes de descargarlo.
10. Un proyecto tiene varios clientes autorizados con permisos diferentes.

## Fuera de alcance

1. Definición del proveedor o mecanismo concreto de autenticación.
2. Diseño visual de las pantallas de inicio de sesión y del portal.
3. Gestión de nómina, presencia laboral o control horario.
4. Flujo comercial, compras, producción y contabilidad detallado en las otras
   especificaciones.
5. Determinación de la validez jurídica de una firma en una jurisdicción concreta.

## Criterios de finalización

1. Todas las historias HU-IAM-01 a HU-IAM-05 tienen requisitos funcionales
   trazables.
2. Cada requisito tiene criterios de aceptación EARS verificables.
3. Los roles, estados de acceso, restricciones por proyecto y eventos sensibles están
   definidos sin depender de una interfaz concreta.
4. Los mensajes y errores funcionales están identificados en español.
5. Las pruebas de aceptación y de reglas de dominio cubren todos los criterios,
   conforme a la constitución del proyecto.
6. Las dudas marcadas como `[NECESITA ACLARACIÓN]` tienen una decisión registrada
   antes de considerar cerrada la funcionalidad.

## Dudas abiertas

1. **[NECESITA ACLARACIÓN]** ¿El bloqueo se aplica por cuenta, por IP, por dispositivo
   o por una combinación?
2. **[NECESITA ACLARACIÓN]** ¿Cómo se reinicia la cuenta de intentos fallidos?
3. **[NECESITA ACLARACIÓN]** ¿Se permiten varias sesiones activas por usuario?
4. **[NECESITA ACLARACIÓN]** ¿Cuál es el mecanismo de recuperación y desbloqueo de
   cuentas?
5. **[NECESITA ACLARACIÓN]** ¿Qué roles están obligados a firmar NDA y no competencia?
6. **[NECESITA ACLARACIÓN]** ¿Cuál es la vigencia, revocación y retención legal de un
   acuerdo firmado?
7. **[NECESITA ACLARACIÓN]** ¿Cuánto dura el acceso temporal del cliente y cuántas
   veces puede utilizarse?
8. **[NECESITA ACLARACIÓN]** ¿Puede un cliente representar varios proyectos o
   únicamente uno?
9. **[NECESITA ACLARACIÓN]** ¿Qué plazo de conservación tienen los eventos de
   auditoría?
10. **[NECESITA ACLARACIÓN]** ¿Qué datos personales deben ocultarse en auditorías,
    exportaciones y notificaciones?
11. **[NECESITA ACLARACIÓN]** ¿Qué roles operativos adicionales (ayudante, artista,
    operador de máquina, supervisor) se formalizan en la primera versión y con qué
    permisos?
