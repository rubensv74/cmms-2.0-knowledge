# Matriz de cobertura funcional — Dossier CMMS para Gerencia

**Versión:** 0.2 · 2 de diciembre de 2026  
**Estado:** matriz interna v0.2 revisada de forma independiente y contrastada con el cuaderno visual v0.1. No es material del dossier para Gerencia.  
**Uso:** asegurar que el futuro conjunto de pantallas explica el alcance funcional sin convertirlo en especificación técnica ni presentar como aprobado lo que sigue abierto.  
**No incluir en el dossier de Gerencia:** esta matriz contiene IDs, referencias y estados internos para trazabilidad.

## 1. Hallazgo y base de fuentes

No se ha encontrado una edición única posterior marcada como cerrada y aprobada. La especificación consolidada más reciente localizada es `CMMS_NEW_APPLICATION_FUNCTIONAL_SPEC_DRAFT_v0.20.md` (25/11/2026). Declara el alcance confirmado, pero mantiene el baseline funcional en borrador. El repositorio define la documentación funcional como paquete modular y conserva principios confirmados junto con contratos o detalles parciales y preguntas abiertas.

La matriz utiliza la v0.20 como mapa de requisitos, contrastada con las fuentes canónicas vigentes. La precedencia se aplica por asunto: decisiones registradas y Product Truth para principios; journey y contratos funcionales para comportamiento; estado del proyecto/roadmap para gates; prototipos solo como referencia, nunca como autoridad. Los elementos abiertos se conservan como límites de la experiencia visual.

Fuentes de trabajo:

- Library: `CMMS_NEW_APPLICATION_FUNCTIONAL_SPEC_DRAFT_v0.20.md`, §§ 1–15 y 19.2–19.4.
- Repositorio: `00-governance/CMMS_PRODUCT_TRUTH_BASELINE_V1.md`, PT-01…PT-15 y § 4.
- Repositorio: `05-meetings/decisions/DECISION_REGISTER.md`, estados, decisiones y precedencia.
- Repositorio: `02-functional/process-model/functional-journey.md`, v1.3, rutas RCM y estándares.
- Repositorio: `02-functional/process-model/human-system-decisions.md`, v1.2; su estado general figura como `to_validate`.
- Repositorio: biblioteca de estándares, contrato de triggering, discovery de Work Management y contratos de preparación/programación y ejecución/feedback.
- Repositorio: `07-it-handoff/functional-document-set.md`, que define el paquete funcional modular y sus criterios de entrega.

**Regla de uso:** si una referencia contradice otra, la matriz no elige por conveniencia; conserva el punto como discrepancia y aplica la precedencia registrada. Ninguna fila equivale por sí misma a aceptación de una implementación.

## 2. Cobertura por capacidades del ciclo CMMS

La columna «superficie visual candidata» describe la tarea que debe comprender el lector. No fija número final de pantallas, menú ni diseño; varias tareas pueden convivir en una pantalla si la lectura y las decisiones siguen claras.

| Capacidad | Qué debe entender el lector | Superficie visual candidata | Datos/acciones que se pueden mostrar | Intervención humana y resultado | Estado/límite que debe respetarse |
|---|---|---|---|---|---|
| Caso y contexto del activo | El mantenimiento parte de un proyecto y de un activo identificado, con contexto y procedencia visibles. | Apertura del caso y ficha contextual del activo. | Seleccionar/continuar un caso de demostración; buscar un activo; revisar ubicación, tipo, función/contexto técnico y datos disponibles. | La persona elige el caso y activo; la experiencia conserva el contexto al avanzar. | Caso y datos sintéticos, sin alta/importación ni escritura externa. No completar por invención la jerarquía, criticidad o procedencia ausentes. |
| Ingeniería RCM con AMEF integrado | La estrategia se justifica desde función, fallo, efecto, consecuencia y riesgo; AMEF forma parte del razonamiento RCM. | Análisis de ingeniería: función y modos de fallo → consecuencias/riesgo → preguntas del árbol lógico → recomendación explicada. | Revisar evidencia, registrar respuestas humanas, mostrar configuración de riesgo del ejemplo y comparar alternativas. | Especialista revisa y decide; el sistema organiza información, calcula donde exista regla y explica la recomendación. | No usar puntuación acumulada RCM ni matriz de riesgo universal. No presentar recomendación como decisión aprobada. |
| Ruta de estándares | Una fuente corporativa/OEM/experta puede ser una ruta diferente o complementaria a RCM. | Consulta de estándar y revisión de aplicabilidad al proyecto/activo. | Buscar una fuente de ejemplo claramente sintética, revisar origen/versión/contenido; aceptar, adaptar o excluir actividades con motivo en el ejemplo. No fingir que hay una biblioteca corporativa conectada. | La persona decide aplicabilidad; la edición local no modifica el estándar maestro. | Procedencia, versión, adopción del proyecto y ajuste local deben distinguirse. No inventar frecuencia OEM ni mostrar una adopción real aprobada. |
| Plan de Mantenimiento del Proyecto | Las actividades de distintas fuentes convergen en un plan específico, revisable y versionado. | Vista del plan: actividades, aplicabilidad, fuente, frecuencia/trigger, recursos, Job Plan/instrucciones y excepciones; revisión/publicación simulada. | Añadir/revisar actividades que procedan de RCM y/o estándares; mostrar diferencias, comentarios y motivo de cambios. | Autoridad humana revisa, aprueba y publica. La versión publicada queda como referencia; el cambio crea nueva revisión. | La pantalla puede ilustrar el gobierno, pero el workflow local de adopción/publicación está parcial. Marcar toda aprobación como simulada. |
| Vencimiento y demanda preventiva | Previsión futura, liberación, vencimiento, ocurrencia y orden son momentos distintos. | Vista «próximo trabajo»: política explicada, siguiente previsión y transición controlada a una orden sintética. | Presentar una regla de ejemplo y explicar qué dato desencadena la siguiente ocurrencia; mostrar su vínculo al plan. | La persona inspecciona el porqué; el sistema puede calcular una previsión conforme al escenario. | Usar siguiente vencimiento como patrón general. No generar órdenes para toda la vida del activo. La agrupación anual selectiva sigue abierta; no usarla como regla. No confundir previsión con orden ya creada. |
| Preparación y programación | Antes de ejecutar, se prepara el paquete de trabajo, se ven restricciones y se propone una ventana/asignación. | Paquete de trabajo y, si mejora la comprensión, una vista de programación con recursos/ventanas sintéticos. | Revisar actividad, Job Plan/instrucciones, documentos, recursos y restricciones dentro del alcance; mostrar readiness y motivo de cada bloqueo. | Planificador/programador revisa y asigna o propone; la experiencia explica avisos y bloqueos. | No afirmar calendario, turnos, capacidad o roles locales aprobados. Programar no cambia el vencimiento ni el plan de trabajo. No simular permisos/PTW/LOTO. |
| Ejecución y cierre técnico | El trabajo ejecutado y sus resultados reales se registran; ejecución completa no equivale automáticamente a cierre técnico. | Registro de ejecución/feedback y revisión de cierre. | Mostrar orden sintética, operaciones, lecturas/respuestas, fechas/horas reales y adjuntos/hallazgos ilustrativos cuando el caso lo soporte. | Ejecutor registra; persona autorizada revisa, acepta o devuelve datos y cierra técnicamente. | Separar planificado de real. No confundir cierre técnico con financiero. No simular acciones de campo, sin conexión o integración productiva. |
| Hallazgo y rama correctiva | Una reparación nueva detectada durante una preventiva se sigue por una rama correctiva trazable, sin alterar silenciosamente la orden original. | Panel de hallazgo enlazado desde la ejecución a una referencia de trabajo correctivo separado. | Ilustrar el hallazgo en una variante sintética del caso, manteniendo el alcance de la preventiva. | Una persona determina el seguimiento; el sistema conserva la relación de origen. | El principio de separación está confirmado; el workflow correctivo completo y sus autoridades siguen abiertos. No mostrar un proceso correctivo completo como implantado. |
| Revisión de resultados y eficacia | El feedback puede justificar mantener, revisar o escalar el plan; no modifica automáticamente una versión publicada. | Comparación de plan con resultados y propuesta de revisión gobernada. | Revisar resultados, desviaciones, hallazgos, evidencia faltante y una propuesta de acción. No calcular MTBF/MTTR derivándolo sin regla de fechas aprobada ni incluir KPI decorativos. | La persona evalúa suficiencia y decide si inicia una revisión. | No emitir un índice o conclusión de eficacia sin baseline/criterios. Si falta evidencia, mostrar «no evaluable» o equivalente; no mutar el plan publicado. |

## 3. Trazabilidad de los requisitos de la v0.20

Los identificadores se mantienen aquí para control; en las pantallas y el dossier se utilizarán nombres comprensibles para Gerencia.

| Requisito | Cobertura visual candidata | Decisión, respuesta o límite visible | Estado en v0.20 |
|---|---|---|---|
| NAPP-FR-001 | Apertura del caso | Caso/proyecto/activo con marca «demostración» y contexto coherente. | Propuesta de UX. |
| NAPP-FR-002 | Apertura y navegación del caso | Avanzar/retroceder conservando el caso; no fuerza una pantalla por cada etapa funcional. | Propuesta de UX. |
| NAPP-FR-003 | Todas las pantallas | Cada ficha explica para qué sirve, información, acciones y resultado. | Pedido explícito. |
| NAPP-FR-004 | Todas las pantallas | Distinguir dato existente, aportación humana, cálculo, recomendación, decisión, control y resultado mediante texto y jerarquía visual. | Confirmado. |
| NAPP-FR-005 | Todas las pantallas con regla/decisión | Mostrar estado y origen en lenguaje legible; los códigos solo quedan en la trazabilidad interna. | Baseline documental. |
| NAPP-FR-006 | Análisis de fiabilidad | AMEF integrado en RCM; no flujo independiente que aprueba estrategia automáticamente. | Confirmado. |
| NAPP-FR-007 | Decisión RCM | Árbol lógico explicado con razones; sin score acumulado. | Confirmado. |
| NAPP-FR-008 | Evaluación de riesgo | Perfil o configuración del ejemplo; una matriz concreta, si se usa, rotulada como ilustrativa. | Confirmado. |
| NAPP-FR-009 | Entrada de ingeniería | Ruta RCM y ruta de estándares diferenciadas y combinables cuando proceda. | Confirmado. |
| NAPP-FR-010 | Estándares y plan del proyecto | Estándar y revisión, adopción/snapshot del proyecto y ajuste local separados. | Confirmado. |
| NAPP-FR-011 | Aplicabilidad | La taxonomía puede sugerir; una persona confirma aplicabilidad con trazabilidad. | Confirmado. |
| NAPP-FR-012 | Definición del plan y paquete de trabajo | Actividad, Job Plan/revisión/operaciones, procedimiento/checklist y orden se muestran como objetos distintos. | Confirmado; frontera física Job Plan–checklist pendiente. |
| NAPP-FR-013 | Plan del proyecto | Revisar aplicabilidad y alcance antes de la publicación simulada. | Baseline; contrato de adopción parcial. |
| NAPP-FR-014 | Revisión del plan | Aprobador/motivo/versión inmutable como concepto; toda aprobación de la maqueta es simulada. | Confirmado como principio. |
| NAPP-FR-015 | Demanda preventiva | Separar forecast, liberación, vencimiento, ocurrencia persistente y orden materializada. | Confirmado. |
| NAPP-FR-016 | Demanda preventiva | Mostrar solo la siguiente demanda del escenario; no materializar todo el futuro del activo. | Confirmado. |
| NAPP-FR-017 | Demanda preventiva | No presentar agrupación anual selectiva como regla universal. | Abierto. |
| NAPP-FR-018 | Preparación del trabajo | Paquete de actividad, Job Plan/instrucciones, documentos, recursos y restricciones incluidas. | Baseline con frontera externa de permisos. |
| NAPP-FR-019 | Readiness | Estado de preparación y motivo por restricción; sin insinuar validación de PTW/LOTO. | Baseline benchmark; no demuestra proceso local. |
| NAPP-FR-020 | Programación | Fecha/estado de programación separados de vencimiento y ciclo de orden. | Baseline de contrato; decisiones locales pendientes. |
| NAPP-FR-021 | Ejecución y cierre | Actuals, resultado, hallazgos y cierre técnico separados; la revisión humana queda visible. | Baseline contractual, proceso local no demostrado. |
| NAPP-FR-022 | Rama correctiva | Hallazgo de preventiva abre trabajo correctivo vinculado y distinto. | Principio confirmado; workflow parcial. |
| NAPP-FR-023 | Revisión de eficacia | Feedback puede iniciar una propuesta de revisión; no cambia un plan publicado automáticamente. | Baseline contractual; criterios locales pendientes. |
| NAPP-FR-024 | Caso de demostración | Reinicio sintético e interno del caso, solo si se decide mostrar interacción; no toca fuentes externas. | Propuesta de UX. |
| NAPP-FR-025 | Todas las pantallas | Caso de demostración sin escrituras productivas; las pantallas son maquetas no ejecutables y no se construirán en Canvas. | Pedido para la aplicación demo; la maqueta del dossier es conceptual. |
| NAPP-FR-026 | Todas las pantallas | Etiqueta clara de concepto, dato sintético y estado pendiente cuando aplique. | Propuesta derivada de la separación de madurez. |

## 4. Exclusiones que no deben reaparecer como funcionalidades

Según la edición v0.20 y las decisiones aportadas por Rubén, el dossier no diseñará ni afirmará estas capacidades como parte del alcance de esta aplicación:

- turnos y gestión de cuadrillas;
- bitácora/logbook de operaciones;
- permisos PTW/LOTO o aislamiento;
- inventario, reservas, compras o abastecimiento;
- costes, contratos, facturación o KPI corporativo;
- persistencia productiva, integración corporativa o arquitectura final;
- construcción o validación en Power Apps Canvas;
- vista móvil/tablet, salvo que una edición funcional vigente posterior lo exija expresamente.

Una pantalla de preparación puede señalar con una nota sencilla que los permisos o inventario se gestionan fuera del alcance mostrado; no debe simular su operación ni su integración.

## 5. Detalles abiertos que se deben representar con cautela

- Autoridades y roles locales de revisión/publicación, programación, feedback y cierre.
- Flujo detallado de adopción y publicación del Plan del Proyecto.
- Reglas locales de calendarios, capacidad y asignación.
- Frecuencias o umbrales de una política concreta cuando la fuente no los valida.
- Agrupación anual de órdenes como variante no ratificada.
- Workflow correctivo completo posterior a un hallazgo.
- Baseline, criterios y autoridad de una evaluación de eficacia; requisitos exactos de captura/obligatoriedad según tipo de orden.
- Cálculos de MTBF/MTTR derivados de fechas de apertura/cierre sin una regla funcional validada.
- Relación física Job Plan–procedimiento/checklist allí donde sigue pendiente.

Regla visual: una duda no se rellenará con una respuesta plausible. La pantalla puede mostrar el dato ausente, el bloqueo, la decisión requerida o el estado «pendiente/no evaluable».

## 6. Recorrido visual materializado en la candidata v0.1

Sin fijar cantidad final de pantallas, la lectura debería seguir este hilo:

1. Abrir un caso de demostración y entender qué se va a recorrer.
2. Identificar proyecto, activo, función, ubicación y calidad/procedencia de la información.
3. Mostrar que el mantenimiento puede justificarse por RCM o por una fuente estándar, y que ambas rutas pueden combinarse.
4. Recorrer una decisión de ingeniería explicable con la persona en control.
5. Revisar la aplicabilidad y converger en el Plan de Mantenimiento del Proyecto.
6. Ver cómo se anticipa el siguiente trabajo preventivo sin convertir la previsión en una orden prematura.
7. Preparar y programar la orden, haciendo visibles restricciones y límites.
8. Registrar ejecución, resultado y posible hallazgo; validar el cierre técnico.
9. Revisar qué se ha aprendido y cómo proponer un cambio sin alterar el plan publicado.

**Criterio de continuidad:** utilizar un caso principal para la ruta de ingeniería y una variante de fuente/actividad para explicar la ruta de estándares. No mezclar versiones ni hechos de paquetes distintos. La fixture P-101 disponible es candidata y contiene un antecedente con valores conflictivos; no reutilizarla sin reconciliación. Para el dossier se recomienda construir un caso sintético con linaje propio, o validar primero qué campos de la fixture actual son utilizables. Se permiten valores exclusivamente sintéticos en la maqueta, con rotulación visible y sin presentarlos como política aprobada.

### Trazabilidad de las pantallas creadas

| Tarea del recorrido | Pantallas del cuaderno v0.1 | Límite que queda visible |
|---|---|---|
| Caso y contexto del activo | 01–02 | Caso sintético; no completa jerarquías ni datos ausentes. |
| Ingeniería RCM con AMEF integrado | 03–04 | Se muestra función, fallo funcional, modo y efectos. El criterio de riesgo del proyecto queda pendiente; no se calcula una puntuación. |
| Ruta de estándares | 05 | Fuente inventada para la demostración, sin conexión a una biblioteca corporativa. |
| Plan del Proyecto | 06 | Revisión y publicación simuladas; roles y aprobación local no validados. |
| Demanda preventiva | 07 | Una ocurrencia sintética; previsión, vencimiento y orden se distinguen. |
| Preparación y programación | 08–09 | Instrucciones, recursos y ventana sintéticos; sin permisos, inventario, turnos ni optimización automática. |
| Ejecución, hallazgo y cierre técnico | 10–11 | Mediciones y hallazgo sintéticos; seguimiento correctivo separado y no desarrollado como flujo completo. |
| Revisión y eficacia | 12 | «No evaluable» sin referencia inicial y criterios suficientes; el plan publicado no se altera. |

Las 12 pantallas reparten los 26 requisitos de trabajo entre tareas y reglas transversales; no pretenden que cada requisito tenga una pantalla propia. Las imágenes son maquetas estáticas y el caso está inventado. Esta tabla es control interno y no se trasladará al cuaderno de Gerencia.

## 7. Revisión independiente

La revisión contrastó la matriz con la v0.20 y las fuentes funcionales del repositorio. Confirma la cobertura C00–C07 y señala cuatro condiciones que quedan incorporadas: en C00 se distinguirá jerarquía funcional de estructura física; en C02 no se fingirá una biblioteca corporativa disponible; en C06 se evitarán conclusiones de MTBF/MTTR derivadas sin regla validada; en C07 no se emitirán KPI ni conclusiones de eficacia sin baseline/criterios. También recuerda que la fixture P-101 es candidata y contiene valores históricos conflictivos, por lo que la opción segura para las pantallas es un caso sintético propio o una reconciliación explícita de la fixture.

## 8. Puerta de aceptación de esta matriz

La matriz podrá darse por preparada para storyboard cuando:

- los 26 requisitos tienen una superficie o regla transversal asignada;
- C00–C07 y las dos rutas de ingeniería están cubiertos;
- las exclusiones están explícitas;
- cada asunto abierto tiene una cautela visual y no una decisión inventada;
- el caso sintético todavía no mezcla fixtures o valores incompatibles;
- una revisión independiente no detecta omisiones materiales;
- el dossier sigue sin introducir códigos ni referencias internas en su cuerpo para Gerencia.

**Estado del recorrido:** storyboard v0.1 y cuaderno visual v0.1 creados. La candidata queda pendiente de revisión de Rubén; no se considera aprobada ni lista para distribución como dossier final. El siguiente trabajo es incorporar las observaciones y redactar la narrativa de Gerencia.
