# CMMS 2.0
## Dossier funcional — borrador narrativo

**Versión:** 0.3 · 2 de diciembre de 2026  
**Estado:** borrador de trabajo; requiere revisión funcional y editorial.  
**Audiencia prevista:** Dirección y representantes funcionales; pendiente de confirmar.  
**Decisión que debe facilitar:** pendiente de definir con el destinatario.  
**Ámbito:** capacidades funcionales C00–C07; no representa un CMMS empresarial completo.

> **Lectura de madurez.** Este dossier reúne modelo funcional, contratos documentados, una demo didáctica, un prototipo de AMEF–RCM y pantallas conceptuales. No afirma que exista una aplicación CMMS integrada en producción. P-101, E2E-03 y las variantes de E2E-04 y E2E-05 usan datos sintéticos. E2E-02 combina una fuente de origen normalizada con decisiones de destino sintéticas.

---

## 1. Lectura para Dirección

CMMS 2.0 propone conectar el contexto del activo, la decisión de ingeniería de mantenimiento, el Plan de Mantenimiento del Proyecto y la gestión del trabajo hasta el cierre técnico y la revisión de la información real. El hilo funcional está documentado; varios contratos y decisiones locales aún requieren revisión.

| Parte del dossier | Qué permite valorar |
|---|---|
| Necesidad y oportunidad | Qué problema funcional pretende abordar CMMS y qué evidencia falta para describir la situación actual con precisión |
| Alcance y arquitectura funcional | Qué capacidades forman el núcleo documental C00–C07 y dónde empiezan las fronteras externas |
| Recorridos de extremo a extremo | Cómo se conectan una decisión de ingeniería, una fuente normalizada, la demanda preventiva y el seguimiento correctivo |
| Material disponible | Qué se puede mostrar hoy en la demo didáctica y el Prototipo 04, y qué es experiencia objetivo |
| Gobierno y madurez | Qué decisiones conserva la persona, qué contratos están documentados y qué asuntos siguen abiertos |
| Validación y siguiente paso | Qué revisar antes de decidir si procede una prueba operativa o una propuesta de desarrollo |

### Decisión ejecutiva

**Pendiente de acordar.** La documentación no identifica todavía al destinatario definitivo ni la salida ejecutiva solicitada. Como candidato de trabajo, se puede plantear validar el alcance funcional y los siguientes puntos de revisión del dossier. Esto no equivale a solicitar presupuesto, autorización de desarrollo, decisión tecnológica, despliegue o piloto.

---

## 2. Necesidad y oportunidad

La oportunidad que explora CMMS 2.0 es dar continuidad funcional a decisiones que suelen pertenecer a momentos diferentes del ciclo de mantenimiento: comprender el activo, justificar una estrategia, organizarla en un plan de proyecto, convertirla en trabajo ejecutable y conservar información de retorno que permita revisar decisiones futuras.

La documentación del proyecto aporta un modelo de estas capacidades y recorridos didácticos. **No contiene todavía una línea base validada del proceso actual, una evaluación cuantitativa del impacto ni una medición de resultados.** Por tanto, este dossier no atribuye a la organización pérdidas, ineficiencias, ahorros, mejoras de disponibilidad o retorno económico.

Antes de presentar una necesidad organizativa como hecho, habrá que vincularla a evidencia verificable: proceso actual, fuentes de trabajo, incidencias observadas, entrevistas o acuerdos documentados. La [matriz de afirmaciones y evidencias](../evidence/matriz-afirmaciones-y-evidencias-v0.1.md) identifica qué puede sostenerse hoy y con qué límites.

### Objetivo funcional

Hacer visible la relación entre:

- el contexto y la identidad del activo;
- el razonamiento de ingeniería que propone una política de mantenimiento;
- la revisión y el gobierno del Plan de Mantenimiento del Proyecto;
- la previsión y materialización controlada de la demanda;
- la preparación, programación y ejecución del trabajo;
- los datos reales aceptados, los hallazgos y la revisión humana posterior.

La propuesta conserva la decisión técnica en las personas autorizadas. El sistema puede organizar información, aplicar reglas explícitas, explicar resultados y conservar trazabilidad; no debe presentar una recomendación automática como aprobación o decisión de ingeniería.

---

## 3. Propuesta funcional y alcance

El baseline documental del dossier cubre las capacidades C00–C07. El alcance es intencionadamente acotado y debe confirmarse en una revisión funcional.

| Bloque | Función en el recorrido | Resultado funcional |
|---|---|---|
| C00 · Caso y contexto del activo | Delimitar identidad, ubicación, contexto operacional, jerarquía y fuentes | Contexto trazable para ingeniería y para revisar fuentes |
| C01 · Ingeniería RCM | Analizar funciones, fallos funcionales, modos, efectos y consecuencias; justificar la política RCM | Recomendación explicable, evidencia y decisión humana |
| C02 · Adopción de estándares | Localizar una fuente versionada y decidir su aplicabilidad, adaptación o devolución | Actividad candidata con procedencia y excepciones |
| C03 · Plan de Mantenimiento del Proyecto | Reunir actividades, políticas, frecuencia, recursos, aplicabilidad y referencias en una versión gobernada | Plan revisable y, tras el punto de control, publicable |
| C04 · Disparadores y demanda | Evaluar políticas de tiempo, contador o condición y distinguir previsión, ocurrencia, liberación y vencimiento | Demanda persistente y trazable que puede pasar a Work Management |
| C05–C07 · Gestión del Trabajo | Materializar, preparar y programar la orden; registrar ejecución, información de retorno y cierre técnico | Orden y datos de ejecución trazables para revisión posterior |

### Dentro del baseline documental

- Contexto del activo y recorridos de ingeniería hacia un plan.
- Ruta RCM con AMEF integrado y ruta alternativa de estándares.
- Demanda preventiva, principalmente explicada mediante políticas temporales en los casos visuales disponibles.
- Gestión del trabajo desde la materialización hasta la ejecución y el cierre técnico.
- Información de retorno como entrada potencial para una revisión humana.

### Fuera del alcance inicial o aún no aprobado

- Costes y facturación.
- Una bandeja completa de recepción y triaje de solicitudes correctivas.
- Integración de PTW/LOTO como sistema de permisos.
- Integración IoT o streaming de señales.
- Una aplicación independiente de inspecciones.
- Inventario como capacidad implementada: aparece únicamente como concepto futuro.

Esta delimitación no impide evaluar evoluciones posteriores; evita presentarlas como parte aprobada del núcleo.

---

## 4. Cómo se conectan las capacidades

Las dos rutas de ingeniería parten del contexto del activo y convergen en el Plan de Mantenimiento del Proyecto. Desde ahí, Triggering explica cuándo existe una previsión y cuándo se libera una ocurrencia persistente. Work Management recibe esa demanda, prepara y programa la orden, registra la ejecución y conserva el cierre técnico. Los datos aceptados pueden alimentar una revisión humana; no cambian automáticamente el plan publicado.

**Ruta de ingeniería:**

1. El contexto del activo aporta identidad, función, ubicación y evidencia disponible.
2. La ruta RCM analiza el modo de fallo y justifica una recomendación; alternativamente, una persona puede revisar una fuente corporativa, OEM o histórica y decidir si es aplicable.
3. Las actividades candidatas llegan al Plan de Mantenimiento del Proyecto con su procedencia y sus excepciones.
4. Una revisión gobernada define qué versión puede considerarse publicada.
5. La política del plan produce previsiones y, al alcanzar ReleaseAt, puede originar una ocurrencia persistente.
6. Work Management materializa la orden correspondiente, preserva su origen y gestiona preparación, programación, ejecución e información de retorno.
7. Una persona revisa lo aprendido y decide si hace falta proponer una nueva revisión del plan.

### Distinciones que el diseño debe preservar

- AMEF es parte del razonamiento RCM; no se presenta como un proceso independiente desconectado.
- RCM no se representa como puntuación acumulada que decide automáticamente la política.
- Una previsión es derivada; una MaintenanceOccurrence es la demanda persistente.
- ReleaseAt, DueAt, MaintenanceDueEvent y WorkOrder son conceptos distintos. Consultar una previsión no crea una orden.
- La programación no altera DueAt ni el Job Plan.
- Los pasos detallados de un procedimiento/checklist no se convierten por defecto en órdenes independientes.
- El cierre técnico se distingue del financiero.
- PTW/LOTO permanece como frontera externa en el baseline.
- Los datos de ejecución aceptados pueden alimentar revisión; no modifican por sí solos una versión publicada.

El [diagrama de arquitectura funcional](../diagrams/arquitectura-funcional-cmms-v0.1.md) y las [secuencias funcionales](../diagrams/README.md) desarrollan este modelo. Son borradores para revisión; no describen una arquitectura técnica aprobada ni integraciones desplegadas.

---

## 5. Recorridos que hacen tangible la propuesta

### E2E-01 · De la ingeniería a la ejecución y el aprendizaje

P-101 es una bomba centrífuga de agua de refrigeración usada como caso didáctico. El recorrido permite explicar cómo un análisis de ingeniería se relaciona con un plan, una ocurrencia preventiva, una orden, la ejecución y una revisión posterior.

La secuencia visual pasa por el contexto del activo, Ingeniería de fiabilidad, el Plan de Mantenimiento del Proyecto, la previsión, la orden, su preparación/programación, la ejecución y el cierre técnico. El último paso deja una revisión en estado abierto. E2E-05 amplía ese punto como recorrido propio, sin elevarlo a una evaluación de eficacia aprobada.

Los datos de mantenimiento del recorrido son sintéticos. La aprobación y publicación ilustradas no son reales ni corporativas. La estrategia se describe como basada en condición, pero el ejemplo utiliza una recurrencia temporal para programar la ronda de medición; no constituye una alarma automática ni una política CONDITION aprobada.

### E2E-02 · Revisar una fuente y devolverla por evidencia insuficiente

Este recorrido parte de evidencia normalizada de un Job Plan de TouatGaz para el equipo 303-KJ-003A. La fuente aporta operaciones, duración y recursos observados, pero la revisión de origen no identifica ni valida la frecuencia asociada.

El flujo didáctico propone devolver la candidata para completar esa información. El proyecto de destino, la evaluación de aplicabilidad y la devolución son sintéticos: no se crea una adopción, una versión corporativa ni un plan publicado. Este caso muestra que conservar la incertidumbre y la procedencia es una salida válida del proceso.

### E2E-03 · De la previsión temporal a una orden sin duplicados

El recorrido sintético explica cinco pasos: revisar una política temporal, consultar la previsión, liberar una única ocurrencia, materializar la orden y registrar el evento DueAt. Repetir la evaluación de la misma política y episodio devuelve los mismos registros; no crea una segunda orden. El evento de vencimiento aporta evidencia temporal y tampoco genera otra orden.

Todos los activos, fechas, políticas e identificadores del ejemplo son sintéticos. La secuencia explica el contrato TRG-G01, pero no acredita ejecución local de flujos ni valida las variantes METER o CONDITION.

### E2E-04 · De un hallazgo preventivo a seguimiento correctivo

Una variante narrativa independiente de P-101 cambia la salida de ejecución para ilustrar un hallazgo («acumulación de lubricante») y una decisión explícita de crear una orden correctiva separada. La orden preventiva no amplía silenciosamente su alcance; el vínculo al hallazgo se conserva durante el recorrido hasta el cierre técnico sintético. El caso original E2E-01 permanece sin hallazgos.

La secuencia se apoya en el contrato de Work Management, pero los datos y la decisión son didácticos. No atribuye causa, severidad ni prioridad; tampoco define diagnóstico, autorización, roles locales o workflow de entrada. Consulta el [mapa y la secuencia visual E2E-04](../screens/scenario-screen-map-e2e-04.md): ilustran la relación propuesta, pero no acreditan un workflow implementado.

### E2E-05 · De la ejecución a la revisión humana de eficacia

Este recorrido reutiliza el caso sintético original E2E-01, no la variante correctiva E2E-04. Parte del feedback asociado a WO-2041: una ejecución registrada como COMPLETED_AS_PLANNED, dos lecturas ilustrativas y ningún hallazgo de seguimiento. La revisión DEMO-REVIEW-P101-001 permanece OPEN en el paquete fuente.

La secuencia visual reúne la información, distingue tiempo transcurrido de esfuerzo de mano de obra y comprueba qué falta para interpretar las lecturas: baseline validado, tendencia, perfil de riesgo, umbrales y criterios locales. El caso no incluye esas referencias, por lo que la experiencia propuesta termina solicitando evidencia y manteniendo abierta la revisión.

Esta solicitud es una interacción didáctica nueva, no una decisión histórica del paquete P-101. No se calcula un índice de eficacia, no se declara que la política haya funcionado o fallado y no se modifica el Plan de Mantenimiento del Proyecto. Consulta el [mapa de pantallas E2E-05](../screens/scenario-screen-map-e2e-05.md), la [secuencia visual E2E-05](../screens/scenario-screen-sequence-e2e-05.html) y el [paquete sintético derivado](../scenarios/cases/E2E05_P101_SYNTHETIC_EFFECTIVENESS_REVIEW_V1.json).

**Lectura conjunta de los cinco escenarios:** E2E-01 es el recorrido base; E2E-02 muestra la devolución de una fuente incompleta; E2E-03 explica la materialización temporal idempotente; E2E-04 ilustra una rama correctiva independiente; E2E-05 muestra cómo preparar una revisión sin convertir evidencia insuficiente en una conclusión. Son relatos documentales con distinto respaldo, no cinco capacidades operativas acreditadas.
---

## 6. Qué existe y qué se propone

CMMS 2.0 cuenta con artefactos demostrativos y de prototipado que cumplen propósitos distintos. No deben combinarse visualmente como si fueran una aplicación única.

| Material | Qué aporta | Qué no demuestra |
|---|---|---|
| Centro de experiencia P-101 | Demo funcional y pedagógica documentada en 28 etapas y cinco bloques; explica decisiones y controles del método | No es una aplicación CMMS productiva ni una instrucción de mantenimiento aprobada |
| Prototipo 04 AMEF–RCM | Exploración de vistas y controles para AMEF, árbol RCM, aplicabilidad, revisión y trazabilidad, con datos/reglas simulados | No acredita persistencia productiva, aprobaciones corporativas ni conexión con CMMS |
| Flujo didáctico para el GC | Guion de pregunta, acción, decisión, punto de control y salida de cada etapa | No es navegación aprobada ni evidencia de adopción |
| 13 láminas / 20 marcos conceptuales | Propuesta de experiencia objetivo conectada a tareas y escenarios | No es captura de runtime ni comportamiento implementado |

El [catálogo de pantallas](../screens/README.md) incluye fichas narrativas de cada lámina. La sección de inventario se etiqueta como **CONCEPTO FUTURO — NO IMPLEMENTADO**. Las capturas auténticas del Centro de experiencia y del Prototipo 04 aún deben extraerse de sus fuentes, fecharse e identificarse. La revisión de escritorio del catálogo fue parcial; quedan pendientes la revisión funcional formal y la comprobación de impresión.

---

## 7. Gobierno, personas y límites

La propuesta separa las acciones que el sistema puede ejecutar de las decisiones que requieren autoridad humana. El sistema puede organizar evidencia, aplicar reglas configuradas, calcular previsiones y validar completitud conforme a contratos. La persona responsable debe confirmar el análisis, decidir aplicabilidad, aprobar/publicar el plan, gestionar excepciones y aceptar la información de retorno según la autoridad que se acuerde.

Los perfiles que aparecen en los recorridos —fiabilidad, planificación, ejecución, supervisión y operaciones— son roles funcionales candidatos para explicar tareas. **No constituyen una matriz de permisos ni una asignación de autoridad aprobada.** Deben definirse las responsabilidades locales, especialmente para revisión/publicación del plan, programación, cierre técnico, seguimiento correctivo y eficacia.

La solución mantiene además fronteras explícitas: no se presume conexión con inventario, compras, permisos PTW/LOTO, IoT o sistemas corporativos. La arquitectura técnica y la plataforma de implementación no son objeto de decisión en este borrador.

---

## 8. Valor esperado y cómo comprobarlo

La siguiente tabla plantea hipótesis funcionales. No son resultados observados ni estimaciones económicas.

| Capacidad | Valor funcional esperado | Evidencia necesaria para comprobarlo |
|---|---|---|
| Contexto del activo y trazabilidad | Facilitar que el análisis y el trabajo se entiendan desde el activo y su fuente | Trazabilidad de identificadores, procedencia y referencias en un caso revisado |
| Ingeniería RCM explicable | Hacer visible por qué se propone una política y qué decisión corresponde a una persona | Revisión experta del razonamiento, evidencia y resultado de un caso |
| Adopción gobernada de estándares | Reutilizar fuentes sin convertir datos incompletos en decisiones implícitas | Calidad de procedencia, aplicabilidad y excepciones revisadas por especialistas |
| Plan versionado del proyecto | Mantener actividades, fuentes, cambios y revisiones bajo un control común | Criterios de revisión/publicación acordados y consistencia de versiones |
| Demanda sin duplicidad | Distinguir previsión, ocurrencia y orden, y preservar idempotencia | Pruebas del contrato con reintentos, concurrencia, errores y eventos temporales |
| Información de retorno | Conservar resultados efectivos para revisión posterior | Aceptación de actuals, completitud, timestamps y criterio de eficacia acordado |

No se dispone de línea base ni de indicadores validados para cuantificar ahorro, reducción de costes, disponibilidad, productividad o ROI. Si más adelante se desea medir esos efectos, deberán definirse fuentes, denominadores, periodos y responsables de validación antes de publicar cifras.

---

## 9. Validación y siguiente paso propuesto

El siguiente paso proporcionado al estado actual es una **revisión funcional y editorial del dossier**, incluidos los cinco recorridos, no un piloto operativo. La documentación no define un emplazamiento, participantes, datos autorizados ni criterios de salida de un piloto en planta.

La revisión propuesta contrasta:

1. los cinco escenarios E2E con sus fuentes, variantes, invariantes y decisiones humanas;
2. la materialización temporal idempotente de E2E-03 y la separación de scope correctivo de E2E-04;
3. en E2E-05, la suficiencia de evidencia, el estado OPEN y la ausencia de conclusión o cambio de plan;
4. la arquitectura funcional, sus diagramas y las 13 fichas de pantalla;
5. las capturas auténticas con sus pies y afirmaciones;
6. la necesidad, el valor esperado y las decisiones ejecutivas con evidencia comprobable.

La [propuesta de validación funcional](../evidence/propuesta-validacion-funcional-v0.1.md) contiene los gates, la ficha de observaciones y los criterios para permitir el ensamblado. No fija fechas, personas ni aprobadores. Un posible piloto operativo debe considerarse después de definir su emplazamiento, alcance, participantes, información autorizada, autoridad y criterios de salida.

---

## 10. Cierre ejecutivo

CMMS 2.0 tiene un modelo funcional documentado para relacionar ingeniería, planificación y trabajo; cinco escenarios que hacen visibles el recorrido principal, una devolución ante evidencia incompleta, demanda temporal, seguimiento correctivo y revisión de retorno; además de artefactos didácticos y de prototipado para explicar parte de la experiencia. También mantiene límites explícitos: las pantallas de experiencia objetivo no son producto implantado, varias decisiones locales siguen abiertas y no existe evidencia para cuantificar beneficios económicos.

**La decisión que debe facilitar este dossier continúa pendiente de definición con sus destinatarios.** Hasta entonces, este documento sirve para revisar la propuesta funcional y reunir evidencia, no para solicitar una autorización ejecutiva que no haya sido acordada.

---

## Anexos de trabajo

- [Arquitectura funcional por bloques y secuencias](../diagrams/README.md)
- [Registro de escenarios y casos](../scenarios/SCENARIO_REGISTER_V1.md)
- [Índice y secuencias de pantallas](../screens/README.md)
- [Fichas de las 13 láminas](../screens/fichas-pantalla-v0.1.md)
- [Matriz de afirmaciones y evidencias](../evidence/matriz-afirmaciones-y-evidencias-v0.1.md)
- [Propuesta de validación funcional](../evidence/propuesta-validacion-funcional-v0.1.md)
- [Plan de capturas auténticas](../screens/capture-plan.md)
