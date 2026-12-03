# Cruce APP-12–APP-31 con Screen Map V1

**Versión:** 0.1 · **Fecha:** 3 de diciembre de 2026  
**Estado:** análisis de arquitectura UX; recomendación de clasificación, no aprobación de alcance.  
**Fuentes:** [Inventario reconciliado v0.6](SCREEN_INVENTORY_v0.6.md), [Screen Map V1](../../07-it-handoff/05-ui/screen-map.md), Product Truth y contratos funcionales vigentes.

## 1. Para qué sirve este cruce

Los IDs APP-01–APP-31 mantienen trazabilidad con el baseline provisional. No significan 31 entradas de menú ni 31 pantallas autónomas. Screen Map V1 clasifica pantallas principales, secundarias, internas, inspectoras y futuras. Este documento evita convertir una capacidad, un paso o un modal en página separada sin una tarea y contrato que lo justifiquen.

**Regla de clasificación:** primero se identifica el destino canónico y el objeto de negocio; después se decide si la UX es principal, secundaria, interna, inspector o futura. El conteo APP conserva su función de referencia hasta que el catálogo se apruebe.

## 2. Cruce propuesto

| ID provisional | Superficie del inventario | Correspondencia propuesta | Tipo / decisión | Qué falta antes de diseñar en detalle |
|---|---|---|---|---|
| APP-12 | Editor del estándar corporativo | MSL-02 Standard Detail / Revision | Futuro estado de edición de borrador dentro de MSL-02; no editar revisión publicada ni crear una entrada de menú duplicada. | MSL-G03: autoridad editorial, versionado, campos y flujo de borrador. |
| APP-13 | Versiones e historial del estándar | MSL-02; MSL-01 enlaza versión | Historial/comparación como tab o vista interna, salvo evidencia de una tarea autónoma. | Reglas de vigencia, comparación, impacto de adopción y versiones inmutables. |
| APP-14 | Revisión y publicación del estándar | MSL-02 / futuro gate de gobierno | Estado/flujo interno propuesto; no es destino independiente ni capacidad actual aprobada. | MSL-G03, roles, autoridad, devolución/aprobación/publicación/retirada y auditoría. |
| APP-15 | Matriz de roles y permisos | Sin destino en V1 | Fuera del perímetro y sin matriz autorizada; no diseñar un administrador de seguridad por inferencia. | Modelo de identidad, scope, pertenencia, administración corporativa y seguridad. |
| APP-16 | Asignación de usuarios y grupos | Sin destino en V1 | Capacidad IAM/configuración futura; no equivale a una pantalla funcional de mantenimiento. | Fuente de identidad, grupos, sincronización, delegación y auditoría. |
| APP-17 | Registro y estado de integraciones | Sin destino en V1 | Discovery futuro; no mostrar conectores activos ni estados ficticios. | Sistemas, propietario, protocolo, seguridad y modelo de salud. |
| APP-18 | Configuración y mapeo | Sin destino en V1 | Vista de administración futura, posiblemente interna al dominio de integración. | Dirección, cardinalidad, transformación, validación, versionado y rollback. |
| APP-19 | Monitor de sincronizaciones | Sin destino en V1 | Monitor futuro solo si operación requiere una bandeja propia; puede ser vista interna de una consola de integración. | Idempotencia, reintentos, errores recuperables, retención y autoridad de replay. |
| APP-20 | Catálogo de materiales | INV-01 Spare Parts & Inventory | Búsqueda/listado dentro de la pantalla PRINCIPAL futura; conserva el material como objeto del dominio. | Contrato de catálogo, unidades, origen maestro, equivalencias y seguridad. |
| APP-21 | Existencias por ubicación | INV-02 Spare Part Detail o vista de INV-01 | Tab/panel de detalle de material; no asumir saldo, reserva ni autoridad local. | Ownership ERP/CMMS, ubicaciones, unidades, snapshot vs realtime y reconciliación. |
| APP-22 | Disponibilidad y reservas | Contexto de WO-02/SCH-01, con referencias a INV-01/02 | Acción contextual de planificación/inventario; no página independiente por defecto. | Regla de disponibilidad, reserva, concurrencia, liberación y efecto sobre material requerido. |
| APP-23 | Movimientos de inventario | INV-02 / flujo transaccional futuro | Acción o vista de historial bajo Inventario; crear pantalla secundaria solo si el proceso real lo requiere. | Recepción/emisión/devolución/ajuste, estados, autorización, ledger e integración. |
| APP-24 | Parámetros/códigos de coste | Sin destino en V1 | Fuera de alcance; no publicar tarifas ni códigos como configuración existente. | Modelo financiero, moneda, validez, propietario e integración contable. |
| APP-25 | Captura y revisión de costes | WO-02/WO-04 como posible contexto futuro | No crear una página de costes autónoma ni campos de actuals sin contrato WM-G04. | Coste planeado/real, categorías, subcontrato, evidencia y cierre técnico/financiero separado. |
| APP-26 | Análisis de costes | Reporting futuro | No mapear a OPS-01 mientras no existan KPIs/semántica aprobados. | Fuentes, moneda, agregación, atribución, calidad del dato y reglas de KPI. |
| APP-27 | Entrada y bandeja correctiva | WO-01 o futuro Work Request intake | No existe pantalla canónica de solicitud correctiva en V1; E2E-04 comienza en un finding de ejecución, no en intake. | Origen de solicitud, mínimos de captura, deduplicación, aceptación y acceso. |
| APP-28 | Triaje y priorización correctiva | Posible estado/acción bajo WO-01/WO-02 | No pantalla independiente aún; prioridad y diagnóstico locales están abiertos. | Taxonomía, reglas, autoridad, urgencia y protección contra prioridad automática no acordada. |
| APP-29 | Evaluación, diagnóstico y alcance | Sin destino aprobado; posible experiencia futura de WO-02 | No diseñar formulario de diagnóstico como producto aceptado. | Evidencia, diagnóstico, alcance, especialistas, historial y workflow local. |
| APP-30 | Conversión y autorización de orden correctiva | WO-02/WO-01 después de decisión explícita | E2E-04 prueba un vínculo narrativo, no un workflow de autorización productivo. | Datos obligatorios, autoridad, prioridad, estados y transacción idempotente finding→WO. |
| APP-31 | Revisión correctiva y seguimiento | WO-04 para cierre técnico común; REL-01/PMP-02 para eficacia si aplica | No crear una página autónoma duplicada. Seguimiento del finding y revisión de eficacia son tareas diferentes. | Estados de FollowUpWorkOrderLink, cierre, causalidad, eficacia, autoridad y relación entre work orders. |

## 3. Qué dice esto del número “31”

El baseline de 31 es una **lista de superficies candidatas**, no un inventario definitivo de páginas. El Screen Map V1 ya comprime varios candidatos del núcleo dentro de experiencias canónicas:

- APP-06 y APP-07 son estados de PMP-02, no dos destinos de menú.
- APP-08 es PMP-T01 interna, no una pantalla principal.
- APP-10 puede contener la vista interna WO-T01.
- APP-11 corresponde a WO-04; eficacia sigue otro destino y no se fusiona con el cierre.
- APP-20–APP-23 apuntan a INV-01/INV-02 futuros y a acciones contextuales, no necesariamente cuatro pantallas.
- APP-12–APP-19 y APP-24–APP-31 tienen brechas de autoridad, contrato o alcance; sus IDs no prueban que deban construirse.

No se propone un nuevo número final. Ese número se decide después de validar tareas, destino canónico, objeto, permisos y si el usuario necesita una URL/contexto independiente.

## 4. Secuencia recomendada

1. Mantener APP-01–APP-11 como hilo conceptual, registrando la clasificación canónica de cada uno.
2. Cerrar primero los gates de dominio que permiten acciones reales: MSL-G03, permisos, integración, inventario, WM-G04/costes y discovery correctivo.
3. Diseñar APP-12–APP-31 como prototipos solo cuando el gate correspondiente proporcione objeto, actor, regla, estado, entrada/salida y recuperación.
4. Mientras el contrato siga abierto, documentar esos IDs como FUTURE / NOT_DESIGNED o como sección interna candidata; no generar mockups de éxito ficticio.
5. Revisar el Screen Map V1 junto con los contratos; su estado es propuesto y no aprobado, por lo que la clasificación aquí también requiere revisión funcional.

## 5. Criterios de aceptación del cruce

- Cada ID tiene una correspondencia o una razón explícita de “sin destino actual”.
- Ningún modal, tab, etapa ni acción se cuenta como pantalla autónoma sin una tarea independiente.
- Los candidatos de inventario no inventan stock/reserva; los de coste no inventan importes/KPI; los de integración no simulan conexiones.
- El proceso correctivo no se deriva como regla local solo por existir un caso narrativo E2E-04.
- La decisión “31 pantallas” permanece provisional hasta que se apruebe el catálogo de navegación y el alcance de producto.
