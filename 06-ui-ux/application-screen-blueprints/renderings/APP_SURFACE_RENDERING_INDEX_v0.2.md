# APP-01–APP-31 — Índice de renderizaciones

**Versión:** 0.2 · **Estado:** Lote A con nueva dirección premium disponible; contratos funcionales y validación en Power Apps Studio/runtime pendientes.  
**Fuentes:** [Inventario reconciliado v0.7](../SCREEN_INVENTORY_v0.7.md), [Screen Map V1](../../../07-it-handoff/05-ui/screen-map.md), [cruce APP-12–APP-31](../APP12-31_CANONICAL_SCREEN_CROSSWALK_v0.1.md), [BATCH 01 Asset Discovery v1.0](../batches/BATCH_01_ASSET_DISCOVERY_v1.0.md).

## Cómo leer este índice

Los 31 IDs conservan la trazabilidad del mapa provisional. Son **superficies candidatas**, no 31 destinos confirmados. Una fila puede corresponder a una experiencia canónica, un workspace interno, un estado de otra experiencia o una capacidad futura. Los renderings se producirán por lotes y conservarán esa clasificación.

El repositorio ya contiene referencias visuales para APP-01–APP-11. Se enlazan como antecedentes; no se consideran automáticamente vigentes. La rama conserva el primer corte v0.1 y añade cuatro vistas rediseñadas para OPS-01, AS-01 (sin proyecto y resultado sintético P-101) y AS-02. La v0.2 eleva la fidelidad visual con un shell completo y composición de producto; las vistas no son capturas de la aplicación. La ficha P-101 identifica como candidatos o pendientes los datos no ratificados y no inventa historial ni relaciones físicas.

## Lote A · corte visual v0.2

Consulta la [revisión visual del lote](batches/lote_A/REVIEW_LOTE_A_v0.2.md). La nueva referencia de AS-02 es una pantalla completa de jerarquía física y ficha P-101. El resto de vistas cubren el contexto sin proyecto y la lista de activos en estado vacío o con el resultado sintético.

| Experiencia | Vista v0.2 |
|---|---|
| OPS-01 | [Operations Overview](batches/lote_A/premium_v0.2/OPS-01_Operations_Overview_premium_v0.2.png) |
| AS-01 | [Asset Register — contexto requerido](batches/lote_A/premium_v0.2/AS-01_Assets_List_Empty_Project_premium_v0.2.png) |
| AS-01 | [Asset Register — P-101 sintético](batches/lote_A/premium_v0.2/AS-01_Assets_List_P101_Selected_premium_v0.2.png) |
| AS-02 | [Physical Asset Hierarchy — P-101](batches/lote_A/premium_v0.2/AS-02_Asset_Hierarchy_P101_premium_v0.2.png) |

## Índice

| ID | Superficie candidata | Destino/correspondencia canónica | Madurez de la representación | Referencia actual / siguiente acción |
|---|---|---|---|---|
| APP-01 | Inicio y selección de caso | OPS-01 / carril C00 previo | Demo C00; no forzar como entrada de menú | [APP-01 v0.2](../assets/APP-01_Case_Home_v0.2.png); revisar frente a OPS-01 |
| APP-02 | Explorador de activos | AS-01 | C00; un registro candidato | [APP-02 v0.2](../assets/APP-02_Asset_Explorer_v0.2.png); revisar contrato y scope |
| APP-03 | Ficha y contexto del activo | AS-02 | C00; read-only, contexto/procedencia | [APP-03 v0.2](../assets/APP-03_Asset_Context_v0.2.png); revisar fuente de P-101 |
| APP-04 | Ingeniería RCM | REL-01; workspaces internos WS-01…WS-09 | C01 parcial | [APP-04 v0.1](../assets/APP-04_Reliability_Engineering_v0.1.png); reestructurar por Screen Map |
| APP-05 | Biblioteca y adopción de estándares | MSL-01 | Contrato de biblioteca; fixture sin fuente aprobada | [APP-05 v0.2](../assets/APP-05_Maintenance_Standards_v0.2.png); conservar bloqueo |
| APP-06 | Constructor del Plan del Proyecto | PMP-02 | Estado vacío C03; no hay actividades elegibles | [APP-06 v0.4](../assets/APP-06_Project_Plan_Empty_State_v0.4.png); mantener acciones deshabilitadas |
| APP-07 | Revisión/publicación del plan | PMP-02, vista/gate interno | No hay borrador coherente para revisar | [APP-07 v0.2](../assets/APP-07_Project_Plan_Review_Gate_v0.2.png); no simular aprobación |
| APP-08 | Previsión y trabajo debido | PMP-T01, vista interna | C04 no evaluable en fixture base; casos E2E aparte | [APP-08 v0.1](../assets/APP-08_Triggers_Forecast_v0.1.png); contrastar caso y contrato |
| APP-09 | Preparación/programación | SCH-01; readiness puede ser interna | C05 depende de orden/calendario sintéticos | [APP-09 v0.1](../assets/APP-09_Backlog_Scheduling_v0.1.png); separar futuro de runtime |
| APP-10 | Ejecución y feedback | WO-03 + vista interna WO-T01 | C06; solo escenario E2E sintético | [APP-10 v0.1](../assets/APP-10_Work_Execution_v0.1.png); revisar vínculo a WO |
| APP-11 | Cierre técnico y eficacia | WO-04 para cierre; eficacia no se fusiona | C07; ejecución de demostración solamente | [APP-11 v0.1](../assets/APP-11_Technical_Closure_v0.1.png); separar cierre de eficacia |
| APP-12 | Editor del estándar corporativo | MSL-02, futuro estado de edición | Futuro; MSL-G03 pendiente | No diseñar edición de revisión publicada |
| APP-13 | Versiones e historial | MSL-02; historial interno candidato | Futuro; vigencia/adopciones por definir | Diseñar tras reglas de versión |
| APP-14 | Revisión/publicación del estándar | MSL-02, gate de gobierno futuro | Futuro; roles y autoridad no acordados | No representar publicación exitosa |
| APP-15 | Matriz de roles y permisos | Sin destino en Screen Map V1 | Fuera de alcance actual | NOT_DESIGNED hasta contrato IAM/seguridad |
| APP-16 | Asignación de usuarios/grupos | Sin destino en Screen Map V1 | Futuro IAM | NOT_DESIGNED hasta fuente de identidad y autoridad |
| APP-17 | Registro/estado de integraciones | Sin destino en Screen Map V1 | Discovery futuro | No mostrar sistemas conectados ficticios |
| APP-18 | Configuración y mapeo | Sin destino en Screen Map V1 | Discovery futuro | No mostrar mapeos como operativos |
| APP-19 | Monitor de sincronizaciones | Sin destino; consola futura posible | Discovery futuro | Reintentos/idempotencia no definidos |
| APP-20 | Catálogo de materiales | INV-01, futuro | Fuera de v0.20 | Sin catálogo/maestro autorizado |
| APP-21 | Existencias por ubicación | INV-02 o panel de INV-01, futuro | Fuera de v0.20 | No inventar saldos, reserva ni almacén |
| APP-22 | Disponibilidad/reservas | Acción contextual WO-02/SCH-01 | Futuro; regla de concurrencia pendiente | No dibujar reserva exitosa |
| APP-23 | Movimientos de inventario | INV-02/flujo transaccional futuro | Fuera de v0.20 | No inventar ledger ni permisos |
| APP-24 | Parámetros/códigos de coste | Sin destino aprobado | Fuera de alcance | Sin tarifas, moneda o centros ficticios |
| APP-25 | Captura/revisión de costes | Contexto futuro WO-02/WO-04 | WM-G04 pendiente | No mostrar actuals como capacidad actual |
| APP-26 | Análisis de costes | Reporting futuro | Fuera de alcance | No mostrar KPIs/valores sin semántica |
| APP-27 | Entrada/bandeja correctiva | WO-01 o futuro Work Request intake | Discovery correctivo pendiente | No afirmar intake productivo |
| APP-28 | Triaje/prioridad correctiva | Posible estado/acción WO-01/WO-02 | Autoridad y taxonomía pendientes | Decisión humana; no priorización automática |
| APP-29 | Diagnóstico y alcance correctivo | Posible experiencia futura WO-02 | Contrato pendiente | No diseñar formulario como aprobado |
| APP-30 | Conversión/autorización correctiva | WO-01/WO-02 tras decisión explícita | Workflow no aprobado | No simular autorización |
| APP-31 | Revisión/seguimiento correctivo | WO-04; REL-01/PMP-02 solo cuando aplique | Cierre y follow-up diferenciados | No crear una página duplicada |

## Orden de producción

1. **Lote A — OPS-01, AS-01, AS-02:** primer corte creado en `batches/lote_A/REVIEW_LOTE_A_v0.1.md` y `assets/`. Incluye vacío por falta de scope y resultado de demostración; revisión pendiente. El antecedente C00 de APP-01–APP-03 permanece separado.
2. **Lote B — REL-01:** una experiencia principal con workspaces internos según WS-01…WS-09; incluir estados de evidencia/decisión necesarios, no nueve entradas de menú por defecto.
3. **Lote C — MSL-01/02 y PMP-01/02:** biblioteca, detalle, estados de adopción bloqueada y plan vacío/revisión no disponible.
4. **Lote D — PMP-T01, SCH-01, WO-03, WO-T01 y WO-04:** solo con el escenario E2E y etiquetas sintéticas, distinguiendo lo conceptual de runtime.
5. **Lotes E–H — APP-12–APP-31:** producir representaciones futuras únicamente cuando el gate correspondiente ofrezca contrato suficiente. Hasta entonces, el índice registra NOT_DESIGNED; no se fabrican flujos de éxito.

## Entregables por lote

- Imágenes vectoriales SVG como fuente, con exportación PNG para integración editorial cuando se cierre la revisión.
- Ficha breve de fuente, experiencia canónica, estado de madurez y datos usados.
- Hoja de revisión visual para clipping, solapamiento, breadcrumbs, secuencias, estados y coherencia de shell.
- Enlace desde el dossier a una renderización solo después de validar la correspondencia funcional.
