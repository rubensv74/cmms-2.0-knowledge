# Storyboard maestro CMMS — v0.1

> **Estado:** borrador; no aprobado por Rubén ni por Gerencia.  
> **Propósito:** explicar CMMS de forma comprensible y derivar de esa historia el guion de pantallas y los insumos para la definición funcional y técnica.  
> **Naturaleza:** storyboard conceptual con datos de ejemplo. No representa una aplicación implementada, una captura real, una configuración corporativa ni una arquitectura aprobada.

## Decisión que debe facilitar

Al terminar la lectura, Gerencia debería poder responder: **¿Este recorrido representa fielmente las decisiones de diseño conceptual trabajadas durante 2026? ¿Qué refleja lo acordado, qué debe corregirse y qué asuntos siguen abiertos antes de continuar?**

El material no pide aprobar una tecnología, presupuesto, calendario ni implantación.

## Dos salidas enlazadas

1. **Historia para Gerencia:** necesidad, decisiones humanas, recorrido y límites; sin códigos de requisitos, rutas del repositorio ni detalles internos de preparación.
2. **Derivación para producto:** pantallas conceptuales, datos, acciones, respuestas, componentes posibles y requisitos o contratos por concretar.

Las etiquetas **confirmado**, **parcial/abierto**, **ilustrativo** y **futuro** describen la madurez. Los datos del caso no son evidencia operativa.

## Caso didáctico común

Ejemplo inventado: una bomba llamada **P-204** impulsa agua de refrigeración hacia un intercambiador. El equipo, la situación, las observaciones y los valores de futuras maquetas serán ficticios. El ejemplo no es un caso de proyecto, avería real, estándar corporativo ni regla aprobada.

No se inventan umbrales de vibración, criticidad, puntuaciones de riesgo, frecuencias, costes ni permisos. Si una maqueta necesita un valor para explicar la interacción, se marcará como **dato ilustrativo**.

## Historia para Gerencia

### Apertura — Una intervención debería tener un motivo visible

En una planta hay equipos que cumplen funciones necesarias para que el proyecto opere. Cuando alguien propone mantener uno, hace falta entender qué función cumple, qué podría impedirla, qué consecuencias tendría y por qué se recomienda una actividad.

CMMS pretende reunir ese razonamiento y conectarlo con el trabajo que se prepara y ejecuta. No sustituye el criterio de ingeniería, planificación ni de quienes autorizan el trabajo.

### S01 — Entender de qué equipo hablamos

El usuario llega a la ficha de P-204 y puede situar el equipo dentro de su proyecto y contexto físico. La ficha reúne la identidad del activo y la información necesaria para empezar a analizarlo.

**Idea clave:** antes de decidir qué mantenimiento hacer, hay que saber cuál es el equipo, dónde está y qué relación tiene con el proceso.  
**Límite:** no añadir a la maqueta una jerarquía física o funcional inventada.

### S02 — Acordar qué función debe cumplir

El equipo no se analiza solo por su nombre. Se describe la función esperada y qué significaría que dejase de cumplirla. Así se distingue la pérdida de función del daño físico concreto que podría provocarla.

**Idea clave:** «¿qué debe hacer este equipo y qué pasaría si no lo hace?».  
**Límite:** no asignar criticidad, puntuación de riesgo ni umbral sin una regla definida y aprobada.

### S03 — Analizar cómo podría perder esa función

En la ruta de ingeniería, el equipo y sus funciones se analizan para identificar fallos funcionales y modos de fallo. AMEF forma parte del análisis RCM; RCM guía una decisión razonada sobre la estrategia de mantenimiento. El sistema organiza la información; la persona toma la decisión.

**Idea clave:** la aplicación ayuda a documentar el razonamiento; no decide por sí sola cuál es el mantenimiento correcto.  
**Límite:** no mostrar un algoritmo RCM, una puntuación automática ni una estrategia irrevocable.

### S04 — Revisar otras fuentes de mantenimiento

No todo mantenimiento nace de RCM. Puede proceder de una fuente corporativa, del fabricante, de experiencia experta u otra base reconocida. Antes de usar una fuente, el equipo necesita saber de dónde viene, qué versión tiene y si es aplicable.

En un ejemplo separado, una fuente disponible se revisa y se devuelve porque su frecuencia todavía no está validada. Esta rama representa una revisión incompleta, no una adopción satisfactoria.

**Idea clave:** hay más de una fuente posible y una fuente incompleta no debe transformarse en una regla aprobada.  
**Límite:** no presentar datos sintéticos como estándar aprobado.

### S05 — Preparar el plan de mantenimiento del proyecto

Las decisiones de ingeniería y las fuentes revisadas pueden alimentar un plan del proyecto. El plan debe mostrar actividades propuestas, procedencia y cambios locales. Un cambio de proyecto no debe alterar silenciosamente la fuente maestra.

**Idea clave:** el proyecto necesita una versión propia y revisable; una propuesta y un plan publicado no son lo mismo.  
**Límite:** la autoridad, las etapas exactas de aprobación y quién puede publicar siguen sujetas al contrato de gobierno. Usar estados neutros como «en revisión» hasta confirmar responsabilidades.

### S06 — Anticipar cuándo podría tocar el siguiente trabajo

A partir de un plan vigente, CMMS puede representar una previsión de la siguiente necesidad. Una previsión es una expectativa; no es una orden de trabajo. Cuando se alcanza la condición temporal definida por el plan, se registra el vencimiento y el trabajo puede materializarse según las reglas aprobadas.

**Idea clave:** previsión, vencimiento y orden de trabajo son momentos distintos.  
**Límite:** no sugerir que se generan de una vez todas las órdenes futuras ni que hay alarma automática si la regla no lo establece.

### S07 — Preparar el trabajo antes de ejecutarlo

La orden reúne la actividad, el plan de trabajo reutilizable si aplica, el procedimiento o checklist, documentos relevantes y restricciones conocidas. Si el trabajo requiere permisos externos, la pantalla muestra el límite y el estado de esa coordinación, sin fingir que CMMS controla un proceso de permisos aún fuera de alcance.

**Idea clave:** planificar el trabajo y ejecutar cada paso son tareas distintas; la información técnica debe estar disponible al preparar la intervención.  
**Límite:** no mezclar Job Plan con la orden ni presentar el permiso externo como integración existente.

### S08 — Registrar lo que ocurrió realmente

Durante y después de la intervención se registran el resultado y los datos reales que contemple el contrato funcional. La orden no debe considerarse cerrada técnicamente por el mero hecho de que alguien haya terminado una tarea; las reglas de cierre y validación deben ser visibles y coherentes.

**Idea clave:** el trabajo ejecutado devuelve información útil al sistema.  
**Límite:** no inventar criterios de cierre, autoridad local ni catálogo definitivo de datos reales.

### S09 — Separar un hallazgo y abrir la acción que corresponda

Si durante una tarea aparece un hallazgo que requiere reparación, el recorrido puede abrir una rama correctiva relacionada con el equipo y con la orden de origen. La necesidad preventiva que originó la visita y la reparación correctiva deben seguir siendo distinguibles.

**Idea clave:** un hallazgo puede generar otro trabajo; no se debe ocultar dentro del cierre del preventivo.  
**Límite:** la ruta de hallazgos tiene aspectos parciales. La pantalla ilustrará la relación, no un flujo corporativo completamente cerrado.

### S10 — Aprender sin cambiar el plan automáticamente

Los datos reales, los hallazgos y la revisión de eficacia pueden aportar evidencia para proponer cambios. Esa evidencia puede iniciar una revisión gobernada, pero no modifica automáticamente el plan publicado. Si faltan línea base, criterio o autoridad para evaluar eficacia, el resultado se deja abierto.

**Idea clave:** CMMS puede ayudar a cerrar el ciclo de aprendizaje y conservar por qué se propone un cambio.  
**Límite:** no mostrar eficacia aprobada si faltan criterio, datos y autoridad confirmados.

## Ramas que no deben forzarse en el relato principal

- **Fuente incompleta:** inspección, incertidumbre y devolución para completar; no adopción.
- **Materialización temporal e idempotente:** detallar reintentos sin duplicidad en requisitos y pruebas; no cargar el relato gerencial de jerga técnica.
- **Hallazgo correctivo:** rama enlazada con el trabajo de origen y declarada parcial.
- **Revisión de eficacia:** mantener abierta si faltan criterio y autoridad.

## Salida A — Guion del dossier gerencial

Estructura sugerida:

1. Qué problema intenta resolver la aplicación.
2. Qué recorrido propone: diez escenas en una historia visual, con texto breve por pantalla.
3. Qué decisiones conserva en manos de las personas.
4. Cómo pasa una decisión a trabajo preparado, ejecutado y revisado.
5. Qué caminos alternativos existen y cuáles siguen abiertos.
6. Preguntas para Gerencia: qué refleja lo hablado, qué debe corregirse y qué queda pendiente.
7. Anexo visual con pantallas conceptuales y datos explícitamente ficticios.

La versión de Gerencia no mostrará IDs de repositorio, nombres de procedimientos, PR, códigos de contrato, estados internos de validación ni rutas técnicas. Se usarán expresiones comprensibles como «fuente funcional», «decisión pendiente» o «ejemplo ficticio», o se omitirán referencias que no ayuden a decidir.

## Salida B — Guion de pantallas y definición de producto

Cada escena generará una ficha con: identificador y título; usuario y objetivo; contexto; datos y procedencia; acción y decisión humana; respuesta esperada; estado antes/después; próximo destino; regla representada; estados vacío/bloqueo/error; componentes candidatos; responsabilidades de la pantalla anfitriona; requisitos derivados; fuente y validación pendiente.

| Escena | Pantalla conceptual | Objetivo | Madurez |
|---|---|---|---|
| S01 | Ficha y contexto del equipo | Situar el activo y su contexto | Contratos de Asset Experience; geometría visual pendiente |
| S02 | Funciones y fallos funcionales | Definir función y pérdida de función | Journey funcional; datos ficticios |
| S03 | Análisis de fallos y decisión RCM | Registrar análisis y decisión humana | Journey RCM; no cálculo automático |
| S04 | Revisión de fuente | Comprobar procedencia, versión y aplicabilidad | Devolución didáctica; no adopción |
| S05 | Plan de mantenimiento del proyecto | Revisar cambios y versión propuesta | Principios confirmados; aprobación/publicación local por validar |
| S06 | Previsión y siguiente vencimiento | Distinguir expectativa, vencimiento y orden | Contrato temporal; reglas concretas según plan |
| S07 | Orden y preparación de ejecución | Reunir actividad, documentos y restricciones | Paquete de ejecución; frontera de permiso externo |
| S08 | Resultado y cierre técnico | Registrar datos reales y completar el trabajo | Parte del contrato; reglas locales por confirmar |
| S09 | Hallazgo y trabajo correctivo | Relacionar hallazgo y reparación | Flujo parcial/abierto |
| S10 | Evidencia y propuesta de revisión | Revisar aprendizaje sin mutación automática | Criterio y autoridad de eficacia pendientes |

Este inventario no afirma que existan diez pantallas implementadas. La selección final debe cotejarse con todos los requisitos funcionales aplicables.

## Derivación al paquete funcional y técnico

El storyboard alimenta el paquete de producto; no lo sustituye ni decide arquitectura.

| Capa | Insumo derivado | No inferir |
|---|---|---|
| Requisitos funcionales | Tareas, acciones, resultados, reglas, estados y errores | Reglas de negocio no respaldadas |
| UI y navegación | Mapa de pantallas, transiciones, permisos visibles y estados | Geometría exacta o runtime validado |
| Datos | Entidades, relaciones, procedencia, versiones y eventos | Esquema físico o datos productivos |
| Roles y gobierno | Decisiones humanas y puntos de aprobación | Cargos o permisos locales no confirmados |
| Integraciones y arquitectura | Fronteras, sistemas externos y contratos por decidir | API, SQL, Power Platform o despliegue como arquitectura aprobada |
| No funcionales | Necesidades de auditabilidad, seguridad, disponibilidad, uso e intercambio por confirmar | SLA, tecnología o rendimiento sin fuente |
| Verificación | Criterios de aceptación, escenarios, entradas, salidas y evidencia | PASS de Studio/runtime por existir un mockup |

## Componentes y patrones visuales: doble estado

Cada candidato se valora en dos ejes: **madurez en origen** y **aplicabilidad en CMMS**. La lista es para inspección, no para adopción.

| Necesidad / escenas | Fuente candidata | Aplicabilidad CMMS | La pantalla anfitriona sigue siendo responsable de |
|---|---|---|---|
| Identidad y contexto, S01–S10 | IAP PageHeader y GlobalContextBar; patrones de AssetPlan | Candidatos; adopción CMMS pendiente | Resolver activo, proyecto, permisos y navegación |
| Inspector contextual, S01–S04/S07 | IAP EntityInspector | Candidato de fuente | Datos, selección, decisiones y reglas |
| Tablas y filtros, S04–S06 | IAP DataGridPro y FilterChips | Candidatos; no equivalen a grid CMMS contratado | Dataset, filtros, selección y operaciones |
| Comparación y versionado, S04–S05/S10 | IAP DiffViewer y SideBySideComparison | Candidatos | Aplicabilidad y registro de decisión |
| Eventos, S05/S07–S10 | IAP ActivityTimeline | Candidato; no acredita auditoría CMMS | Fuente fiable, permisos y retención |
| Atención y preparación, S06–S07 | IAP NeedsAttentionInbox y SmartDrawer | Candidatos; datos del lab son ilustrativos | Prioridad, permisos, acciones y estado |
| Acciones masivas, S05–S06 | IAP BulkActionBar | Candidato; operación y permisos por definir | Elegibilidad, reversibilidad e idempotencia |

IAP y AssetPlan son repositorios/productos distintos. Que un control esté aprobado en AssetPlan no significa que CMMS lo haya adoptado. Las fuentes IAP candidatas y sus pruebas de laboratorio no son evidencia de uso productivo ni validación compartida. La pantalla anfitriona controla mapeo de datos, permisos, acciones, estado e integridad. Si ninguna fuente encaja, se documentará un candidato reutilizable nuevo y su contrato de validación.

## Afirmaciones y límites

| Afirmación posible | Tratamiento | Condición |
|---|---|---|
| AMEF forma parte del análisis RCM | Principio funcional | Coherencia con el journey vigente |
| RCM no es la única fuente | Mostrar una rama alternativa | No presentar fuente no normalizada como aprobada |
| El plan del proyecto conserva cambios locales | Mostrar versión y revisión | No inventar cargos ni aprobación final |
| Se separan previsión, vencimiento y orden | Explicación visual | No confundir forecast con WO |
| Los datos reales pueden apoyar el aprendizaje | Mostrar evidencia y propuesta | No afirmar eficacia demostrada sin criterio |
| Los componentes aceleran la experiencia | Opción de diseño | Confirmar fuente, host y gate de validación |
| El recorrido cubre el producto completo | No afirmarlo | Limitarse a escenarios documentados y revisar matriz |

## Criterios de aceptación de v0.1

- Las escenas se explican a personas sin experiencia en CMMS o ingeniería.
- El lector distingue dato ficticio, proceso funcional, decisión humana y asunto pendiente.
- No se convierten recomendaciones en automatismos ni contratos parciales en procesos cerrados.
- Cada requisito aplicable se asigna a una escena o se declara pendiente/excluido con motivo.
- El dossier no expone referencias internas que no ayuden a decidir.
- La derivación indica qué falta definir sin decidir tecnología por inferencia.
- Componentes separan madurez en origen y aptitud para CMMS.
- Ningún estado visual o técnico se marca como validado por existir en este documento.

## Pendientes para la siguiente versión

1. Cotejar las diez escenas con la especificación funcional más reciente y con la matriz de cobertura completa.
2. Revisar los datos P-204 antes de dibujar.
3. Revisar S02–S05 y la frontera entre recomendación, plan y publicación.
4. Derivar mapa completo de pantallas con estados, navegación, error, vacío y permisos por confirmar.
5. Cotejar requisitos y contratos con el handoff técnico.
6. Preparar primeras láminas y comprobar que las referencias internas no pasan al texto de Gerencia.
7. Revisar la composición con los responsables de IAP y CMMS.
8. Registrar comentarios de Rubén y decisiones de Gerencia en el control de cambios.

## Trazabilidad de trabajo — no trasladar a Gerencia

- Gobierno y límites: Product Truth Baseline y Decision Register.
- Escenarios: registro E2E-01 a E2E-05.
- Recorrido y decisiones humanas: Functional Journey y Human-System Decisions.
- Especificación disponible: el repositorio menciona un borrador v0.20. No se pudo releer su copia original en esta sesión; verificarla antes de cerrar cobertura o afirmar que el documento está cerrado.
- Mapa de pantallas y documentos de handoff: paquete 07-it-handoff.
- Madurez de patrones: catálogo de componentes CMMS, estándar visual y jerarquía de encabezado.
- Fuentes IAP: catálogo de candidatos y contratos/gates asociados; no equivale a validación CMMS.
- El dossier previo fue rechazado; no usarlo como baseline.

Los códigos y rutas de esta sección son internos y se eliminan del material de Gerencia.
