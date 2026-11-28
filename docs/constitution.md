# Constitución del proyecto

**Versión:** 1.1  
**Estado:** Vigente  
**Ámbito:** especificaciones, código, pruebas, datos y mensajes del sistema.

Estos principios son obligatorios. Una desviación debe quedar documentada y aprobada
antes de integrarse; de lo contrario, se considera un defecto.

## Principios innegociables

1. **Stack mínimo y modular.** Se mantendrá un monolito modular, una base de datos
   relacional y las interfaces estrictamente necesarias; una nueva dependencia,
   servicio o microservicio exige justificar por qué el stack existente no basta.

2. **La spec es el contrato.** Toda capacidad nueva o modificada debe tener una
   especificación con criterios de aceptación verificables antes del código, y toda
   implementación debe mantener esa spec actualizada.

3. **El dominio no depende de la interfaz.** Las reglas, cálculos e invariantes viven
   en el dominio y los casos de uso; controladores, vistas y clientes solo traducen
   entradas/salidas y coordinan la ejecución.

4. **Dependencias hacia adentro.** El dominio no importará frameworks web, ORM,
   proveedores externos ni componentes de UI; esos detalles se conectarán mediante
   puertos o adaptadores sustituibles.

5. **Las transiciones críticas se bloquean en el dominio.** Autorizaciones, medidas,
   puntos críticos, compras, producción, calidad y cobros solo avanzan si cumplen
   sus invariantes; nunca se confiará exclusivamente en una validación de pantalla.

6. **Cada criterio se prueba automáticamente.** Cada criterio de aceptación tendrá
   una prueba automatizada; cada regla de dominio tendrá pruebas unitarias y cada
   defecto corregido añadirá una prueba de regresión.

7. **Las pruebas son confiables.** No se integrará código con pruebas fallidas,
   omitidas o deshabilitadas; las pruebas serán deterministas, aisladas y ejecutables
   en un entorno limpio.

8. **Los datos son persistentes y migrables.** La base de datos relacional será la
   fuente de verdad; los cambios de esquema usarán migraciones versionadas y las
   operaciones de negocio que deban ser atómicas se ejecutarán en transacciones.

9. **Toda operación sensible es auditable.** Cambios de estado, aprobaciones,
   firmas, costos, compras y cobros generarán un registro inmutable con actor, rol,
   fecha UTC, entidad y valores anterior/nuevo; los registros financieros no se
   sobrescriben.

10. **Código técnico en inglés, mensajes en español.** Identificadores, nombres de
    archivos, APIs, pruebas y comentarios técnicos estarán en inglés; las
    especificaciones y los mensajes visibles para usuarios u operadores estarán en
    español, con códigos de error estables para automatización.

## Metodología (Spec-Driven Development)

El proyecto se construye con desarrollo guiado por especificaciones. El flujo
obligatorio de toda funcionalidad es:

1. **Explorar.** Entender la necesidad contra las specs y esta constitución.
2. **Especificar.** Crear o actualizar la spec en `openspec/specs/` con
   historias de usuario y requisitos funcionales numerados (`RF-XXX-nn`).
3. **Planificar.** Las decisiones técnicas y las tareas se registran en
   `plan.md` o en el cambio activo; toda tarea referencia su RF.
4. **Implementar.** Solo se escribe código para RF ya especificados.
5. **Verificar.** Pruebas automatizadas por criterio y validación
   estructural de specs sin errores.
6. **Sincronizar.** La spec queda actualizada con lo realmente construido
   antes de dar por terminado el trabajo.

Reglas de la metodología:

- **Notación EARS en español.** Los criterios de aceptación se redactan con
  patrones verificables: *Cuando…*, *Mientras…*, *Si… entonces el sistema
  deberá…*, *Donde…*.
- **Trazabilidad completa.** Cada RF tiene un identificador único y estable;
  commits, pruebas y tareas lo referencian. Ningún RF se considera cubierto
  por existir una pantalla que lo represente.
- **Dudas explícitas.** Lo no decidido se marca `[NECESITA ACLARACIÓN]` en la
  spec y se resuelve antes del cierre; nunca se decide en silencio dentro del
  código.
- **Documentos confirmados.** Los artefactos aprobados (specs, cotizaciones,
  planes de cobro, decisiones) no se sobrescriben: se versionan o corrigen
  con registro del cambio.
- **Un cambio, un propósito.** Cada cambio en curso vive en
  `openspec/changes/<nombre>/` con su propuesta, diseño y tareas; al
  terminarse se sincroniza con las specs y se archiva.

## Verificación

Una revisión de cambios debe comprobar, como mínimo:

1. El enlace al RF/HU de la spec que motiva el cambio.
2. Las pruebas automatizadas de cada criterio de aceptación tocado.
3. La dirección de dependencias (dominio sin frameworks ni UI).
4. Las migraciones de datos para todo cambio persistente.
5. La auditoría de las operaciones sensibles afectadas.
6. La validación estructural de specs (`openspec validate`) sin errores.
7. La sincronización entre lo construido y la spec vigente.

Si alguno de estos elementos falta, el cambio no está listo para integrarse.
