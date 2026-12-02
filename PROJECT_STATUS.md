# Estado del proyecto

**Última actualización:** 2026-12-02 (secuencia documental E2E-05; sin cambio de estado técnico)

> **Lectura vigente:** el resumen de 2026-10-09 prevalece para *estado de gates y próximos pasos*. Los apartados cronológicos conservados más abajo son registros históricos de los momentos en que se redactaron; no deben reutilizarse como bloqueos o prioridades actuales. Las decisiones de producto se gobiernan por Product Truth y el Decision Register.




## Guion maestro narrativo y puente a definición de producto — 2026-12-02

- Preparada la candidata [Guion maestro narrativo v0.1](09-dossiers/cmms/narrative/master-storyboard-candidate-v0.1.md) tras el nuevo enfoque de relato visual y doble salida: historia para Gerencia y paquete funcional-técnico con script de pantallas.
- P-101 queda seleccionado provisionalmente solo para contexto del activo y decisión RCM (C00–C01), porque el fixture de la nueva aplicación v0.20 no contiene plan publicado, triggering, órdenes ni actuals. El paquete E2E anterior sigue siendo un artefacto sintético distinto; la candidata no mezcla sus datos en el fixture actual.
- La continuidad C02–C07 se presenta como mapa de preguntas contractuales con brechas, no como recorrido ya ejecutado. Unit 303/TouatGaz se mantiene como ejemplo lateral de devolución por evidencia incompleta, independiente de P-101.
- Se revisaron las fuentes IAP: el catálogo orienta candidatos y patrones, pero no demuestra adopción ni Studio PASS en CMMS. Fichas de evidencia/decisión y traspasos quedan como gaps reutilizables a evaluar, no componentes aprobados.
- Revisión adversarial documental incorporada: las escenas quedan trazadas a actas/DEC, se distingue el mapa conceptual de la infografía del piloto C00–C01 y se separan requisitos funcionales de preguntas de arquitectura. El fixture P-101 v0.1 fue cotejado campo por campo; sus estados y valores pendientes se reflejan en el guion.
- El documento sigue siendo candidato; audiencia/decisión de Gerencia, reconciliación de fixtures, revisión funcional y selección de componentes permanecen como gates abiertos. Sin cambio en el estado técnico de la aplicación.

## Replanteamiento del dossier para Gerencia — 2026-12-02

- Rubén rechazó el dossier narrativo anterior por referencias internas y falta de representación visual de la aplicación. Esa candidata no constituye baseline y no se distribuirá.
- Nuevo encargo: preparar un dossier de Gerencia a partir de pantallas conceptuales que expliquen el alcance funcional completo con un recorrido comprensible y datos sintéticos; no desarrollar la aplicación en Canvas.
- Espacio de trabajo reservado: `09-dossiers/cmms/gerencia/` (encargo, plan y control de cambios).
- La matriz funcional y la trazabilidad serán controles internos. El cuerpo para Gerencia no incluirá códigos, rutas de repositorio ni jerga de preparación.
- La fuente consolidada más reciente localizada es `CMMS_NEW_APPLICATION_FUNCTIONAL_SPEC_DRAFT_v0.20.md` (25-nov-2026): declara alcance confirmado, aunque su encabezado mantiene el baseline funcional en borrador. El repositorio define el handoff como paquete modular y conserva asuntos `to_validate`/parciales. No se encontró una especificación monolítica posterior aprobada. El dossier trabajará con v0.20 contrastada con Product Truth, Decision Register, Functional Journey y contratos vigentes; diferenciará lo confirmado de los detalles abiertos. Los apartados de implementación Canvas de v0.20 se excluyen del encargo visual.
- Este cambio afecta a la preparación documental. No modifica el estado técnico de la aplicación ni sus gates.

### Candidata visual para Gerencia — 2026-12-02

- Creado el cuaderno visual v0.1 con 12 pantallas conceptuales, datos sintéticos y explicaciones del propósito, acciones, respuesta y transición.
- Guardados Word, PDF y PNG de pantallas en `09-dossiers/cmms/gerencia/02-pantallas/`. El PDF es una candidata no aprobada; no cambia el estado técnico de la aplicación ni sirve como evidencia de implementación.
- La matriz de cobertura se actualiza a v0.2 para mapear las pantallas realizadas y los límites que se mantienen abiertos. Pendiente: revisión de Rubén y desarrollo del cuerpo narrativo para Gerencia.

## Material anterior de preparación del dossier — sustituido el 2026-12-02

La sección siguiente conserva el registro del trabajo previo. No representa el encargo actual ni convierte el catálogo de 13 láminas en una selección aprobada.
## Preparación del dossier CMMS 2.0 — 2026-12-02

- Reservado `09-dossiers/cmms/README.md` como punto de entrada para reunir evidencia, arquitectura funcional, diagramas, pantallas y materiales de ensamblaje.
- El paquete distingue demo funcional, prototipo, flujo didáctico, capacidades planificadas y conceptos futuros. Aún no contiene narrativa final ni nuevas evidencias de implementación.
- Antes de clasificar pantallas como actuales o demostradas, inventariar por separado la demo funcional, el prototipo y el flujo didáctico para el GC; conservar capturas, recorrido y versión como evidencia.
- El espacio de dossier se centra en contenidos funcionales y visuales; no define la tecnología de implementación.
- Pendientes para cerrar antes de la narrativa: audiencia destinataria y decisión esperada del comité; inventario de pantallas/capturas; caso representativo y fuente de afirmaciones de valor.
- Preparado `09-dossiers/cmms/screens/` con 13 láminas y 20 marcos conceptuales de pantallas, enlazados al Mapa de pantallas V1. Todo el contenido visual está rotulado como concepto; no constituye una captura ni evidencia de ejecución.
- Inventariados por separado el Centro de experiencia P-101 (demostración funcional y pedagógica con validación documentada), el Prototipo 04 AMEF–RCM y el recorrido didáctico de 28 etapas. Las capturas que se seleccionen para el dossier deberán extraerse de esas fuentes y conservar su etiqueta de madurez; el Laboratorio funcional no se considera un entorno de ejecución completo según su propio estado documental.
- La cobertura reúne operaciones, activos, ingeniería de fiabilidad, estándares, planes de proyecto, órdenes de trabajo y programación, además de un concepto futuro de inventario. WS-01…WS-09 permanecen como espacios de trabajo internos; el asistente AMEF no se presenta como compromiso.
- Creada [matriz de narrativa por pantalla](09-dossiers/cmms/screens/narrative-matrix.md), vinculando cada superficie con su propósito, decisión humana, salida, madurez y relación con la evidencia existente.
- Documentado el [plan de capturas auténticas](09-dossiers/cmms/screens/capture-plan.md) para la demo P-101 y el Prototipo 04, con pies, estados a capturar y límites de afirmación.
- Capturas de demo, prototipo y flujo didáctico del GC siguen pendientes como selección y organización editorial dentro del dossier. No se presupone plataforma.
- Añadido el [método reutilizable de escenarios de extremo a extremo y secuencias de pantallas](00-governance/SCENARIO_TO_SCREENBOOK_METHOD_V1.md), aplicado inicialmente al dossier CMMS.
- Preparado el [registro CMMS de cinco escenarios E2E](09-dossiers/cmms/scenarios/SCENARIO_REGISTER_V1.md) y el [paquete sintético P-101 para E2E-01](09-dossiers/cmms/scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json). Es material de secuencia documental: no acredita aprobaciones, política local, eficacia ni un entorno de ejecución completo.
- Preparada la [secuencia visual E2E-01](09-dossiers/cmms/screens/scenario-screen-sequence-e2e-01.html) en diez pasos y 14 marcos conceptuales del catálogo. Se contrastó la coherencia de los pasos con el registro y el paquete P-101; también se revisó en navegador de escritorio la portada y los pasos 4, 7 y 10. Se corrigió el pie final. Siguen pendientes la revisión funcional formal, la comprobación de impresión y las capturas auténticas. No se acredita ejecución, aprobación ni cambio de contratos. Los puntos de control técnicos no cambian; el próximo sigue siendo PA-G01-RUNTIME-MIN.
- Preparada la secuencia conceptual E2E-02 con una fuente TouatGaz real normalizada (Unit 303) y un destino didáctico sintético. Se documenta una devolución justificada porque la frecuencia del origen sigue sin extracción/validación fiable; no se crea una adopción ni se finge el camino feliz pendiente de MSL-G03. El mapa y el paquete de caso mantienen separada la evidencia fuente de los datos sintéticos.
- Preparada la secuencia conceptual E2E-03 de cinco pasos para la rama TIME: previsión → release → MaintenanceOccurrence → WorkOrder idempotente → MaintenanceDueEvent. El caso es sintético y explica el contrato TRG-G01; no acredita flows ejecutados ni política local aprobada. Las variantes METER y CONDITION siguen pendientes de validar sus fuentes e integración.
- Preparada la secuencia conceptual E2E-04 de cinco pasos como variante sintética del P-101 con hallazgo preventivo y WO correctiva separada. WM-G05 respalda el registro, el vínculo de seguimiento, la separación de scope y el cierre técnico. Diagnóstico, prioridad, autorización, roles y workflow local siguen abiertos; la variante no modifica el paquete original E2E-01.
- Preparada la secuencia conceptual E2E-05 para reunir feedback sintético de WO-2041 y revisar su suficiencia. La interacción propuesta mantiene DEMO-REVIEW-P101-001 en OPEN y el plan sin cambios; no declara eficacia ni inventa baseline, tendencia, umbral o criterio. Se actualizó el índice del dossier y el storyboard; los gates técnicos siguen sin cambio.
- Integrada la narrativa del dossier en el [borrador v0.3](09-dossiers/cmms/narrative/dossier-cmms-2.0-borrador-v0.3.md): E2E-01 queda como recorrido base; E2E-02 a E2E-05 se presentan como devolución de fuente, demanda temporal, rama correctiva y revisión de retorno. La [propuesta de validación](09-dossiers/cmms/evidence/propuesta-validacion-funcional-v0.2.md) y la [matriz de evidencia](09-dossiers/cmms/evidence/matriz-afirmaciones-y-evidencias-v0.2.md) incluyen E2E-05. Documento para revisión, no dossier aprobado; no cambia gates técnicos.
- Realizada una comprobación documental interna de E2E-01 a E2E-05. Se corrigió el resumen de E2E-05 en el registro y se añadió su secuencia al paquete 1.1.0; la [revisión documental](09-dossiers/cmms/evidence/revision-documental-escenarios-v0.1.md) detalla controles y asuntos abiertos. No es aprobación funcional; faltan revisión con responsables y revisión visual completa de las secuencias.
- El espacio documental se denomina `09-dossiers/cmms/`; la corrección de nombre no altera los gates técnicos ni funcionales.
- Los gates técnicos y funcionales existentes no cambian con esta preparación documental.

## Auditoría documental del repositorio — 2026-10-13

- [G00 Inventory & Triage](00-governance/audits/2026-10-13-repository-consolidation-g00.md): 300 archivos en main, 12 ramas y 2 PR abiertas; 9 ramas divergentes, 2 sin commits exclusivos. Inventario inicial cerrado; reconciliación archivo-a-archivo G01 pendiente.
- Se conserva main como fuente de verdad vigente; ninguna rama/PR ha sido fusionada o borrada. Las evidencias de componentes históricos requieren comparación y pruebas reales.
- **El gate técnico del proyecto sigue siendo PA-G01-RUNTIME-MIN pendiente**. Esta auditoría no supone nueva prueba SQL, Flow o Studio.

---

## Resumen operativo vigente — 2026-10-09

| Gate / ámbito | Estado documentado | Evidencia y alcance |
|---|---|---|
| MSL-G01 | PASS_WITH_RECORDED_AMBIGUITIES | Fuentes reales TouatGaz normalizadas; algunos valores XLS no extraídos |
| MSL-G02 | PASS_WITH_DEFERRED_TRIGGER_VALUES | Core Standards/JobPlan, ProcedureChecklist opcional V1 |
| TRG-G01 | PASS_CONTRACT | Política, estado, previsión, ocurrencia y evento Due separados |
| WM-G02 | PASS_CONTRACT_WITH_EXTERNAL_PERMIT_BOUNDARY | Execution Package; PTW/LOTO queda fuera de este contrato |
| WM-G03 | PASS_BENCHMARKED_CONTRACT | Planning/Scheduling V1 con benchmark; no validación AS-IS de proyecto |
| WM-G05 | PASS_BENCHMARKED_CONTRACT | Feedback/actuals V1 con benchmark; no validación AS-IS de proyecto |
| DM-G01 | PASS_WITH_OPEN_CONTRACTS | Reconciliación conceptual inicial; los bloqueos siguientes se resolvieron en DM-G02 |
| DM-G02 | PASS_CORE_LOGICAL_MODEL | Freeze del **núcleo técnico**, no de los módulos futuros excluidos |
| DB-G01-RUNTIME | PASS_RUNTIME | 37 tablas de `cmms` comprobadas en `db-omm-dev` según gate fechado 08/10 |
| SP-G01 | PASS_RUNTIME | Stored procedures: inventario, vertical smoke y rollback documentados |
| PA-G01 | DESIGN_READY_FOR_RUNTIME_VALIDATION | 8 contratos de flows; **no equivale a flujos ejecutados** |
| PA-G01-RUNTIME-MIN | **PENDING_RUNTIME / NEXT** | Validación aún no documentada de los dos primeros flows en Power Automate |
| Functional Lab / Power Apps | VALIDACIÓN STUDIO PENDIENTE | Los contratos/fixtures no acreditan implementación real de todos los workspaces |

**Siguiente gate de ejecución:** `PA-G01-RUNTIME-MIN`. Construir y probar `CMMS_CORE_WorkQueue_List` y `CMMS_CORE_WorkOrder_Materialize`, verificando JSON de salida, reintento con `requestId` sin duplicidad, errores funcionales y errores de conector. No desplegar como validado ni replicar los otros seis flows antes del PASS runtime.

**Trabajo posterior, no cerrado por estos gates:** `MSL-G03` (adopción por proyecto), `MSL-G04` (feedback corporativo), validación local del benchmark WM-G03/WM-G05, integración Power Apps/Studio, permiso operativo completo, costes/contratos/facturación, catálogo KPI definitivo e integración IT productiva.

**Fuente de verificación:** [DB-G01 runtime](00-governance/audits/2026-10-08-db-g01-runtime.md), [SP-G01 runtime](00-governance/audits/2026-10-08-sp-g01.md), [PA-G01](00-governance/audits/2026-10-08-pa-g01.md), [DM-G02](00-governance/audits/2026-10-08-data-model-g02.md) y [Decision Register](05-meetings/decisions/DECISION_REGISTER.md).

---

## Registro cronológico y estado funcional previo (cortes históricos)

## Data Model G01 — 2026-10-08

Se ha materializado la capa transversal de datos prevista en `07-it-handoff/04-data/`:

- `domain-boundaries.md`;
- `conceptual-data-model.md`;
- `entity-catalog.md`;
- `relationships.md`;
- `data-dictionary.md`.

Gate: `DM-G01 — Cross-Domain Conceptual Reconciliation` = **PASS_WITH_OPEN_CONTRACTS**.

Reconciliaciones principales:

- `ProposedMaintenanceTask` se normaliza como `MaintenanceRecommendation` en la frontera transversal;
- `PreventiveRecurrence` se expresa como `MaintenanceTriggerPolicy + TriggerRule`;
- `NextDueOccurrence` se separa en `ForecastOccurrence` y `MaintenanceDueEvent`;
- `CorrectiveWorkOrder` se trata como tipo/origen de `WorkOrder`, no como agregado obligatorio separado;
- `Frequency` deja de pertenecer conceptualmente a `MaintenanceActivity` y pasa al dominio Triggering.

**Bloqueo a fecha de DM-G01 (SUPERADO el 08/10):** la congelación física requería MSL-G01/G02 y TRG-G01. El núcleo lógico quedó liberado mediante DM-G02 y el SQL core fue probado en DB-G01-RUNTIME.

---
## MSL-G01 — Source Availability

Auditoría 2026-10-08: **PASS_WITH_RECORDED_AMBIGUITIES**.

El bloqueo quedó resuelto con cuatro paquetes reales TouatGaz (Units 103, 300, 303 y 404/406). Se normalizó como piloto el caso Compressor Unit 303 y se confirmó la separación entre PM/frequency, Job Plan, operaciones, recursos y herramientas.

`MSL-G02 — Core Contracts` queda también en **PASS_WITH_DEFERRED_TRIGGER_VALUES**. `TRG-G01` se superó posteriormente el 08/10; no es el siguiente gate vigente.

Fuente del gate: `00-governance/audits/2026-10-08-msl-g01-source-availability.md`.

---
## WM-G03 — Planning & Scheduling — 2026-10-08

`WM-G03` queda en **PASS_BENCHMARKED_CONTRACT**.

Se ha definido el límite lógico entre Triggering, Planning, Scheduling y Execution, además de entidades candidatas (`PlanningPackage`, `WorkConstraint`, `ReadinessAssessment`, `OperationalCalendar`, `OperationalWindow`, `Crew`, `CrewCapacity`, `ScheduleAssignment`, `ScheduleRevision`).

Al no existir un caso operativo interno disponible, el gate se ha cerrado mediante benchmark oficial de SAP, IBM Maximo y HxGN EAM, manteniendo el diseño como target-product contract y no como copia de un AS-IS local.

---

## PA-G01 — Power Automate — 2026-10-08

`PA-G01` = **DESIGN_READY_FOR_RUNTIME_VALIDATION**.

Se han definido contratos para 8 flows `CMMS_CORE_*`, con respuesta estándar `readState/resultJson/errorCode/errorMessage` e idempotencia controlada mediante `requestId`.

El entorno ChatGPT no dispone de conexión Power Automate para crearlos directamente. El gate runtime mínimo será construir y validar `CMMS_CORE_WorkQueue_List` y `CMMS_CORE_WorkOrder_Materialize` antes de replicar el patrón.

---

## SP-G01 — Stored Procedure Contracts — 2026-10-08

`SP-G01` = **PASS_RUNTIME**.

Se han definido 8 stored procedures core para Power Automate y `cmms.CommandReceipt` para idempotencia por `requestId`.

Static review: PASS. Todos los caminos devuelven el mismo contrato `ReadState / ResultJson / ErrorCode / ErrorMessage`; no se crean roles/usuarios ni se usan operaciones destructivas.

Validación runtime completada en `db-omm-dev`: object inventory PASS, vertical smoke path PASS, rollback PASS.

---

## DB-G01-RUNTIME — 2026-10-08

`DB-G01-RUNTIME` = **PASS_RUNTIME**.

Validación ejecutada manualmente en `db-omm-dev`: 37 tablas creadas y todos los smoke tests de metadata, idempotencia, unicidad e integridad temporal han pasado. Completion time: `2026-10-08T12:27:24.9244720+02:00`.

---

## DB-G01 — Physical SQL Core Design — 2026-10-08

`DB-G01` = **DESIGN_READY_FOR_RUNTIME_VALIDATION**.

Se ha creado un incremento SQL físico aditivo para `db-omm-dev` / schema `cmms` con 37 tablas del core Maintenance Engineering → Triggering → Work Management → Execution.

Artefactos:

- `07-it-handoff/05-sql/DB-G01-physical-core-design.md`;
- `07-it-handoff/05-sql/DB-G01-preflight.sql`;
- `07-it-handoff/05-sql/DB-G01-create-core.sql`;
- `07-it-handoff/05-sql/DB-G01-validate-core.sql`;
- `07-it-handoff/05-sql/DB-G01-static-review.md`.

Static review: PASS. No roles/users, no destructive DROP, no duplicate table/index/constraint names detected.

**Nota histórica:** este era el siguiente gate al terminar el diseño DB-G01. DB-G01-RUNTIME y SP-G01 fueron validados posteriormente el 08/10. La prohibición anterior ya no bloquea sus contratos.

---

## Triggering & Data Model — 2026-10-08

- `TRG-G01 — Triggering Domain Contract` = **PASS_CONTRACT**.
- `WM-G02 — Execution Package` = **PASS_CONTRACT_WITH_EXTERNAL_PERMIT_BOUNDARY**.
- `DM-G02 — Logical Model Freeze` = **BLOCKED_BY_WORK_MANAGEMENT_CORE** *en ese corte intermedio; superado después como PASS_CORE_LOGICAL_MODEL*.

Correcciones estructurales:

- introducido `ProjectMaintenancePlanItem` para vincular actividad reutilizable + asset/contexto;
- introducido `MaintenanceTriggerState` para recurrencia e idempotencia;
- `ForecastOccurrence` permanece derivado;
- `MaintenanceOccurrence` es el puente persistente Triggering → Work Management;
- `MaintenanceDueEvent` queda como evidencia audit del cruce Due/Action;
- una WO puede materializarse en `ReleaseAt`, antes de `DueAt`.

**Nota histórica:** los contratos WM-G03 y WM-G05 se cerraron después como PASS_BENCHMARKED_CONTRACT y DM-G02 pasó. El SQL core ya dispone de un gate runtime documentado.

---

## Baseline canónica 2026-10-02

La consolidación posterior a las reuniones establece dos nuevas fuentes de gobierno:

- `00-governance/CMMS_PRODUCT_TRUTH_BASELINE_V1.md` — Product Truth vigente.
- `05-meetings/decisions/DECISION_REGISTER.md` — decisiones CONFIRMED / SUPERSEDED / OPEN / HOLD.

Regla de precedencia:

```text
meeting evidence
→ post-meeting analysis
→ Product Truth
→ functional contract
→ prototype / fixture / UI
```

Cambios relevantes reconciliados:

- la generación preventiva anual como runtime principal queda sustituida por rolling next due;
- WorkCandidate deja de ser paso universal del preventivo aprobado;
- RCM deja de ser la única vía de creación de mantenimiento gobernado;
- el wizard AMEF queda como experiencia futura, no como modelo persistente ni bloqueo actual.

**Siguiente gate ejecutable del programa:** `PA-G01-RUNTIME-MIN — WorkQueue_List + WorkOrder_Materialize`.

---

## Estado general

CMMS 2.0 mantiene varias líneas funcionales gobernadas en paralelo:

1. **Reliability Engineering / Functional Lab** — journey RCM consolidado y revisado a v1.3.
2. **Maintenance Standards Library** — descripción histórica: después se documentaron MSL-G01/G02 PASS; MSL-G03/G04 siguen pendientes.
3. **Asset Experience Redefinition** — contratos AE consolidados; implementación física sujeta a gates runtime/Studio.
4. **Work Management Discovery v0.3** — rolling preventive, execution package, planner closure y feedback/data-quality ya tienen principios confirmados; contratos operativos siguen parciales.

Principio general:

```text
observe
→ model
→ contract
→ implement small
→ validate real tool
→ promote
```

No se considera validada una capacidad por existir únicamente como documento, mockup o código no probado.

---

# 1. Reliability Engineering / Functional Lab

## Cambio funcional 2026-09-11

La reunión con Hernando y Eduardo corrige una suposición importante:

> RCM no es el único camino para crear un plan de mantenimiento.

Modelo superior actual:

```text
Maintenance Engineering Sources
├── RCM specific engineering
├── Corporate Maintenance Standards
├── OEM / Vendor
└── Expert / historical experience
        ↓
Governed Project Maintenance Plan
        ↓
Work Management
```

### Journey RCM

El Functional Journey pasa a **v1.3**.

Principios consolidados:

- AMEF/FMEA forma parte del análisis RCM;
- RCM es árbol lógico, no scoring;
- P–F termina en fallo funcional, no necesariamente rotura física;
- estrategias mínimas: `TIME_BASED`, `CONDITION_BASED`, `RUN_TO_FAILURE`;
- un mismo equipo puede combinar estrategias;
- riesgo/criticidad sigue configurable por cliente/proyecto;
- P-101 permanece como caso de referencia de la ruta RCM.

### Granularidad de mantenimiento

Regla confirmada:

```text
Maintenance Activity        = unidad planificable / programable / cerrable
Job Plan                    = template reusable de preparación/ejecución
Procedure / Checklist       = detalle paso a paso
```

No debe crearse una actividad CMMS independiente por cada subpaso del checklist salvo regla funcional explícita.

### Workspaces

Los nueve workspaces del caso RCM se mantienen.

WS-05/06 deberán soportar en el futuro `sourceBasis` y provenance, sin asumir que toda actividad procede de RCM.

---

# 2. Maintenance Standards Library

**Estado de este apartado (corte de septiembre):** functional model v0.1, contracts `to_validate`. **Actualización 08/10:** MSL-G01/G02 PASS; permanecen MSL-G03/G04 y los valores trigger heredados por validar.

Fuente:

- `02-functional/process-model/maintenance-standards-library.md`

Modelo:

```text
Historical plans / OEM / RCM / experience
→ Corporate Standard by Equipment Type
→ Project Adoption Snapshot
→ Project Tailoring
→ Published Project Maintenance Plan
```

## Principios confirmados

1. La biblioteca corporativa es baseline, no imposición inmutable.
2. El proyecto puede desactivar, modificar o añadir actividades/frecuencias.
3. El cambio local no modifica automáticamente el master.
4. El aprendizaje del proyecto puede volver mediante propuesta gobernada y nueva versión.
5. Todos los equipos pueden estar en CMMS; la criticidad cambia profundidad/estrategia, no existencia.
6. Equipos críticos/especiales pueden requerir RCM específico; otros pueden usar estándar/OEM/expert judgement.
7. `EquipmentTypeCode` es candidato natural para resolver estándares aplicables.

## Gates

```text
MSL-G01 Source normalization
MSL-G02 Core contracts
MSL-G03 Project adoption/versioning
MSL-G04 Corporate feedback loop
```

No crear una biblioteca demo ficticia antes de MSL-G01/MSL-G02.

## Fuente real candidata

Durante la reunión se mostraron planes históricos para tipos como gas detector, gas turbine y pressure safety valve, con frecuencias, Job Plans, operations, recursos y herramientas.

Esos documentos son evidencia y posible seed del master, pero todavía deben registrarse/normalizarse antes de ser fixtures o datos canónicos.

---

# 3. Functional Lab — impacto de demo

## P-101

P-101 se conserva como RCM Engineering case.

No debe transformarse en ejemplo de biblioteca estándar.

## Segundo tipo de caso futuro

Después de MSL-G01/MSL-G02:

```text
Equipment Type
→ Corporate Standard candidate
→ inspect version/source
→ adopt project snapshot
→ disable / modify / add
→ compare master vs project
→ publish
```

Documento:

- `06-ui-ux/functional-lab/maintenance-standards-extension.md`

No se añade automáticamente un `WS-10`. La biblioteca probablemente necesite una superficie propia tipo Configuration Studio / Library Explorer, pendiente de contrato UX.

---

# 4. Asset Experience Redefinition

Se mantiene el estado consolidado anterior.

## AE-0

`COMPLETE / AE-G0 PASS`.

## AE-1

`COMPLETE / AE-G1 PASS_WITH_DEFERRED_ITEMS`.

Contratos principales:

- `02-functional/asset-master/CMMS_ASSET_EXPERIENCE_CONTRACT_V1.md`;
- `02-functional/asset-master/CMMS_ASSET_DETAIL_READ_CONTRACT_V1.md`.

## AE-2

`COMPLETE / AE-G2 PASS_CONTRACT`.

## AE-3

`CONTRACT COMPLETE / PHYSICAL VALIDATION PENDING`.

## AE-4

`COMPLETE / AE-G4 PASS_CONTRACT`.

Superficies:

```text
AS-01 Assets List
AS-02 Asset Detail
AS-03 Asset Create/Edit
AS-04 Equipment Type Library
```

## AE-5

`CONTRACT PASS / RUNTIME HOLD` para consumo de AssetPlan Industrial Technical 3D.

## AE-6

Primer consumer previsto: `AS-02 Asset Detail`, sujeto a gates runtime/Studio activos.

La revisión 2026-09-11 añade una conexión conceptual útil:

```text
Asset.EquipmentTypeCode
→ candidate Corporate Maintenance Standard
```

pero no modifica los contratos Asset Experience actuales hasta disponer del contrato MSL correspondiente.

---

# 5. Work Management Discovery

**Versión:** v0.3 — revisión 2026-09-25.

La reunión del 25/09 corrige el handoff operacional anterior.

Baseline preventivo:

~~~text
Published Project Maintenance Plan
→ Rolling Next Due
→ Preventive Work Order
→ Execution Package
→ Operations permissive when required
→ Execution + Findings
→ Planner Closure
→ Actuals / KPIs
→ Continuous Improvement
~~~

## Decisiones confirmadas

- no materializar preventivas para toda la vida útil;
- separar forecast anual/presupuesto de WO materializada;
- Work Candidate no es paso universal del preventivo aprobado;
- la no ejecución/retraso debe justificarse;
- documentación técnica del activo debe ser accesible desde la WO;
- si requiere parada, Operaciones debe conceder permisivo;
- hallazgo preventivo que requiere reparación abre rama correctiva;
- Planning asegura feedback fiable y cierre preventivo;
- datos reales alimentan planned-vs-actual, MTBF/MTTR, reporting y mejora continua.

## Gates

### WM-G01 — Process evidence

PARTIAL. Expert walkthrough consistente; contraste con herramienta/proceso real sigue pendiente.

### WM-G02 — Execution Package

**Estado histórico:** PARTIAL-ADVANCED. **Actual:** WM-G02 PASS_CONTRACT_WITH_EXTERNAL_PERMIT_BOUNDARY; PTW/LOTO integral pendiente fuera de alcance.

### WM-G03 — Planning/Scheduling

**Estado histórico:** PARTIAL. **Actual:** TRG-G01 PASS_CONTRACT y WM-G03 PASS_BENCHMARKED_CONTRACT; casuística operativa local, optimización y agrupación automática no validadas.

### WM-G04 — Costs/Contracts

OPEN. El cierre técnico puede preceder al cierre de costes; detalle económico pendiente.

### WM-G05 — Execution Feedback & Data Integrity

**Estado histórico:** PARTIAL / NEW. **Actual:** WM-G05 PASS_BENCHMARKED_CONTRACT; evidencia de procesos reales de proyecto, RCA y KPI definitivo pendientes.

Fuentes:

- 02-functional/process-model/work-management-discovery.md
- 05-meetings/2026/2026-09-25_revision-cmms-work-management-execution-feedback.md
- 05-meetings/01_Analysis/ANL-005_revision-funcional-post-reunion-2026-09-25.md
---

# 6. Secuencia funcional propuesta en septiembre (histórica)

**No representa la prioridad operativa actual.** MSL-G01/G02 ya tienen PASS documentado; consultar el resumen de 2026-10-09 para la secuencia siguiente.

Orden recomendado entonces:

```text
MSL-G01 — normalizar una fuente real
→ MSL-G02 — cerrar core contracts
→ seleccionar fixture real de standard adoption
→ decidir superficie UX de library
→ gate Studio incremental
```

En paralelo, el journey P-101/RCM puede continuar siguiendo sus gates propios sin esperar a completar toda la biblioteca corporativa, siempre que el runtime no hardcodee `sourceBasis = RCM` como única posibilidad.

---

# 7. Riesgos principales

- tratar RCM como única fuente de planes;
- confundir AMEF y RCM como procesos desconectados;
- confundir fallo funcional con rotura física;
- convertir cada checklist step en actividad CMMS;
- mezclar Job Plan, procedimiento y WO sin contrato;
- copiar planes históricos sin provenance/versionado;
- permitir que project overrides muten el master;
- promover aprendizajes al master sin governance;
- hardcodear una frecuencia estándar como universal;
- aplicar automáticamente un estándar por Equipment Type sin validación humana;
- inventar un fixture de biblioteca antes de normalizar una fuente real;
- convertir AS-IS de Work Management en TO-BE sin validación;
- implementar superficies Power Apps antes de sus gates funcionales/runtime.

---

# 8. Fuentes de verdad principales

- `ROADMAP.md`
- `02-functional/process-model/functional-journey.md`
- `02-functional/process-model/human-system-decisions.md`
- `02-functional/process-model/maintenance-standards-library.md`
- `02-functional/process-model/work-management-discovery.md`
- `05-meetings/2026/2026-09-11_revision-cmms-estandares-job-plans.md`
- `05-meetings/01_Analysis/ANL-004_revision-funcional-post-reunion-2026-09-11.md`
- `06-ui-ux/functional-lab/architecture.md`
- `06-ui-ux/functional-lab/implementation-status.md`
- `06-ui-ux/functional-lab/maintenance-standards-extension.md`
- `02-functional/asset-master/CMMS_ASSET_EXPERIENCE_CONTRACT_V1.md`
- `06-ui-ux/CMMS_ASSET_SCREEN_ARCHITECTURE_V1.md`


## Dossier CMMS para Gerencia — candidata v1.0 (2026-12-02)

- Preparada una candidata completa para que Gerencia determine si el recorrido conceptual refleja las decisiones trabajadas durante 2026 y si se debe continuar, corregir o replantear parte del modelo.
- Incluye narrativa ejecutiva, cronología de decisiones y asuntos por confirmar, 12 pantallas con explicación y preguntas de revisión, alcance y siguientes pasos.
- Word/PDF sincronizados; el PDF apaisado se revisó completo (20 páginas). Cada pantalla es conceptual, ficticia y no implementada.
- La candidata no aprueba una solución tecnológica, presupuesto, calendario ni implantación. Los comentarios de Gerencia son el siguiente gate.
- Archivos en `09-dossiers/cmms/gerencia/01-dossier/`; mapa interno de fidelidad y fuentes en `03-trazabilidad/`.


### Infografía del recorrido completo (2026-12-02)

- Añadida infografía de una página en A3 apaisado (PDF y PNG), con las 12 pantallas, rutas de ingeniería, convergencia en el plan del proyecto y ciclo de feedback gobernado por una decisión humana.
- Es un complemento visual de la candidata v1.0; no cambia el estado técnico de la aplicación ni convierte la propuesta en una implementación.
