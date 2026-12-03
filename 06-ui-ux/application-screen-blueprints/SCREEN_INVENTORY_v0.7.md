# CMMS 2.0 — Inventario de pantallas y reconciliación

**Versión:** 0.7  
**Fecha:** 3 de diciembre de 2026  
**Estado:** baseline de diseño reconciliado; la navegación y el recuento final siguen provisionales. Revisión 0.7 cruza los IDs APP-12–APP-31 con Screen Map V1 y aclara que 31 es un baseline de superficies, no un número de páginas.

## 1. Resultado de la consolidación

El baseline provisional enumera **31 superficies candidatas**: 11 para el núcleo de mantenimiento y 20 para dominios añadidos. El dossier visual anterior contiene **33 composiciones** para esas 31 entradas porque APP-04 se representa en tres marcos. Ni 31 superficies ni 33 composiciones equivalen automáticamente a pantallas de navegación definitivas.

La especificación funcional v0.20 define la nueva aplicación de demostración con datos sintéticos y una frontera más estrecha. Excluye, para esta aplicación, permisos, inventario, costes y turnos/bitácora; las integraciones y el flujo correctivo completo tampoco tienen contrato suficiente. Por tanto, las 20 superficies añadidas son **extensiones candidatas de producto**, no compromisos de la primera aplicación.

### Clasificación de madurez

| Banda | Superficies | Lectura |
|---|---|---|
| Núcleo de demostración | APP-01–APP-11 | Candidatas para explicar el ciclo CMMS de extremo a extremo. Su disponibilidad varía: C00/C01 tienen contratos o fixtures candidatos; C02–C07 muestran bloqueos/estados vacíos en el caso actual. |
| Gobierno de estándares | APP-12–APP-14 | Propuesta de mantenimiento y publicación del estándar maestro. La ruta de adopción APP-05 pertenece al núcleo, pero no existe fixture estándar autorizado en el caso actual. |
| Permisos | APP-15–APP-16 | Fuera de la aplicación definida por v0.20; roles y autoridad requieren acuerdo. |
| Integraciones | APP-17–APP-19 | Extensión de discovery; sistemas, protocolos, maestros, seguridad y recuperación no están decididos. |
| Inventario | APP-20–APP-23 | Fuera de la aplicación definida por v0.20. No se debe simular reserva/movimiento como capacidad actual. |
| Costes | APP-24–APP-26 | Fuera de la aplicación definida por v0.20. No usar tarifas o cálculos como reglas aprobadas. |
| Correctivo ampliado | APP-27–APP-31 | El núcleo solo respalda una rama trazable desde hallazgos preventivos; el proceso correctivo completo necesita discovery. |

## 2. Inventario de superficies

### Núcleo de mantenimiento

| ID | Superficie candidata | Tarea / resultado | Capacidad y evidencia |
|---|---|---|---|
| APP-01 | Inicio y selección de caso | Abrir, continuar o reiniciar el escenario sintético; fija el contexto de sesión. | C00; APP-01 propuesto. Estado y progreso solo en memoria de sesión. |
| APP-02 | Explorador de activos | Buscar/filtrar y seleccionar un activo del caso. | C00; fixture actual contiene un único registro candidato P-101. |
| APP-03 | Ficha y contexto del activo | Revisar identidad, contexto disponible, procedencia y rutas siguientes. | C00; campos ausentes y jerarquía no suministrada no se infieren. |
| APP-04 | Ingeniería RCM | Comprender y registrar funciones, fallos, efectos, riesgo y decisiones del árbol. | C01 parcial; la secuencia funcional FL-01–FL-28 no se convierte automáticamente en pasos UI ni en una sola página. |
| APP-05 | Biblioteca y adopción de estándares | Buscar una fuente versionada y decidir si se usa en el proyecto. | C02; adopción bloqueada en el fixture actual porque no existe estándar autorizado. |
| APP-06 | Constructor del Plan del Proyecto | Revisar actividades elegibles, aplicabilidad, fuentes y excepciones. | C03; estado vacío actual. Sin actividades elegibles ni envío a revisión. |
| APP-07 | Revisión y publicación del Plan | Revisar completitud, observaciones y versión publicable. | C03/C04; no hay borrador coherente en el escenario actual. |
| APP-08 | Previsión y trabajo debido | Distinguir previsión, vencimiento, liberación y orden. | C04; la fixture base de este recorrido no tiene política/plan. E2E-01/E2E-03 aportan casos separados de contrato totalmente sintéticos para una vista conceptual, no runtime. |
| APP-09 | Preparación y programación | Revisar paquete, readiness y propuesta de ventana. | C05; E2E-01 incluye preparación y asignación sintéticas; calendarios/capacidad locales no están validados. Compartida por preventivo/correctivo si se confirma. |
| APP-10 | Ejecución y feedback | Registrar actuals, resultados y hallazgos. | C06; E2E-01 aporta orden y actuals sintéticos; no hay ejecución productiva ni conexión runtime. |
| APP-11 | Cierre técnico | Validar feedback y registrar cierre técnico. | C07; WO-04 secundaria. E2E-01 aporta cierre sintético; E2E-05 sigue OPEN y no define una pantalla de eficacia autónoma. |

### Extensiones candidatas

| ID | Superficie candidata | Tarea / resultado | Estado de alcance |
|---|---|---|---|
| APP-12 | Editor del estándar corporativo | Crear/editar borrador de estándar y registrar cambios. | Propuesta; autoridad y reglas editoriales pendientes. |
| APP-13 | Versiones e historial del estándar | Consultar versiones, diferencias e impacto en adopciones. | Propuesta; requiere contrato de versionado y vigencia. |
| APP-14 | Revisión y publicación del estándar | Revisar, devolver, aprobar/publicar o retirar/sustituir. | Propuesta; roles y ciclo de aprobación no acordados. |
| APP-15 | Matriz de roles y permisos | Consultar/configurar acciones por rol y ámbito. | Fuera de v0.20; necesita decisión de negocio y seguridad. |
| APP-16 | Asignación de usuarios y grupos | Asignar identidades a roles y ámbitos. | Fuera de v0.20; identidad corporativa y autoridad pendientes. |
| APP-17 | Registro y estado de integraciones | Consultar conexiones lógicas, propósito y última actividad. | Extensión de discovery; sin sistema externo seleccionado. |
| APP-18 | Configuración y mapeo | Definir dirección y correspondencia de datos. | Extensión de discovery; protocolo y modelo maestro pendientes. |
| APP-19 | Monitor de sincronizaciones | Revisar ejecuciones, errores y recuperación controlada. | Extensión de discovery; idempotencia y límites de reintento por definir. |
| APP-20 | Catálogo de materiales | Buscar materiales, unidades y atributos mínimos. | Fuera de v0.20; requiere modelo de inventario. |
| APP-21 | Existencias por ubicación | Revisar saldos total, disponible y reservado. | Fuera de v0.20; almacenes y políticas pendientes. |
| APP-22 | Disponibilidad y reservas | Vincular y reservar material para una orden. | Fuera de v0.20; regla de bloqueo/advertencia sin aprobar. |
| APP-23 | Movimientos de inventario | Registrar recepción, emisión, devolución o ajuste. | Fuera de v0.20; integridad y permisos pendientes. |
| APP-24 | Parámetros/códigos de coste | Consultar unidades, categorías y tarifas sintéticas. | Fuera de v0.20; no establecer valores corporativos. |
| APP-25 | Captura y revisión de costes | Registrar estimados y reales por orden. | Fuera de v0.20; no hay contrato contable. |
| APP-26 | Análisis de costes | Comparar estimado/real con trazabilidad. | Fuera de v0.20; moneda, valoración y agregación pendientes. |
| APP-27 | Entrada y bandeja correctiva | Registrar solicitud/hallazgo y conservar origen. | Extensión; discovery correctivo pendiente. |
| APP-28 | Triaje y priorización correctiva | Revisar completitud, clasificar y decidir prioridad humana. | Extensión; taxonomía y autoridades pendientes. |
| APP-29 | Evaluación, diagnóstico y alcance | Documentar síntomas, evidencia, diagnóstico y alcance. | Extensión; proceso y datos requeridos pendientes. |
| APP-30 | Conversión y autorización de orden correctiva | Convertir solicitud en orden con referencias y control de autorización. | Extensión; estados, permisos y flujo no acordados. |
| APP-31 | Revisión correctiva y seguimiento | Revisar reparación, causa y seguimiento. | Extensión; eficacia y criterios de cierre requieren definición. |

## 3. Reconciliación de fuentes

| Hallazgo | Evidencia | Tratamiento en este inventario |
|---|---|---|
| El número 31 es una propuesta de superficies, no una IA final. | Mapa provisional v0.1 aclara que el recuento debe contrastarse con tareas. | Mantener IDs estables para trazar el trabajo; no fijar menú final ni contar modales como pantallas. |
| El dossier visual presenta 33 composiciones asociadas a 31 IDs. | Páginas 09–41; APP-04 ocupa tres composiciones. | Contar superficies en el inventario y marcos en el dossier por separado. |
| El mapa ampliado excede el perímetro de la nueva app v0.20. | v0.20 §3.1 y decisión de alcance del 24-nov. | APP-15/16 y APP-20–26 fuera de la app; APP-17–19 y APP-27–31 requieren discovery. APP-12–14 siguen siendo extensiones no aprobadas. |
| El estándar no puede adoptarse en el estado actual. | Contratos C02/C03: no existe estándar fixture autorizado ni actividad elegible. | APP-05 y APP-06 muestran bloqueo/estado vacío; no representar éxito de adopción o envío a revisión. |
| APP-06 visual anterior mostraba actividades y acción activa pese al contrato C03; la versión v0.2 se conserva por trazabilidad y la v0.3 del lote 03 es la referencia conceptual vigente. | Comparación con el objetivo C03: no hay actividades elegibles. | La versión visual v0.2 queda como referencia histórica. La referencia vigente del lote 03 es v0.3, con el shell alineado y el estado vacío/acción deshabilitada. |
| El material P-101 no está ratificado como fixture de la nueva app. | C00 señala conflictos entre fixture antigua y demo JS; datos sintéticos. | APP-01–03 marcan el caso como candidato, no muestran valores de ingeniería disputados y no inventan proyecto/jerarquía. |
| Metadatos de C00 no son coherentes entre nombre y cabecera. | El archivo se denomina v0.3; su contenido indica Version 0.2. | Registrar como pendiente editorial; citar el contenido leído, no inferir que el número mayor resuelve el conflicto. |

## 4. Ruta RCM y agrupación

La fuente funcional describe FL-01–FL-28 como etapas de razonamiento y propone nueve workspaces. Esta relación es un **mapa de cobertura para diseñar**, no una aprobación de correspondencia uno-a-uno entre etapa y pantalla.

| Grupo de etapas | Cobertura candidata | Nota |
|---|---|---|
| FL-01–FL-03: contexto, límites y preparación de datos | APP-02/APP-03 y entrada APP-04 | Contexto de activo; mostrar solo datos disponibles. |
| FL-04–FL-06: funciones, fallos y modos | APP-04 | Ingeniería funcional; separar conceptos y evidencia. |
| FL-07–FL-11: efectos, consecuencias y riesgo | APP-04 | Riesgo configurable; no inventar matriz ni scoring. |
| FL-12–FL-16: lógica de decisión RCM | APP-04 | Representar preguntas, respuesta, evidencia, branch, factibilidad/efectividad y confirmación humana. |
| FL-17–FL-22: comparación aplicable, actividad, intervalo, recursos y alcance del plan | APP-04/APP-06 | C01 parcial; actividades de C03 no elegibles en fixture actual. |
| FL-23–FL-26: trazabilidad, calidad, revisión y aprobación | APP-06/APP-07 | No hay plan actual listo para revisión. |
| FL-27–FL-28: ejecución, eficacia y mejora continua | APP-11 | No evaluable sin plan y actuals trazables. |

## 5. Reglas de diseño del siguiente lote

- Aplicar CMMS Premium Screen Standard V1, CMMS Page Header Hierarchy V1 y CMMS Component Catalog V1.
- Mantener shell compartido, pero elegir arquetipo por tarea. No forzar un dashboard o plantilla única.
- Orden estructural: navegación → identidad de página → tira de contexto → resumen/gate opcional → workspace.
- La geometría/tokenización definitiva queda TO_VALIDATE hasta el gate de Power Apps Studio.
- Las pantallas visuales son conceptos. No declarar VISUAL_APPROVED ni VALIDATED_CMMS.
- Antes de diseñar cada superficie, registrar usuario/tarea, criterio de éxito, arquetipo, componentes compartidos candidatos, datos disponibles, estados, acción humana y siguiente transición.
- Aplicar decisiones por permiso solo cuando exista una matriz autorizada; mientras tanto, marcar permisos productivos como NOT_DEFINED. Los conceptos pueden mostrar solo el rol genérico de participante de revisión funcional.

## 6. Fuentes base

- CMMS_MAPA_ESCENARIOS_PANTALLAS_BASELINE_PROVISIONAL_v0.1.md (Library, 3-dic-2026): mapa 31 y escenarios E2E.
- CMMS_NEW_APPLICATION_FUNCTIONAL_SPEC_DRAFT_v0.20.md (Library; fecha 25-nov-2026): perímetro de aplicación, capacidades C00–C07 y límites.
- CMMS_Interaction_Dossier_v0.2.docx (Library, 2-dic-2026): pantallas APP-01–APP-11, overlays, estados y transiciones propuestas.
- CMMS_C00_Target_Screen_Contract_v0.3.md (Library): contrato C00; el encabezado interno declara v0.2, pendiente de reconciliación editorial.
- CMMS_PREMIUM_SCREEN_STANDARD_V1.md, CMMS_PAGE_HEADER_HIERARCHY_V1.md, CMMS_COMPONENT_CATALOG_V1.md y Functional Lab design-system.md/architecture.md (repositorio cmms-2.0-knowledge).

## 7. Gate recomendado — revisión 0.6

Los lotes 01–04 cubren APP-01–APP-11 como conceptos, con APP-06/07 internos al mismo PMP-02 y APP-08 como PMP-T01 interno. APP-08–APP-11 usan exclusivamente E2E-01 sintético. C04–C07 tienen contratos, pero esta historia no es runtime. El cruce restante se documenta en [APP-12–APP-31 / Screen Map](APP12-31_CANONICAL_SCREEN_CROSSWALK_v0.1.md). Mantener provisional el recuento final hasta aprobar tareas, destinos y alcance.


## 8. Aclaración de datos candidatos C01 — revisión 0.3

El contrato C01 v0.3 y la fixture versionada NAPP-P101-SYN-001 permiten representar para revisión los valores candidatos de la ruta RCM —incluido 120 m³/h y 6 bar— siempre que cada cifra mantenga su etiqueta de sintético/candidato/no aprobado. Se excluye el objeto demo antiguo P-101A/P-101B con 450 m³/h y 5,5 bar, por ser una fuente sin versión que contradice los JSON versionados. Esta decisión selecciona la fuente coherente para el concepto; no ratifica el escenario con negocio o Ingeniería.

En APP-01–APP-03 los valores técnicos se mantienen fuera del primer recorrido visual para evitar presentarlos como confirmados. APP-04 puede mostrarlos junto a su procedencia y estado. P–F 45 días, ventana 14 días, intervalo 21 días, detectabilidad 85% y respuestas RCM también siguen siendo candidatos/ilustrativos; el perfil de riesgo 5×5 continúa TO_VALIDATE y no se calcula puntuación.

La maqueta APP-04 y su contrato de detalle están en el [Lote 02 — APP-04](batches/BATCH_02_APP04_RCM_ENGINEERING_v0.1.md).


## 9. Estado del lote 03 — revisión 0.5

APP-05–APP-07 tienen contratos conceptuales y referencias visuales en el [Lote 03 — Estándares y Plan v0.2](batches/BATCH_03_APP05-APP07_STANDARDS_AND_PROJECT_PLAN_v0.2.md). El caso continúa sin fuente autorizada C02, sin actividades elegibles en C03 y sin versión de plan. APP-05 mantiene búsqueda/adopción deshabilitadas; APP-06 muestra cero actividades y dos orígenes pendientes; APP-07 muestra `NO_DRAFT / NO_EVALUABLE`. APP-05 corresponde a MSL-01; APP-06/07 son estados del mismo PMP-02, no destinos independientes de menú. Las transiciones de sección no transfieren, adoptan ni persisten datos. La UI se rotula en inglés; las referencias visuales son conceptos sin validación en Studio.


## 10. Cruce con Screen Map V1 — revisión 0.7

El conteo APP-01–APP-31 sigue siendo un baseline de superficies candidatas, no una arquitectura de navegación. Para el lote 03, el Screen Map V1 propone MSL-01 como destino principal de biblioteca; PMP-02 como pantalla secundaria de edición/revisión/publicación; y PMP-T01 como vista interna. Por tanto, APP-06 y APP-07 no deben sumarse como dos entradas de menú ni como dos entidades/páginas canónicas. Los demás IDs APP requieren el mismo cruce antes de cerrar el número de superficies finales. Para APP-08–APP-11, el Screen Map V1 propone respectivamente PMP-T01 (interna), SCH-01 (principal), WO-03 (secundaria, con WO-T01 interna) y WO-04 (secundaria). La aplicación se diseña con interfaz en inglés; documentación y dossier pueden permanecer en español. El cruce del resto de candidatos está en [APP-12–APP-31 / Screen Map](APP12-31_CANONICAL_SCREEN_CROSSWALK_v0.1.md). La correspondencia y estados de APP-08–APP-11 se detallan en [Lote 04](batches/BATCH_04_APP08-APP11_TRIGGERING_TO_CLOSURE_v0.1.md).


## 11. Estado del lote 04 — revisión 0.6

APP-08–APP-11 están descritas en el [Lote 04 — Previsión, programación, ejecución y cierre](batches/BATCH_04_APP08-APP11_TRIGGERING_TO_CLOSURE_v0.1.md). El contrato usa exclusivamente la variante sintética CMMS-E2E-01 (`CMMS-DEMO-P101-001`); no combina la fixture vacía APP-05–APP-07. APP-08 mapea a PMP-T01 interno, APP-09 a SCH-01, APP-10 a WO-03 con WO-T01 interna y APP-11 a WO-04. Fechas, política, plan, WO, asignación, feedback y cierre son narrativos; calendario, permisos, runtime y eficacia local no están validados. APP-11 no constituye una pantalla autónoma de eficacia.


## 12. Cruce de APP-12–APP-31 — revisión 0.7

El [cruce con Screen Map V1](APP12-31_CANONICAL_SCREEN_CROSSWALK_v0.1.md) clasifica cada ID como posible vista interna/acción contextual, destino futuro, o capacidad sin contrato/autoridad suficiente. APP-20–APP-23 se agrupan como candidatos INV-01/INV-02; costes, permisos, integraciones y flujo correctivo no se convierten en pantallas implementables por existir un ID provisional. El número 31 no equivale a 31 páginas de navegación.
