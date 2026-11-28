# Aktual

Sistema de gestión operativa y financiera centrado en proyectos para carpintería,
renovaciones de lujo y obras comerciales.

## Metodología

El desarrollo sigue Spec-Driven Development (SDD) y Test-Driven Development
(TDD). La constitución está en `docs/constitution.md`, las especificaciones en
`openspec/specs/`, las decisiones en `docs/decision-log.md`, el glosario en
`docs/glossary.md` y las tareas en `tasks.md`.

## Entorno local

El proyecto usa Python 3.12 o superior. Las herramientas locales no se instalan
globalmente; quedan bajo `.tools/` (ignorado por Git).

Desde la raíz del repositorio, en PowerShell:

```powershell
$env:PYTHONPATH = ".tools/python-packages;src"
.tools/python312/python.exe -m pytest
.tools/python312/python.exe -m ruff check .
openspec validate --specs
```

## Estructura

- `src/aktual/core`: identidad, proyecto, auditoría, evidencias, notificaciones
  y tipos de valor compartidos.
- `src/aktual/sales`: ventas, cotización e ingeniería.
- `src/aktual/procurement`: compras e inventario.
- `src/aktual/logistics`: subcontratas y logística.
- `src/aktual/production`: producción y ejecución en obra.
- `src/aktual/quality`: calidad.
- `src/aktual/billing`: cobros y cierre financiero.
- `src/aktual/admin`: administración e indicadores.
- `src/aktual/adapters`: persistencia, web, almacenamiento y mensajería.
- `tests`: pruebas unitarias, de integración y de aceptación.

El dominio no importa frameworks web, ORM, almacenamiento ni componentes de UI.
