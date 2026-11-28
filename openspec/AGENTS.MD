# AGENTS.md — Metodología de trabajo del proyecto

Guía obligatoria para agentes y desarrolladores que trabajen en este
repositorio. Define el método Spec-Driven Development (SDD), el orden de las
fuentes de verdad y las reglas duras antes de tocar código.

## Proyecto

Sistema integral de gestión operativa y financiera para carpintería de alto
nivel, renovación residencial de lujo y proyectos comerciales de gran escala
(fachadas, herrería, pladur/shirrock, iluminación LED 12V/24V y subcontratas
de cristales/mármol traslúcido).

El producto es **multi-nicho**: un núcleo común y configurable para distintos
tipos de proyectos, con el **proyecto como eje** de organización, permisos,
costos y trazabilidad.

## Fuentes de verdad (en orden de autoridad)

1. `docs/constitution.md` — principios innegociables y metodología. Ninguna
   decisión puede contradecirla sin una desviación documentada y aprobada.
2. `openspec/specs/specNN/spec.md` — contrato funcional de cada módulo.
   Definen QUÉ hace el sistema y POR QUÉ, con criterios EARS verificables.
3. `plan.md` — decisiones técnicas justificadas, arquitectura, modelo de
   datos y estrategia de pruebas. Define CÓMO.
4. `openspec/changes/<nombre>/` — cambios en curso (propuesta, diseño,
   tareas). Un cambio se archiva y se sincroniza a specs al terminarse.

Si hay conflicto entre niveles, manda el nivel superior. Nunca se resuelve un
conflicto editando en silencio un documento: se plantea y se decide.

## Mapa de especificaciones

| Spec | Módulo | Historias |
|---|---|---|
| spec01 | Identidad, acceso, gobernanza y seguridad | HU-IAM-01 a HU-IAM-05 |
| spec02 | Ventas, cotización y levantamiento técnico | HU-VEN-01 a HU-VEN-03, HU-DSG-01 a HU-DSG-03 |
| spec03 | Compras, inventario, proveedores y subcontratistas | HU-COM-01 a HU-COM-03, HU-SUB-01, HU-LOG-01 |
| spec04 | Producción, taller, obra y calidad | HU-PRD-01 a HU-PRD-03, HU-CAL-01 a HU-CAL-02 |
| spec05 | Contabilidad, cobros y cierre financiero | HU-CNT-01 a HU-CNT-03 |
| spec06 | Administración, indicadores y datos maestros | HU-ADM-01 a HU-ADM-08 |

## Flujo SDD obligatorio

```text
1. Explorar   -> entender la necesidad contra specs y constitución
2. Especificar -> crear/actualizar la spec con criterios EARS en español
3. Planificar  -> decisiones técnicas y tareas trazables a RF
4. Implementar -> código solo para RF ya especificados
5. Verificar   -> pruebas por criterio + openspec validate sin errores
6. Sincronizar -> la spec queda actualizada con lo realmente construido
```

Regla de oro: **no existe código sin spec, y no existe spec sin criterio de
aceptación verificable.**

## Reglas duras

- Lee `docs/constitution.md` y la spec activa en `openspec/specs/` antes de
  tocar código.
- Los requisitos funcionales tienen ID único y estable (`RF-IAM-01`,
  `RF-SAL-10`, etc.). Todo commit, prueba y tarea referencia el RF que cubre.
- Los criterios de aceptación se escriben en notación EARS en español
  (Cuando / Mientras / Si ... entonces el sistema deberá ...).
- No añadas dependencias sin actualizar antes `plan.md` y justificar por qué
  el stack existente no basta (principio 1 de la constitución).
- No modifiques archivos dentro de `openspec/specs/` salvo petición explícita
  del usuario o como parte del paso "Sincronizar" de un cambio terminado.
- Las reglas de negocio viven en el dominio/casos de uso, nunca solo en la
  interfaz ni en validaciones de pantalla.
- Toda operación sensible (estados, aprobaciones, firmas, costos, compras,
  cobros) genera auditoría inmutable con actor, rol, fecha UTC, entidad y
  valores anterior/nuevo.
- Los documentos confirmados no se sobrescriben: se versionan, anulan o
  corrigen con un nuevo registro relacionado.
- Dudas sin resolver se marcan `[NECESITA ACLARACIÓN]` en la spec; nunca se
  resuelven en silencio dentro del código.

## Al terminar cualquier tarea

1. Ejecuta las pruebas del módulo afectado; deben pasar todas.
2. Ejecuta `openspec validate --specs` — sin errores.
3. Comprueba que cada RF tocado tiene prueba automatizada asociada.
4. Verifica que la spec refleja lo construido (paso Sincronizar).
5. Deja el commit con mensaje que referencia los RF/HU cubiertos.

## Comandos

```bash
openspec list --specs --json          # inventario de specs y nº de requisitos
openspec validate --specs             # validación estructural (debe pasar)
openspec show <spec-id> --type spec   # contenido de una spec
pytest                                # suite de pruebas (cuando exista código)
ruff check . && ruff format --check . # calidad estática (cuando exista código)
```

No inventes comandos que no estén listados aquí o en `plan.md`.

## Estilo

- Python 3.12+, type hints en todas las funciones públicas.
- Dependencias aprobadas en `plan.md` (FastAPI, FastHTML, SQLAlchemy,
  Alembic, pytest, ruff); nada fuera de esa lista sin decisión registrada.
- Identificadores, módulos, pruebas y comentarios técnicos en inglés.
- Mensajes visibles para usuarios y documentación de negocio en español, con
  códigos de error estables.

## Convenciones

- Mantén el código y los identificadores coherentes con las convenciones del
  proyecto.
- Usa nombres claros y soluciones simples y mantenibles.
- Comunícate con el usuario en español.
- `https://github.com/frappe/erpnext.git` es únicamente referencia técnica y
  conceptual (patrones de modelado, consistencia y flujos); no es fuente de
  reglas de negocio ni autorización para copiar o incorporar código (licencia
  GPLv3).
