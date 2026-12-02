# Guion maestro narrativo CMMS 2.0 — candidata v0.1

**Fecha:** 2 de diciembre de 2026  
**Estado:** candidata documental para revisión funcional; no aprobada como relato de producto ni como baseline de requisitos.  
**Caso conductor:** P-101, datos sintéticos, acotado a contexto del activo y ruta de ingeniería RCM (C00–C01).  
**Propósito:** servir de fuente común para dos salidas: una historia visual para Gerencia y un paquete funcional-técnico que incluya el script de pantallas.

## 1. Decisión editorial

El dossier se explicará mediante la evolución de un caso, no mediante una colección de fichas o pantallas completas. Cada escena ayudará a entender una pregunta de negocio, quién decide, qué aporta el sistema y qué información necesita el paso siguiente.

El guion maestro es el artefacto intermedio. De él salen dos ramas:

| Salida | Qué recibe del guion maestro | Para quién |
|---|---|---|
| A. Historia para Gerencia | Propósito, contexto, decisiones, recorrido visual, límites y preguntas para comprobar si la propuesta responde a las necesidades tratadas en reuniones. | Gerencia y representantes funcionales. |
| B. Definición del producto | Script de pantallas derivado de las escenas, fichas de datos y componentes, requisitos funcionales, excepciones, trazabilidad y entradas para las decisiones técnicas. | Equipo funcional, UX, arquitectura e IT. |

Las dos salidas comparten los mismos identificadores de escena, datos y decisiones. El dossier para Gerencia traduce el detalle a lenguaje claro; el paquete de producto lo conserva con precisión suficiente para especificar la experiencia y revisar su integridad.

## 2. Qué permite afirmar hoy la evidencia

| Afirmación | Estado | Fuente y límite |
|---|---|---|
| El alcance funcional que se está explorando conecta contexto del activo, ingeniería, plan del proyecto, demanda, preparación, ejecución y revisión. | Modelo funcional documentado; baseline global aún no aprobado. | Especificación funcional v0.20 y registro C00–C07. El alcance del documento no equivale a implementación integrada. |
| RCM integra AMEF y conserva la decisión de ingeniería en manos humanas. | Principio funcional documentado. | Functional Journey y matriz Persona vs Sistema. No se debe mostrar una puntuación universal que determine automáticamente la política. |
| P-101 es un caso candidato con datos sintéticos para explorar C00–C01. | Caso sintético candidato. | CMMS_NEW_APP_CASE_P101_SYNTH_v0.1; no representa un activo operativo ni una decisión aprobada. |
| El fixture preparado para la nueva aplicación sustenta contexto y análisis RCM, no el ciclo completo. | Límite explícito del fixture. | Especificación funcional v0.20: no incluye plan publicado, TriggerPolicy, ReleaseAt, DueAt, órdenes ni actuals históricos. |
| Hay contratos para triggering, work management y feedback que describen separaciones y responsabilidades. | Contratos funcionales; validación local/runtime pendiente. | Los contratos no demuestran que los flujos, pantallas o políticas locales estén implementados. |
| La ruta de estándares puede coexistir con RCM y converger en el plan del proyecto. | Ruta funcional documentada; adopción y workflow con validaciones pendientes. | Maintenance Standards Library y Functional Journey. El caso Unit 303 de TouatGaz acaba en devolución por frecuencia sin validar; es un caso separado, no una adopción exitosa de P-101. |
| El catálogo IAP puede orientar la elección de patrones y componentes visuales. | Fuentes candidatas; componente concreto no seleccionado ni validado en CMMS Studio. | IAP DESIGN.md declara adopción propuesta. El catálogo de fuentes está fechado 11-oct-2026 y no certifica el runtime; las 30 capacidades no son 30 controles Canvas. |

### Diferencia de alcance entre paquetes

El registro documental E2E-01 y su paquete P-101 narran pasos posteriores hasta ejecución y revisión con datos sintéticos. El fixture de la nueva aplicación descrito en v0.20 solo cubre C00–C01. Son paquetes distintos, con finalidades y estados distintos; su separación no demuestra por sí sola una contradicción funcional. No se debe trasladar al prototipo actual el plan, las fechas, la orden, las lecturas o los resultados del paquete E2E sin reconciliar primero cuál es la fuente sintética autorizada para cada producto documental.

La [infografía del recorrido completo CMMS v1.0](../gerencia/01-dossier/Infografia_Recorrido_Completo_CMMS_v1.0.pdf) se conserva como mapa conceptual de orientación para el ciclo amplio. No se sustituye por el piloto C00–C01, pero debe llevar etiquetas de madurez por tramo para que su amplitud visual no se interprete como cobertura ya implementada o fixture completo.

También existe un storyboard previo centrado en P-204 y una guía de bombas sintética. No se usa como caso conductor: el registro actual de escenarios identifica P-101 como candidato y la ruta real de Unit 303 como devolución por evidencia insuficiente.

## Trazabilidad de escenas a reuniones y evidencia

Las decisiones de reuniones gobiernan el sentido funcional de la historia; la especificación v0.20 y el fixture delimitan los datos que pueden representarse. Una reunión no valida por sí sola el contenido concreto del fixture P-101.

| Escenas / tramo | Reunión o decisión trazable | Qué respalda | Discrepancia o límite que se debe mostrar |
|---|---|---|---|
| SC-01–SC-02 · contexto, función y punto de partida | [Revisión del 31-jul-2026](../../../05-meetings/2026/2026-07-31_revision-amef-rcm-mantenimiento-basado-riesgo.md); DEC-001; requisitos de contexto de v0.20. | El razonamiento empieza por activo/contexto y función, no por una tarea heredada. | La reunión no valida campos concretos del fixture actual; la escena solo puede mostrar claves existentes en el esquema P-101 v0.1. |
| SC-03–SC-04 · fallo, efecto, evidencia y riesgo | [Revisión del 14-ago-2026](../../../05-meetings/2026/2026-08-14_revision-modelo-conceptual-amef-rcm.md); DEC-002–004. | AMEF integrado en RCM; riesgo configurable; árbol RCM sin scoring; autoridad humana trazable. | No fijar una matriz 5×5, valores de riesgo o evidencia del caso sin cotejarlos con el fixture y el perfil aplicable. |
| SC-05–SC-06 · alternativas, recomendación y decisión | [Revisión del 14-ago-2026](../../../05-meetings/2026/2026-08-14_revision-modelo-conceptual-amef-rcm.md); [revisión del 11-sep-2026](../../../05-meetings/2026/2026-09-11_revision-cmms-estandares-job-plans.md); DEC-003–008. | La decisión técnica no se automatiza y el trabajo puede apoyarse en RCM, estándar/OEM o experiencia según el activo. | Perfil de riesgo, regla concreta, autoridad local y aprobación del resultado de P-101 permanecen por validar. |
| SC-07 · siguiente capacidad y rutas | [Revisión del 11-sep-2026](../../../05-meetings/2026/2026-09-11_revision-cmms-estandares-job-plans.md); DEC-005–009. | RCM y estándar son rutas distintas que pueden converger; actividades, Job Plans, procedimientos y órdenes se mantienen diferenciados. | Unit 303/TouatGaz ilustra una devolución por evidencia insuficiente, no una adopción exitosa ni una ruta dentro de P-101. |
| Mapa C03–C07 · continuidad objetivo | [Revisión del 25-sep-2026](../../../05-meetings/2026/2026-09-25_revision-cmms-work-management-execution-feedback.md); DEC-011, DEC-013–014 y DEC-018; contratos TRG/WM posteriores. | Separación de plan, demanda, orden, programación, ejecución, feedback y revisión. | Los contratos y actas no aportan los datos faltantes al fixture v0.20 ni validan runtime, calendario/roles locales o eficacia de P-101. |

Las referencias se enlazan para comprobar de dónde proviene la lógica funcional. Si una escena requiere un detalle que no aparece en la reunión, el contrato o el fixture, se registra como “sin trazabilidad localizada” y no se redacta como requisito acordado.

## 3. Selección del caso conductor

**P-101 es la elección provisional más defendible**, porque ya existe un fixture candidato versionado para la nueva aplicación y una demo didáctica identificable. En esta versión, la historia llega hasta el gate de decisión RCM de C01 y se detiene allí.

No se completa la parte posterior con valores nuevos. Desde ese punto se presenta un mapa de continuidad contractual —no una secuencia operativa ficticia— para señalar qué capacidades deberían recibir la salida y qué decisiones faltan.

### Caso lateral, sin mezclarlo con P-101

La ruta de estándares puede ilustrarse después con Unit 303 de TouatGaz como ejemplo de control de calidad de fuente: el dato de frecuencia no está validado y la propuesta debe volver para completar evidencia. Este ejemplo enseña que una fuente puede rechazarse o devolverse; no demuestra la adopción de un estándar ni proporciona una frecuencia para P-101.

## 4. Historia piloto: una decisión de mantenimiento explicable

### Apertura

**Pregunta para el lector:** ¿cómo se decide qué hacer con un activo cuando la organización necesita mantenerlo fiable, pero no quiere convertir una recomendación automática en una decisión de ingeniería?

**Visual:** ilustración sencilla de una bomba industrial dentro de su contexto de servicio; una línea de procedencia conecta el activo con la información que se revisará.  
**Etiqueta visible:** caso didáctico, datos sintéticos.

### Escenas del guion

| Escena | Qué ocurre en la historia | Qué aprende el lector | Visual principal | Estado y control |
|---|---|---|---|---|
| SC-01 · Conocer al protagonista | P-101 es una bomba centrífuga horizontal sintética que transfiere agua de refrigeración al intercambiador E-201. El fixture propone 120 m³/h y 6 bar, ambos candidatos sintéticos. | Antes de hablar de tareas, hay que entender qué activo se analiza y de dónde salen sus datos. | Ilustración de la bomba y ficha de servicio con unidad, procedencia y estado de cada valor. | C00 usable para diseño, pero no aprobado. No hay ProjectId/ProjectCode ni relación ADR disponible. |
| SC-02 · Comprobar si sabemos suficiente | El caso menciona P-102 como reserva automática, pero no incluye un registro del activo P-102. También incluye una restricción de servicio continuo cuyo valor está marcado solo como ilustrativo. | Un dato ausente o ilustrativo no debe convertirse en una condición operativa confirmada. | Tarjeta de procedencia que separa dato sintético, dato no disponible y afirmación ilustrativa. | No afirmar que P-102 está modelada ni mostrar el límite de 20 minutos como requisito aprobado. |
| SC-03 · Entender cómo puede fallar | El ejemplo centra el análisis en FM-03, degradación de rodamientos. El fixture ilustra aumento progresivo de vibración/temperatura, posible daño secundario y reducción de capacidad o parada no planificada. | El análisis conecta función, fallo, efecto y consecuencia; AMEF forma parte del recorrido RCM. | Cadena visual causa → fallo funcional → efecto, con etiqueta ILLUSTRATIVE / NOT APPROVED. | C01 es escenario candidato, no respuesta aprobada. |
| SC-04 · Poner la evidencia sobre la mesa | El fixture afirma que tendencias y experiencia de equipos equivalentes apoyan una degradación detectable, pero no adjunta la serie de medidas ni su fuente verificable. | La calidad y procedencia de la evidencia afectan a la decisión; una afirmación del caso no equivale al documento fuente. | Ficha que muestra “evidencia descrita en el caso; fuente primaria no adjunta”. | No dibujar una tendencia medida ni inventar un índice de confianza. |
| SC-05 · Comparar opciones técnicamente razonables | El fixture contiene una ruta lógica RCM y propone mantenimiento basado en condición, con restauración/sustitución condicionada como alternativa. Los valores P–F y de detección son ilustrativos y no ratificados. | El software ayuda a explicar y ordenar el análisis; no sustituye la autoridad técnica ni una fuente primaria. | Árbol lógico con etiquetas de “respuesta candidata”; no usar scoring acumulado. | El perfil de riesgo 5×5 está TO_VALIDATE y el fixture declara que no aplica scoring. |
| SC-06 · Llegar a un punto de decisión | El fixture propone medir vibración global, espectro y temperatura; incluye un criterio de aceptación expresamente pendiente y una frecuencia candidata de 21 días marcada TO_VALIDATE. | Recomendación, aprobación y acción no son lo mismo. | Ficha de decisión humana: propuesta, evidencia, valores por validar, autoridad pendiente y salida esperada. | No crear TriggerPolicy, fechas Release/Due ni una aprobación. Aquí termina el recorrido sustentado por el fixture actual. |
| SC-07 · Ver qué debería ocurrir después | La salida de ingeniería aparece como entrada potencial para el plan del proyecto; después se dibuja el mapa hacia demanda, preparación, ejecución y revisión. | El resultado de una decisión tiene consumidores posteriores; cada traspaso necesita datos y reglas definidos. | Mapa de capacidades C02–C07, con estados de madurez diferenciados. | Continuidad contractual y objetivo; no mostrar acciones ejecutadas ni una publicación aprobada. |
| SC-08 · Encontrar lo que falta | Se explicitan las preguntas que impiden contar hoy una secuencia única de principio a fin. | Detectar vacíos forma parte de diseñar el producto, no es un defecto que haya que esconder en el dossier. | Panel de brechas: decisión, regla o evidencia faltante, efecto en la siguiente escena. | Cierre didáctico y base de la revisión funcional. |

### Datos exactos que deben cotejarse antes de ilustrar

| Escena | Campos exactos y contenido de CMMS_NEW_APP_CASE_P101_SYNTH_v0.1 | Límite para la ilustración |
|---|---|---|
| SC-01 | caseContext.name; asset.assetCode, description, equipmentTypeCode/Label, functionalLocationPath; technicalDuty.flow (120 m³/h) y pressure (6 bar). | El caso está CANDIDATE_NOT_APPROVED; deber técnico CANDIDATE_SYNTHETIC. projectId/projectCode son null y no existe relación ADR. Mostrar la etiqueta sintético/candidato. |
| SC-02 | operationalContext.service y redundancy; p102AssetRecordIncluded=false; operationalContext.constraint. | Servicio y reserva son CANDIDATE_SYNTHETIC; la restricción >20 min es ILLUSTRATIVE_NOT_APPROVED. No mostrar un registro de P-102 ni una regla operativa aprobada. |
| SC-03 | rcmScenario.mainFunction, functionalFailures, focusFailureMode (FM-03) y effects.local/system/operational. | rcmScenario.state=ILLUSTRATIVE_NOT_APPROVED. No redactar estos valores como instrucciones o hechos operativos. |
| SC-04 | rcmScenario.decisionPath.candidateResponses.pfEvidence. | Es una afirmación descriptiva dentro del fixture; no existe serie de medidas ni fuente primaria adjunta. No generar una gráfica de tendencia observada. |
| SC-05 | riskProfile y decisionPath: profile 5×5 TO_VALIDATE, scoringAppliedByFixture=false; respuesta de política candidata condition-based, P–F 45 días, ventana 14 días, detección 85%. | El perfil y respuestas son TO_VALIDATE / ilustrativos. No presentar el 5×5 como baseline ni las cifras como regla aprobada. |
| SC-06 | proposedTask; acceptanceCriterion con umbral >25% pendiente; intervalCandidate=21 días TO_VALIDATE. | No crear TriggerPolicy, forecast, ReleaseAt, DueAt, MaintenanceOccurrence u orden. La decisión requiere validación humana. |

**Resultado del cotejo:** se inspeccionó el fixture v0.1 y sus estados. C00 queda CANDIDATE_USABLE_FOR_DESIGN; C01, CANDIDATE_SCENARIO_ONLY; C02–C07 no tienen fixture listo. La revisión de negocio de valores RCM y la aprobación del caso siguen pendientes.

### Cierre de la historia

> Con la información disponible podemos explicar cómo se prepara una decisión de mantenimiento y dónde debe intervenir una persona. Para afirmar que el mismo caso continúa hasta una orden ejecutada y una revisión de eficacia, primero hay que acordar y reconciliar los datos y reglas de esas etapas.

**Pregunta para Gerencia:** ¿este recorrido representa el problema y la forma de decidir que se discutieron en las reuniones? ¿Qué paso, excepción o autoridad falta para que la historia sea fiel a la necesidad real?

No se solicita todavía aprobar arquitectura, presupuesto, despliegue o autorización de desarrollo. La decisión candidata de esta revisión es validar el recorrido funcional que debe convertirse en definición de producto.

## 5. Mapa de continuidad funcional

Estas escenas no son una narración ya respaldada por el fixture P-101 v0.1. Son el índice de preguntas que la segunda rama deberá resolver antes de crear un recorrido completo:

| Tramo | Pregunta que debe resolver el producto | Contrato o fuente existente | Lo que sigue abierto para la experiencia |
|---|---|---|---|
| C02 · Estándares | ¿Existe un estándar aplicable y con qué versión/fuente? | Modelo funcional MSL y contratos de normalización/adopción. | Fuente exacta, evidencia de frecuencia, workflow local y aprobación. |
| C03 · Plan del proyecto | ¿Cómo se revisa, adapta y gobierna la salida de ingeniería? | Functional Journey y modelo de plan. | Fixture vigente, autoridad de publicación, revisión/versionado en la primera aplicación. |
| C04 · Demanda | ¿Qué se pronostica, cuándo se libera y cuándo vence? | Contrato TRG-G01 distingue forecast, occurrence, ReleaseAt, DueAt y WorkOrder. | Política local, reglas de agregación e integración/runtime. El plazo ilustrativo de 21 días no es una política aprobada. |
| C05 · Preparación y programación | ¿Qué hace que una orden esté lista y cómo se asigna una ventana? | WM-G02/WM-G03 ofrecen contratos o benchmark. | Calendario, capacidad, responsabilidades y readiness local. |
| C06 · Ejecución y cierre | ¿Qué se registra, quién revisa y qué significa cerrar técnicamente? | Contrato de ejecución/feedback WM-G05. | Roles y workflow local, umbrales, autoridad de cierre y fuente de datos reales. |
| C07 · Revisión y mejora | ¿Qué evidencia permite revisar la estrategia y proponer un cambio? | Contrato de feedback y secuencia E2E-05. | Baseline, tendencia, criterio, autoridad y regla de versionado local. La eficacia no está demostrada. |

## 6. Gramática visual y fichas

El storyboard se diseña para explicar, no para simular una aplicación terminada. Las escenas pueden combinar ilustración del activo, diagramas, fichas y pequeños fragmentos de interacción cuando estos aclaren una decisión. No se exige mostrar una pantalla completa.

Cada escena tendrá una ficha interna con estos campos:

| Campo | Descripción |
|---|---|
| ID y pregunta | Identificador estable y pregunta didáctica de la escena. |
| Objetivo de aprendizaje / decisión | Qué debe entender o poder validar el lector. |
| Datos y procedencia | Identificador, valor, unidad, fuente, versión y etiqueta sintético/real/pendiente. |
| Persona y autoridad | Quién aporta, revisa, decide o aprueba; si no está confirmado, marcarlo abierto. |
| Respuesta del sistema | Qué organiza, calcula o recomienda; distinguirlo de una decisión humana. |
| Salida y consumidor | Qué dato o estado sale y qué capacidad lo recibe. |
| Madurez | DEMO, PROTOTYPE, CONTRACTED/PLANNED, FUTURE u OPEN con una fuente. |
| Brecha o excepción | Qué condición bloquea, devuelve o cambia la ruta. |
| Recurso visual | Ilustración, visualización, ficha, patrón de interacción o futura pantalla necesaria. |
| Requisitos derivados | Requisitos, reglas, estados y preguntas técnicas que se deben formalizar. |

### Recursos visuales propuestos para la historia

- Usar la [infografía del recorrido completo CMMS v1.0](../gerencia/01-dossier/Infografia_Recorrido_Completo_CMMS_v1.0.pdf) como mapa general de orientación, no como prueba de que todo el recorrido esté implementado ni como sustituto del relato por escenas. La historia debe marcar en qué tramos hay fixture, contrato o preguntas abiertas.

- Ilustración del activo y su contexto, para situar al lector.
- Diagrama de función → fallo → efecto → decisión, con procedencia de cada dato.
- Ficha de evidencia y fuente, separando dato conocido, dato sintético y dato pendiente.
- Tarjeta “la persona decide / el sistema ayuda”, para explicar autoridad y recomendación.
- Mapa de capacidades con entradas y salidas, con estado de madurez por tramo.
- Visual de brechas que muestre qué dato o regla falta y qué paso queda bloqueado.
- Línea temporal conceptual para separar previsión, ocurrencia, liberación, vencimiento y orden, solo cuando el guion posterior se apruebe.

## 7. Correspondencia inicial con IAP

IAP contiene borradores de contratos semánticos y fuentes candidatas; el contrato compartido DESIGN.md sigue marcado CONTRACT DRAFT / ADOPTION PROPOSED. IAP no decide la composición narrativa ni convierte una pieza candidata en componente validado. Las 30 capacidades IAP mezclan componentes visuales, patrones de interacción, sistemas de layout y composiciones de producto. La decisión de componente se hará después de que la escena y su contrato estén claros.

| Necesidad narrativa o funcional | Capacidad IAP candidata | Uso posible en CMMS | Estado en fuente / gate CMMS |
|---|---|---|---|
| Mantener visible el contexto activo/proyecto | Global Context Bar | Contexto persistente entre áreas. | Capacidad PILOT en Shared Experience Foundation; hay evidencia histórica de AssetPlan/TMS. La fuente exacta y el host CMMS deben verificarse; CMMS Studio no validado. |
| Encabezar escenas funcionales o workspaces | Page Header | Título, subtítulo, estado y acciones de contexto. | Capacidad PILOT en la fundación; la identidad compartida y la evidencia histórica no certifican la instancia actual en CMMS. Verificar fuente/host y Studio. |
| Orientar la navegación del activo/caso | Context Breadcrumb | Ubicación jerárquica y retorno al contexto. | CANDIDATE; catálogo registra STATIC PASS y Studio NOT_RUN. |
| Explorar listas o registros | DataGridPro | Presentar conjuntos normalizados cuando la escena requiera selección o comparación. | Candidato principal; catálogo registra otra fuente con la misma identidad lógica pendiente de reconciliación. Studio NOT_RUN. |
| Filtrar y seleccionar opciones | FilterChips, OptionPicker | Filtros visibles o elección explícita de una opción. | Candidatos; confirmar la fuente vigente, contrato, límites del host y Studio antes de elegir. |
| Mostrar actividad y cambios | ActivityTimeline, DiffViewer | Historial o comparación de versiones cuando el contrato CMMS lo defina. | Candidatos; catálogo señala divergencias de source/contrato y necesidad de QA de host/Studio. |
| Relacionar activo, función, modo de fallo y plan | Relationships Explorer, Entity Inspector | Navegación entre entidades o detalle contextual si el modelo y el caso justifican esas relaciones. | Candidatos; revisar source/contrato y no equiparar el diagrama editorial a una vista runtime. Entity Inspector requiere QA de Studio. |
| Explicar fuente, decisión humana y salida | Nueva Evidence/Decision Card reutilizable | Ficha genérica de procedencia y frontera sistema/persona, consumible por varios productos. | Gap reusable a investigar. Definir neutralidad, inputs, estados, accesibilidad y eventos antes de proponer componente IAP. |
| Mostrar traspaso entre capacidades | ActivityTimeline o nuevo Handoff/Stage Map | Visualización compacta de entrada → decisión → salida entre áreas. | Comparar primero con contratos existentes; nuevo componente solo si la necesidad y reutilización se demuestran. |
| Presentar el caso como historia en el dossier | Visual estático o ilustración editorial | Facilitar comprensión sin fingir que es una pantalla de la aplicación. | Pieza de documento; no requiere convertirse en control Canvas. |

La fuente de partida es IAP DESIGN.md, Shared Experience Foundation v0.1 y el catálogo IAP_COMPONENT_SOURCE_CATALOG_2026-10-11. La revisión posterior debe verificar en la rama vigente de IAP la fuente exacta y el estado de los componentes seleccionados. “Candidato”, “Static PASS”, “Studio PASS” y “Cross-product PASS” deben seguir siendo estados distintos.

## 8. Cómo genera las dos salidas

| Elemento del guion | A. Dossier para Gerencia | B. Paquete de definición del producto |
|---|---|---|
| Escena | Relato breve con pregunta, visual y explicación sencilla. | Función, precondiciones, entradas, acciones, decisión, salida y excepción. |
| Ficha de dato | Solo los datos necesarios para comprender la historia y su procedencia. | Diccionario de datos, tipo/unidad, origen, validación, conservación y consumidor. |
| Decisión humana | Se explica quién conserva autoridad y por qué. | Actor/autoridad, permisos por definir, criterios, override, auditoría y estado. |
| Mapa visual | Ilustra capacidades y traspasos. | Secuencia funcional, productores/consumidores, estados y contratos. |
| Componente visual | Se muestra como recurso explicativo cuando aporta comprensión. | Script de pantalla, contrato del componente, propiedades, eventos, estados y pruebas/gates. |
| Brecha | Se presenta como una pregunta honesta que debe resolverse. | Se convierte en requisito OPEN, riesgo o decisión con evidencia necesaria y propietario por asignar. |
| Decisión técnica a resolver | No introduce una arquitectura prematura en el cuerpo principal. | Registra persistencia, conectividad, seguridad, auditoría, integración y rendimiento como preguntas para arquitectura/IT; no son requisitos aprobados ni una solución definida. |

### Esqueleto del script de pantalla derivado

No se construirá una pantalla por cada escena. Para cada escena, la rama B decidirá si requiere pantalla, componente de una pantalla, diagrama externo o ninguna superficie de aplicación. Si requiere pantalla, el script mínimo tendrá:

1. Scene ID y Capability ID.
2. Usuario/tarea y momento del proceso.
3. Datos de entrada, procedencia y estado inicial.
4. Acción principal y decisión humana.
5. Respuesta del sistema y reglas aplicables.
6. Salida, estado final y consumidor siguiente.
7. Casos vacío, error, bloqueo, conflicto y devolución.
8. Visualización/componentes candidatos con versión/fuente.
9. Requisitos funcionales trazados.
10. Preguntas de arquitectura/técnicas que la experiencia hace visibles.

## 9. Identificadores compartidos y trazabilidad

Usar IDs estables para que ambas ramas permanezcan sincronizadas:

| Prefijo | Objeto |
|---|---|
| SC | Escena del guion maestro. |
| CL | Afirmación y fuente que la respalda. |
| GAP | Brecha, decisión o evidencia pendiente. |
| VIS | Recurso visual o visualización. |
| CAP | Capacidad funcional. |
| SCR | Pantalla o superficie que se deriva, si hace falta. |
| FR | Requisito funcional conectado a una escena. |
| ARCH / ADR | Pregunta de arquitectura o decisión técnica trazada a su gate/registro. |

Ejemplo: SC-06 → CL-03/CL-04 → GAP-02 → SCR-05 → FR-12 → ARCH-03. El ejemplo solo ilustra la convención; esos IDs no asignan aprobación ni cierre.

## 10. Brechas que deben cerrarse para una historia E2E completa

| Prioridad | Brecha | Por qué importa | Evidencia/decisión requerida |
|---:|---|---|---|
| 1 | Reconciliar el fixture de aplicación P-101 v0.1 con el paquete documental P-101 E2E-01. | Evita mezclar identidades, reglas, fechas y estados de dos finalidades. | Elegir qué fixture alimenta cada artefacto y versionar la relación entre ambos. |
| 2 | Confirmar audiencia y decisión que debe facilitar la sesión de Gerencia. | El lenguaje y el cierre de la historia dependen de qué debe validar el lector. | Acordar destinatarios y decisión esperada; la candidata actual es revisar fidelidad del recorrido y faltantes. |
| 3 | Decidir si C03–C07 se incluyen en esta historia como objetivo contractual o se reservan para otra fase narrativa. | Hoy no existe un fixture vigente que sostenga el caso completo en la nueva aplicación. | Revisión funcional con responsables; no completar por inferencia. |
| 4 | Cerrar perfil de riesgo, fuente y autoridad de la decisión RCM del caso. | Sin perfil y autoridad, el final de C01 no es una aprobación reproducible. | Fuente de perfil, escalas, reglas aplicables y rol/autoridad local. |
| 5 | Seleccionar y auditar componentes IAP para cada superficie derivada. | El nombre de un componente no prueba compatibilidad, contrato o ejecución en CMMS. | Source/hash vigente, propiedades/eventos, límites, accesibilidad, responsive, host y gate Power Apps Studio. |
| 6 | Determinar entradas técnicas desde requisitos aprobados. | Persistencia y conectividad no deben inventarse para que el storyboard parezca terminado. | Tras validar recorrido y requisitos: decidir contratos de datos, integraciones, seguridad, auditabilidad y runtime con arquitectura/IT. |

## 11. Etapas de trabajo y gates

| Etapa | Trabajo | Salida | Gate |
|---|---|---|---|
| 0 · Evidencia y alcance | Fijar fuentes, madurez, caso y límites; conservar separados los fixtures de distinta finalidad. | Registro de evidencia y selección provisional del caso. | No hay contradicción que afecte al tramo que se presenta. |
| 1 · Guion maestro | Redactar escenas, visuales, decisiones, salidas y brechas. | Este storyboard v0.1. | Revisión funcional del caso y del alcance por Rubén/representantes. |
| 2 · Rama ejecutiva | Convertir solo las escenas revisadas en una historia para Gerencia; mantener anexos de trazabilidad fuera del cuerpo didáctico. | Guion narrativo y plan de láminas visuales. | Aprobación editorial/visual del lector; el dossier sigue siendo candidato hasta entonces. |
| 3 · Rama producto | Traducir escenas acordadas a secuencia funcional, fichas, requisitos y script de pantallas. | Paquete de definición funcional. | Contratos y gaps trazados; ninguna pantalla presume reglas ausentes. |
| 4 · Componentes y técnica | Auditar componentes reutilizables; convertir gaps repetidos en propuestas de componente; extraer decisiones de persistencia/conectividad para arquitectura. | Matriz de componentes y documento funcional-técnico. | Source y contrato exactos revisados; decisiones de arquitectura aprobadas por su gate. |
| 5 · Dossier | Ensamblar historia, visualizaciones y anexos técnicos apropiados para cada audiencia. | Dossier gerencial y paquete funcional-técnico enlazados. | Revisión de coherencia, legibilidad, trazabilidad y estatus de evidencia. |

### Criterios de aceptación por salida

| Salida | Se considera lista para revisión cuando… |
|---|---|
| A. Historia para Gerencia | El lector puede validar el recorrido, sus límites y las preguntas de decisión; cada afirmación importante se vincula a una reunión, contrato o evidencia; infografía y storyboard comparten el mismo alcance y etiquetas de madurez por tramo. |
| B. Definición del producto | Cada escena derivada identifica entradas, acción/decisión, respuesta, salida, consumidor, excepción y trazabilidad; cada pantalla se justifica por una tarea; cada dato queda enlazado a su fixture/fuente; cada decisión técnica está marcada OPEN o enlazada a una decisión aprobada. |
| Puente entre ambas | Los IDs y estados de escena se mantienen iguales; los cambios acordados en la revisión gerencial se propagan a fichas, requisitos y script sin perder procedencia. |

## 12. Criterios para considerar madura la historia

- El lector puede explicar el problema, el camino de decisión y qué se espera validar sin leer una pantalla completa.
- P-101 conserva los mismos identificadores, unidades, procedencias y estados en todas las escenas.
- No se confunden datos sintéticos con información real ni contratos con comportamiento observado.
- Cada transición tiene productor, consumidor, estado y condición de avance.
- Las decisiones humanas, cálculos, recomendaciones y gates se distinguen con texto, no solo color.
- Las excepciones y carencias relevantes aparecen dentro de la historia, no enterradas en una nota.
- Cada visual tiene una función didáctica y una fuente; las imágenes decorativas no sustituyen evidencia.
- Cada escena compartida alimenta las dos ramas con trazabilidad.
- Los componentes IAP se califican por evidencia real del source y del host; no por apariencia.

## Fuentes de trabajo

- Especificación funcional nueva CMMS v0.20 (25-nov-2026), de estado y fixture.
- [Registro de escenarios E2E](../scenarios/SCENARIO_REGISTER_V1.md).
- [Storyboard previo v0.2](storyboard-v0.2.md), conservado como referencia histórica screen-first.
- [Método de escenarios y screenbooks](../../../00-governance/SCENARIO_TO_SCREENBOOK_METHOD_V1.md).
- [Functional Journey](../../../02-functional/process-model/functional-journey.md).
- [Maintenance Standards Library](../../../02-functional/process-model/maintenance-standards-library.md).
- [Matriz Persona vs Sistema](../../../02-functional/process-model/human-system-decisions.md).
- [Decision Register](../../../05-meetings/decisions/DECISION_REGISTER.md) y actas enlazadas en la matriz de trazabilidad de escenas.
- [Matriz de afirmaciones y evidencias](../evidence/matriz-afirmaciones-y-evidencias-v0.2.md).
- [IAP DESIGN.md](https://github.com/rubensv74/industrial-application-platform/blob/main/DESIGN.md).
- [IAP Shared Experience Foundation](https://github.com/rubensv74/industrial-application-platform/blob/main/docs/ui/SHARED_EXPERIENCE_FOUNDATION_V0_1.md).
- [IAP Component Source Catalog](https://github.com/rubensv74/industrial-application-platform/blob/main/docs/ui/IAP_COMPONENT_SOURCE_CATALOG_2026-10-11.md).

**Límite del artefacto:** este guion no aprueba el proceso de mantenimiento, no acredita ejecución de CMMS, no selecciona componentes productivos y no decide la arquitectura técnica. Su función es hacer el recorrido comprensible, trazable y suficientemente preciso para que la revisión detecte qué debe confirmarse antes de derivar el dossier y la especificación.
