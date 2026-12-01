# Registro maestro de escenarios CMMS 2.0

**ID:** CMMS-SCENARIOS-01  
**Versión:** 1.1 · 1 de diciembre de 2026  
**Estado:** baseline documental inicial; pendiente de revisión funcional.  
**Ámbito:** capacidades C00–C07 del dossier CMMS; no representa cobertura total de un CMMS empresarial.  
**Método aplicado:** [escenarios de extremo a extremo y secuencias de pantallas](../../../00-governance/SCENARIO_TO_SCREENBOOK_METHOD_V1.md).

## 1. Propósito y límites

Este registro conecta capacidades, recorridos, datos sintéticos, decisiones humanas y pantallas candidatas. Servirá para decidir qué secuencias se prototipan para el dossier y qué afirmaciones necesitan evidencia adicional.

Se cubren el caso y el activo, la decisión de estrategia, el plan del proyecto, la demanda preventiva, la preparación, la ejecución, el cierre técnico y la información de retorno. Quedan fuera de esta cobertura inicial inventario, costes y facturación, una bandeja completa de solicitudes correctivas, PTW/LOTO como sistema integrado, IoT/streaming y una aplicación independiente de inspecciones.

| Estado | Significado |
|---|---|
| DEMO | Comportamiento observado en artefacto identificable; no implica producto operativo |
| PROTOTYPE | Interacción explorada con datos o reglas simulados |
| PLANNED | Capacidad respaldada por contrato o decisión funcional, sin entorno de ejecución acreditado |
| FUTURE | Concepto sin alcance/contrato aprobado |
| OPEN | Falta regla, autoridad, fuente o evidencia necesaria |

El paquete P-101 que acompaña a este registro es una historia sintética para el catálogo de pantallas. No modifica ni sustituye el paquete de datos que consumen Centro de experiencia o Laboratorio funcional.

## 2. Registro de escenarios

| ID | Escenario | Inicio → resultado | Cobertura | Madurez y límite |
|---|---|---|---|---|
| CMMS-E2E-01 | De la ingeniería RCM a la ejecución y el aprendizaje | Caso/activo → decisión RCM → plan de escenario → siguiente ocurrencia → orden preventiva → ejecución → cierre técnico → evidencia para revisión | C00, C01, C03–C07 | PLANNED + datos sintéticos; no es un entorno de ejecución integrado. Aprobación y publicación solo se simulan en el caso didáctico. |
| CMMS-E2E-02 | Revisar una fuente y decidir si puede pasar al plan | Evidencia de origen → revisión de procedencia/contenido → aplicabilidad → devolución justificada → fuente pendiente de completar | C00, C02, C03 | PLANNED / OPEN. Fuente real TouatGaz normalizada; la cifra de frecuencia de la candidata no está validada y MSL-G03 sigue abierto. La secuencia documenta la rama de devolución, no la adopción exitosa. |
| CMMS-E2E-03 | Demanda por tiempo, contador o condición | Plan/política → previsión → liberación/vencimiento → ocurrencia → materialización explícita de la siguiente orden de trabajo | C03–C05 | Contrato TRG-G01; política/calendario/preparación local por validar. P-101 ejemplifica solo TIEMPO. |
| CMMS-E2E-04 | Hallazgo con seguimiento correctivo | Ejecución → hallazgo → decisión de seguimiento → vínculo a una orden de trabajo correctiva → ejecución/cierre | C06–C07 | PARCIAL / OPEN. El vínculo entre hallazgo y orden de trabajo está modelado; la recepción, el diagnóstico, la prioridad y la autorización requieren análisis funcional. |
| CMMS-E2E-05 | Información de retorno y revisión de eficacia | datos reales y hallazgos aceptados → evaluación acordada → propuesta de cambio → revisión gobernada | C06–C07 con retorno a C01/C03 | PLANNED / OPEN. Está definida la semántica de la información de retorno; no hay un criterio local de eficacia ni evidencias suficientes para afirmarla. |

### Cobertura por capacidad

| Capacidad | Escenario(s) | Evidencia y límite |
|---|---|---|
| C00 · Caso y contexto de activo | E2E-01, E2E-02 | Caso sintético candidato para demostración; no es un registro productivo del maestro de activos |
| C01 · Ingeniería RCM | E2E-01, E2E-05 | recorrido y Centro de experiencia P-101; decisiones del ejemplo no ratificadas |
| C02 · Adopción de estándares | E2E-02 | Fuente real normalizada y contrato MSL-G02; frecuencia parcial y adopción por proyecto pendientes (MSL-G03) |
| C03 · Plan del proyecto | E2E-01, E2E-02, E2E-03 | Plan versionado objetivo; autoridad de revisión/publicación pendiente |
| C04 · Disparadores y demanda | E2E-01, E2E-03 | El contrato separa la previsión, ocurrencia, ReleaseAt, DueAt y WO |
| C05 · Preparación/programación | E2E-01, E2E-03 | Contrato contrastado con referencias; calendario/capacidad/preparación local pendientes |
| C06 · Ejecución y datos reales | E2E-01, E2E-04, E2E-05 | Contrato de información de retorno; validación operativa local pendiente |
| C07 · Cierre técnico y revisión | E2E-01, E2E-04, E2E-05 | Cierre técnico definido; eficacia y ruta correctiva locales abiertas |

## 3. Recorrido principal: CMMS-E2E-01

**Objetivo:** explicar cómo una decisión de ingeniería sobre un activo llega a una ejecución preventiva y deja evidencia para revisión posterior.

**Caso:** P-101, bomba centrífuga de agua de refrigeración; FM-03 como modo de fallo de foco. El contexto y los datos de mantenimiento del recorrido son sintéticos.

**Actores funcionales:** participante de demostración; fiabilidad/mantenimiento/operaciones para la decisión de ingeniería; planificador para preparación y cierre técnico; ejecutor para resultados. Nombres y permisos no representan roles de seguridad aprobados.

| Paso | Pantalla/vista | Acción o decisión humana | Respuesta/salida | Estado |
|---|---|---|---|---|
| 1 | OPS-01 → Activos | Situarse en el resumen del proyecto y entrar en Activos | Contexto de la Unidad de demostración A y acceso a la búsqueda | OPS-01 no incorpora un selector de casos demostrado; P-101 se localiza en AS-01 |
| 2 | AS-01 → AS-02 | Localizar P-101 y revisar servicio, ubicación y contexto | Identificador DEMO-ASSET-P101, servicio y procedencia | Vista objetivo; datos del paquete sintéticos |
| 3 | REL-01, WS-01…WS-09 | Revisar función, modo de fallo FM-03, efecto, perfil de riesgo y evidencia; revisar la recomendación RCM | Recomendación de mantenimiento (MaintenanceRecommendation) con sourceBasis RCM | Decisión humana; perfil de riesgo abierto; sin puntuación acumulada ni aprobación corporativa |
| 4 | PMP-01 → PMP-02 | Consultar el plan del proyecto y revisar actividad, aplicabilidad, plan de trabajo (Job Plan), recursos y política | Plan DEMO-PMP-P101-001, versión DEMO-PMP-P101-001-V01 | PLANNED; publicación simulada para el caso, aprobación real no acreditada |
| 5 | PMP-T01 | Consultar la previsión y distinguir liberación y vencimiento | ReleaseAt 08/10/2026 00:00; DueAt 22/10/2026 23:59; previsión 22/10/2026 00:00 | No crea una orden de trabajo por abrir la vista |
| 6 | WO-01 → WO-02 | Inspeccionar la orden materializada y su origen | DEMO-WO-P101-2041, visible como WO-2041; estado PLANNING | Registro simulado; no se crean órdenes para toda la vida útil |
| 7 | SCH-01 / SCH-T01 | Comprobar preparación y asignar una ventana | Asignación DEMO-SA-P101-2041-R01, separada del estado de la orden; READY el 16/10 y RELEASED_TO_EXECUTION el 18/10 | Ventana sintética 19/10/2026 09:00–10:30; reprogramar no cambia DueAt |
| 8 | WO-02 → WO-03 / WO-T01 | Ejecutar y registrar lecturas, datos reales y resultado | Registro DEMO-EX-P101-2041; IN_PROGRESS y después EXECUTION_COMPLETE; 4,8 mm/s y 58 °C | Lecturas sintéticas; no hay umbral de actuación ni creación automática de trabajo correctivo |
| 9 | WO-04 | Revisar completitud, resultado y hallazgos; cerrar técnicamente el ejemplo | Cierre DEMO-WOC-P101-2041; TECHNICALLY_CLOSED y ocurrencia FULFILLED en el caso | Cierre técnico simulado y separado del financiero |
| 10 | Punto de revisión; destinos conceptuales REL-01 / PMP-02 | Dejar evidencia para revisión humana de eficacia | Revisión DEMO-REVIEW-P101-001 en estado OPEN | El catálogo no tiene una pantalla específica de eficacia; no se define criterio local ni se modifica el plan publicado |

**Secuencia resumida:** resumen del proyecto → búsqueda/contexto del activo → Ingeniería de fiabilidad → consulta y revisión del plan → previsión/ocurrencia → orden de trabajo → preparación/asignación → ejecución/datos reales → cierre técnico → punto de revisión humana.

La correspondencia con las láminas y la secuencia visual están en el [mapa escenario-pantalla E2E-01](../screens/scenario-screen-map-e2e-01.md) y en la [secuencia visual P-101](../screens/scenario-screen-sequence-e2e-01.html).

**Regla narrativa:** en P-101, el disparador temporal TIEMPO cada 21 días programa la ronda de medición. La estrategia se describe como basada en condición, pero esto no convierte la lectura en una alarma automática ni acredita una política CONDITION aprobada.

## 4. Rutas alternativas y abiertas

### E2E-02 — Revisar una fuente y devolverla para completar evidencia

Evidencia real de origen → revisión de procedencia, operaciones y recursos → evaluación sintética de aplicabilidad al proyecto → detectar que la frecuencia no está validada → devolver la candidata con motivo, sin crear adopción ni publicar el plan.

**Punto de control:** no presentar el Job Plan TouatGaz de Unit 303 como estándar corporativo publicado ni como fuente de P-101. MSL-G03 sigue abierto; la secuencia disponible ilustra la rama de devolución, no el camino exitoso de adopción.

### E2E-03 — Variantes de disparadores

| Variante | Entrada necesaria | Resultado que se debe explicar | Límite |
|---|---|---|---|
| TIEMPO | Intervalo, ancla y base de recurrencia | Previsión y siguiente ocurrencia temporal | Calendario y horizonte de liberación local pendiente |
| METER | MeasurementPoint COUNTER, baseline y delta | Ocurrencia al cumplirse delta de uso | Punto, baseline y lectura local por ratificar |
| CONDITION | Punto de medición GAUGE, operador, unidad y umbral | Evaluación según la política | Umbrales, restablecimiento/histéresis y origen de las señales pendientes |
| COMPOSITE | Reglas y operador ANY/ALL | Qué regla hace accionable la ocurrencia | ALL y semántica compuesta requieren validación |

No se utiliza en P-101 un valor ficticio como threshold de alarma ni se afirma conexión IoT.

### E2E-04 — Hallazgo correctivo

El contrato de ejecución e información de retorno permite relacionar un hallazgo con una orden de trabajo de seguimiento. No se mostrará como proceso cerrado hasta definir registro/autorización de necesidad, diagnóstico, prioridad y datos mínimos para crear la orden.

### E2E-05 — Eficacia

El ciclo puede terminar en revisión solicitada o propuesta de cambio. No debe aparecer como mejora confirmada o nueva versión publicada sin baseline, historial, criterio y autoridad.

## 5. Reconciliación del paquete de datos P-101 de origen

El paquete de datos existente permanece intacto para sus consumidores. El nuevo paquete conserva el contexto y FM-03, pero no traslada como hechos las afirmaciones inconsistentes o sin procedencia suficiente:

- El perfil de riesgo figura como pendiente; no se reutiliza un score numérico ni una matriz como regla aprobada.
- El origen incluye aprobaciones “Aprobado”, pero también exige resolver una advertencia y marca el traspaso como conceptual. El paquete nuevo no convierte esas etiquetas en aprobaciones reales.
- Costes, detección real, fallos reales y decisión de change request carecen de trazabilidad suficiente para esta historia; se excluyen.
- No se fija threshold de vibración/temperatura. Las lecturas del paquete son observaciones sintéticas, sin regla universal de alarma.
- Agrupación, materiales, calendario, thresholds y criterio de eficacia siguen pendientes; no se vuelven decisiones implícitas.

## 6. Fuentes de autoridad

| Fuente | Uso |
|---|---|
| [Recorrido funcional](../../../02-functional/process-model/functional-journey.md) | Ruta RCM, ruta MSL y traspaso |
| [Matriz Persona vs Sistema](../../../02-functional/process-model/human-system-decisions.md) | Cálculo, recomendación y decisión humana |
| [Disparadores y supervisión por condición](../../../02-functional/process-model/triggering-condition-monitoring-contract-v0.1.md) | TIEMPO/METER/CONDITION, ocurrencia, ReleaseAt y DueAt |
| [Work Management Discovery](../../../02-functional/process-model/work-management-discovery.md) | Recurrencia, preparación, ejecución y límite correctivo |
| [Contrato de información de retorno de la ejecución](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md) | Estados de las órdenes de trabajo, datos reales, hallazgos y cierre técnico |
| [Contrato base de estándares de mantenimiento](../../../02-functional/process-model/maintenance-standards-core-contract-v0.1.md) | Entidades MSL y límites de adopción |
| [Mapa de pantallas V1](../../../07-it-handoff/05-ui/screen-map.md) | IDs de pantallas y navegación |
| [Paquete de caso P-101 de origen](../../../06-ui-ux/functional-lab/cases/P101/p101-case.v1.json) | Contexto pedagógico; no aprobación operativa |
| [Centro de experiencia P-101](../../../06-ui-ux/html-prototypes/amef-rcm-experience-center/index.html) | Demo didáctica, evidencia separada |
| [Método Scenario-to-Catálogo de pantallas](../../../00-governance/SCENARIO_TO_SCREENBOOK_METHOD_V1.md) | Proceso y puntos de control documentales |

## 7. Siguiente punto de control

Este paquete está listo para revisión funcional cuando se confirme el límite C00–C07 y que P-101 sirve como historia sintética. No autoriza a presentar como hechos una política local, aprobación corporativa o eficacia medida.

**Punto de control siguiente:** revisión funcional del recorrido y de la secuencia visual, manteniendo el paso 10 como evidencia para una decisión humana todavía abierta.
