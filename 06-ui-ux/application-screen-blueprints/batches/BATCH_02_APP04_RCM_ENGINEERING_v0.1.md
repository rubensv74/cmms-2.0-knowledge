# Lote 02 — Ingeniería de fiabilidad RCM

**Superficie:** APP-04  
**Capacidad:** C01 — Reliability Engineering  
**Versión:** 0.1 · **Fecha:** 3 de diciembre de 2026  
**Estado:** contrato de diseño y concepto visual propuestos. No es regla RCM aprobada, aplicación construida ni evidencia de ejecución en Studio.

## 1. Objetivo de la superficie

**PRIMARY_USER_TASK**  
Recorrer y explicar la lógica de decisión RCM para un modo de fallo del caso sintético, revisar evidencia candidata y entender qué estrategia/tarea propone la fixture.

**SUCCESS_CRITERION**  
La persona puede seguir desde la función del activo hasta una propuesta condicionada, distingue evidencia, respuesta candidata y juicio humano, y comprende que cambiar la primera respuesta puede suspender la propuesta dependiente. No se crea una actividad de plan ni se aprueba una instrucción real.

**PRIMARY_ARCHETYPE**  
Operational Review Workspace (provisional), con un foco de análisis claramente acotado y salida de recomendación visible.

**SECONDARY_PATTERNS**  
Context panel / Object Context; decision flow; provenance badges; inline help/evidence overlay.

**PREMIUM_COMPONENTS**  
Shell de navegación, Page Header, Case Context Strip, Context Panel, Question/Decision Card, Candidate Status Badge, Evidence Drawer/Modal. Todos son candidatos a reutilización o adaptación; no se declara ninguno VALIDATED_CMMS por aparecer en este concepto.

## 2. Autoridad y datos disponibles

| Fuente | Autoridad de diseño |
|---|---|
| Functional Journey v1.3 | Define 28 etapas RCM y nueve grupos de workspace como hipótesis de agrupación; una etapa no equivale automáticamente a una pantalla. |
| C01 Engineering Contract v0.3 | Fuente funcional inmediata para propósito, datos, cambios de respuesta, ramificación, estados, salida y límites. |
| Fixture NAPP-P101-SYN-001 v0.1 | Escenario candidato para C00/C01. Estado CANDIDATE_NOT_APPROVED; nunca se presenta como regla o registro aprobado. |
| CMMS Premium Screen Standard V1 / Page Header Hierarchy V1 | Shell común, jerarquía, estados y visual gate; geometría exacta aún TO_VALIDATE. |
| Component Catalog V1 | Candidatos y necesidades; no certifica que un componente exista/funcione en la app destino. |
| C01 objetivo HTML anterior | Referencia de composición únicamente; no manda sobre el contrato, el estándar actual ni el estado de la fixture. |

**DESIGN_AUTHORITY_GAP**  
No hay Canvas App destino, baseline YAML conectado, render actual de Power Apps Studio, tokens de marca adoptados ni componentes CMMS validados. APP-04 es una composición de destino para revisión; la geometría, los tokens y la reutilización quedan provisionales.

### Uso de P-101

La fixture versionada de trabajo elige P-101 y los valores 120 m³/h / 6 bar de los JSON versionados. Excluye el objeto demo antiguo que contradice esos datos con P-101A/P-101B y 450 m³/h / 5,5 bar. Esta prioridad resuelve qué valores puede mostrar el concepto, **no ratifica el caso con Ingeniería ni con negocio**.

La pantalla puede mostrar los valores permitidos por el contrato solo con etiqueta cercana: SINTÉTICO / CANDIDATO / NO APROBADO. No se muestran como placa técnica, deber de operación ni instrucción aprobada.

## 3. Composición de la pantalla

La imagen del lote representa el estado candidato inicial: primera respuesta = Sí.

### N0 — Navigation

- Sidebar CMMS común; APP-04 activa.
- Navegación no implementa por sí sola roles ni autorización.
- No presentar Inventario, Costes, Integraciones o Permisos como capacidades de esta app.
- Rutas visibles del núcleo son una hipótesis de shell; no un mapa final aprobado.

### N1 — Page Identity

- Título: “Ingeniería de fiabilidad”.
- Subtítulo: explica que la persona revisa lógica y propuesta, y que la decisión final le corresponde a una persona.
- Ayuda “Cómo funciona” abre explicación conceptual breve.
- Reiniciar es una utilidad secundaria; no se presenta como acción primaria de negocio.

### N2 — Case Context Strip

- Caso P101-AMEF-RCM-001; activo P-101; contexto de demostración.
- Insignias persistentes: “ILUSTRATIVO · NO APROBADO” y “Solo sesión local”.
- No se infiere ProjectId/ProjectCode, jerarquía ADR ni criticidad.
- El contexto permanece visible en APP-04 y en sus vistas secundarias.

### Hero/contexto del análisis

- La imagen de bomba se rotula “Ilustración de tipo · no es una foto verificada”.
- Función candidata y modo foco FM-03 aparecen como contexto del análisis.
- FM-03 no es un selector en esta vista. FM-01 puede mencionarse únicamente como referencia no analizada si el layout lo requiere.
- Efectos local, sistema y operacional se muestran como efectos candidatos; no se convierten en una criticidad, KPI o puntuación.

### Workspace

La composición amplia tiene tres regiones alineadas:

1. **Contexto del análisis:** función, deber técnico candidato, modo FM-03 y efectos por nivel.
2. **Lógica de decisión RCM:** pregunta con respuesta local editable, evidencia/valores candidatos y rama explicable. Badge “Sin puntuación acumulada”.
3. **Propuesta del escenario:** estrategia y tarea candidatas, intervalos y detectabilidad con estado/procedencia junto a cada valor.

La imagen hero reside dentro del contexto de activo/función, no como banner decorativo que desplace el trabajo de decisión.

## 4. Contrato de datos de pantalla

| Región / campo | Fuente conceptual | Estado y tratamiento |
|---|---|---|
| fixtureId | Fixture | NAPP-P101-SYN-001; identifica fuente de demostración. |
| caseId | Fixture | P101-AMEF-RCM-001; no equivale a proyecto. |
| assetCode / equipment type | Fixture | P-101 / PUMP_CENTRIFUGAL_HORIZONTAL; candidato sintético. |
| technicalDuty.flow / pressure | Fixture | 120 m³/h y 6 bar; etiqueta CANDIDATE_SYNTHETIC junto al dato. |
| focusFailureMode | Fixture | FM-03, degradación de rodamientos; foco informativo, no selector. |
| effects.local/system/operational | Fixture | Aumento progresivo de vibración/temperatura; pérdida de estabilidad/posible daño secundario; reducción de capacidad/posible parada. Todo ilustrativo. |
| candidateResponses.evident | Fixture + override de sesión | Boolean/unknown; por defecto Sí; las alternativas No y No se sabe modifican solo sesión. |
| candidateResponses.detectable | Fixture | Sí, candidata. La pantalla muestra el valor y la evidencia; no implica regla aprobada. |
| pfIntervalDays / interventionWindowDays | Fixture | 45 / 14 días; valores ilustrativos, no política local. |
| candidateResponses.technicallyFeasible / effectivePolicy | Fixture | Sí, ambas candidatas y pendientes de revisión humana. |
| proposedStrategy | Fixture | CONDITION_BASED; se muestra como candidatura, nunca aprobación. |
| proposedTask | Fixture | Medir vibración global, espectro y temperatura en puntos DE/NDE; registrar carga y comparar tendencia. |
| intervalCandidate | Fixture | 21 días, TO_VALIDATE; no crea TriggerPolicy, DueAt ni ReleaseAt. |
| detectionProbabilityPercent | Fixture | 85%; ilustrativo, no cálculo mostrado por la app. |
| riskProfile | Fixture | 5×5 TO_VALIDATE; no mostrar 4/3/3 como scoring, no aplicar cálculo ni presentar una matriz como regla universal. |

No incluir costes, repuestos/stock, permisos, PTW/LOTO, criticidad aprobada, ID de proyecto, aprobación, plan publicado, TriggerPolicy, fecha de vencimiento, Work Order ni datos de ejecución.

## 5. Interacciones y comportamiento

### 5.1. Primera respuesta: “¿El fallo es evidente durante la operación normal?”

| Respuesta elegida | Estado visible | Efecto sobre la propuesta |
|---|---|---|
| Sí | “Edición local” si se cambió respecto a la fixture; rama candidata visible. | Mostrar estrategia y tarea de fixture como candidatas, con sus etiquetas. |
| No | Rama sin resolver con explicación. | Suspender/ocultar estrategia y tarea dependientes; no inferir fallback. |
| No se sabe | Rama sin resolver con explicación. | Suspender/ocultar estrategia y tarea dependientes; no inferir alternativa. |

- Control tipo opciones segmentadas, accesible por teclado y con estado seleccionado además del color.
- Cambiar respuesta modifica estado de sesión; no toca la fixture de origen.
- La primera respuesta determina la dependencia de la propuesta según C01 v0.3.
- Reiniciar restaura exactamente la respuesta inicial de la fixture y elimina el override local.

### 5.2. Otras preguntas RCM

- “¿Se puede detectar la degradación antes del fallo funcional?” muestra Sí candidata y la evidencia P–F 45 días / ventana 14 días.
- “¿La tarea propuesta es técnicamente viable y eficaz?” muestra Sí candidato con exigencia de revisión humana.
- Esta versión no infiere una ruta alternativa nueva al editar estas respuestas, pues C01 no define esa lógica. No ofrecer controles que aparenten una rama de negocio aún no especificada.
- Toda pregunta visible conserva respuesta, estado y procedencia próximos entre sí.

### 5.3. Evidencia y vistas secundarias

| Acción | Respuesta | Destino / resultado |
|---|---|---|
| Cómo funciona | Ayuda conceptual de preguntas, respuesta, evidencia, rama y decisión humana. | Modal informativo; cerrar devuelve a APP-04 sin alterar estado. |
| Revisar evidencia | Abre drawer/modal de procedencia: fixture, estado candidato, fuente y límites. | Overlay no transaccional; no permite aprobar. |
| Ver propuesta de tarea | Navega a una subvista dentro de APP-04 con definición, técnica, puntos DE/NDE, intervalo y límite de aceptación candidato. | “Volver a decisión” conserva respuestas locales. No inserta actividad en C03. |
| Reiniciar demostración | Si no hubo edición, restaura directamente; si hubo override, pide confirmación. | Overlay de confirmación; cancelar conserva; confirmar restaura la fixture local. |
| Navegar a contexto | Regresa a APP-03 conservando caso/activo en la sesión. | Al volver, restaura selección y edición local de C01 mientras dure la sesión. |
| Continuar hacia plan | No está habilitado como envío de negocio. | C03 no recibe actividad: fixture actual sin plan/actividades elegibles y contrato de aceptación C01→C03 no cerrado para la app. |

La propuesta puede ser inspeccionada y discutida; no se acepta, aprueba, publica ni materializa desde este prototipo.

## 6. Estados y recuperación

| Estado | Presentación |
|---|---|
| Inicial candidato | Respuestas de fixture; etiquetas visibles; propuesta candidata si evident = Sí. |
| Editado en sesión | Badge “Edición local”; acción de reinicio disponible. |
| Rama suspendida | Mensaje “La respuesta deja la ruta sin resolver”; propuesta dependiente oculta. |
| Fixture no disponible/inválida | Estado explicativo local; no simular error de backend. |
| Contexto de caso/activo ausente | No mostrar análisis huérfano; regreso guiado a APP-03/APP-02 con explicación. |
| Evidencia incompleta | Conservar estado no evaluable/candidato; no rellenar dato ni aplicar scoring. |
| Vista compacta/móvil | Contexto → preguntas → propuesta; sin columnas comprimidas ni scroll horizontal. |

## 7. Permisos y autoridad humana

- Rol de producción: **NOT_DEFINED** para esta aplicación.
- Persona de la demo: participante de revisión funcional, no identidad ni rol autenticado.
- Responder/reiniciar cambia solo estado local.
- “Revisar evidencia” es consulta.
- No existe aprobar, publicar, aceptar actividad, autorizar orden ni cambiar una fuente maestra.
- Antes de añadir acciones persistentes se requiere matriz rol × acción × ámbito, autoridad, auditoría y contrato de persistencia. El aspecto disabled no debe fingir una denegación de seguridad real.

## 8. Transiciones

| Origen | Acción | Precondición / gate | Destino | Estado conservado |
|---|---|---|---|---|
| APP-03 | Iniciar análisis RCM | Caso y activo candidato seleccionados | APP-04, estado inicial | caseId, fixtureId, assetCode |
| APP-04 | Cambiar respuesta evident | Sesión local activa | APP-04, rama correspondiente | override local + procedencia |
| APP-04 | Revisar evidencia | Hay fixture candidata | Overlay de evidencia | Estado de decisión inalterado |
| APP-04 | Ver propuesta | evident = Sí y propuesta disponible | Subvista APP-04 / propuesta | Respuestas y contexto local |
| Subvista propuesta | Volver a decisión | Siempre | APP-04 | Estado local preservado |
| APP-04 | Volver a contexto | Contexto seleccionado | APP-03 | Caso, activo y cambios C01 en memoria |
| APP-04 | Reiniciar | Confirmación si hay cambios | APP-04 inicial | Limpia cambios locales |
| APP-04 | Pasar a C03 | No disponible en esta versión | Se conserva en C01 para revisión | No se emite ni persiste actividad |

## 9. Accesibilidad y responsive

- Orden de lectura: identidad de página → contexto caso/activo → contexto analizado → pregunta y alternativas → explicación de rama → propuesta → acciones.
- Respuesta seleccionada, candidato/no aprobado, edición local, valor TO_VALIDATE y rama suspendida comunican estado con texto/icono, no solo color.
- Mantener foco visible, etiquetas accesibles, targets amplios y orden lógico.
- Sin ayudas dependientes de hover; modales con título, descripción, cierre y foco de retorno.
- En tablet, permitir que la propuesta pase debajo de la lógica si no cabe a densidad legible.
- En móvil, apilar regiones; evitar barra de progreso horizontal que recorte etiquetas.
- No fijar breakpoints, alturas ni tokens numéricos antes del gate Foundation en Studio.

## 10. Criterios de aceptación para revisar el concepto

1. C01 contiene AMEF/FMEA dentro del razonamiento RCM; no es una pantalla AMEF independiente.
2. La superficie representa el modo FM-03 como foco no seleccionable.
3. No existe scoring RCM acumulado ni matriz 5×5 tratada como regla universal.
4. Si evident cambia a No/No se sabe, la estrategia y tarea dependientes dejan de mostrarse y no aparece un fallback inventado.
5. Cada cifra candidata tiene etiqueta cercana y no puede leerse como dato operativo aprobado.
6. La imagen del activo se presenta como ilustración de tipo, no como foto verificada.
7. No aparecen botones de approve/publish/create plan/create work order.
8. Evidencia y propuesta abren vistas secundarias sin alterar el estado de decisión.
9. C01 nunca crea una actividad, plan, trigger, vencimiento u orden productiva.
10. La composición mantiene alineación, breadcrumbs legibles y sin solapes/clipping en revisión estática.
11. La revisión de imagen valida solo esta referencia conceptual; Studio, funcionamiento Canvas y aprobación del negocio permanecen pendientes.

## 11. Referencia visual y gate

- [APP-04 · Ingeniería de fiabilidad RCM](../assets/APP-04_Reliability_Engineering_v0.1.png)

**Siguiente gate real:** aprobación visual/conceptual del workspace por Rubén y, en una fase distinta, revisión funcional del caso RCM por la autoridad de Ingeniería. No se puede declarar aprobado el método a partir de la imagen.
