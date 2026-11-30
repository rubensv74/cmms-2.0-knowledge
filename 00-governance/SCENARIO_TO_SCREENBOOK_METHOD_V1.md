# Método reutilizable: escenarios de extremo a extremo y secuencias de pantallas

**ID:** MTH-SCN-01  
**Versión:** 1.0  
**Fecha:** 30 de noviembre de 2026  
**Estado:** método de trabajo para preparar el dossier CMMS; validación de aplicación pendiente.  
**Aplicación inicial:** CMMS 2.0, espacio del dossier CMMS.  
**Uso previsto:** adaptar el método a otros productos y desarrollos sin trasladarles decisiones funcionales de CMMS.

## 1. Propósito

Convertir una arquitectura funcional y sus capacidades en recorridos comprensibles de principio a fin, representados mediante secuencias de pantallas conectadas y datos coherentes. El resultado debe servir para:

- comprobar que el producto se entiende como un proceso y no como una lista de módulos;
- explicar qué hace cada persona y qué aporta el sistema;
- mostrar entradas, decisiones, salidas, excepciones y handoffs entre capacidades;
- preparar un prototipo narrativo y visual para un dossier;
- mantener trazabilidad entre fuente funcional, escenario, pantalla, dato y afirmación del dossier.

**Una pantalla no es un escenario.** Un escenario describe un objetivo de negocio desde un desencadenante hasta un resultado verificable. Puede atravesar varias pantallas, capacidades, decisiones humanas y ramas. Una pantalla puede servir a más de un escenario.

## 2. Límites y principios

1. **Delimitar el alcance antes de declarar cobertura completa.** “Todos los escenarios” significa todos los escenarios acordados para el alcance y versión definidos, no todas las situaciones posibles del dominio.
2. **Usar fuentes vigentes.** La jerarquía del proyecto CMMS está en [AGENTS.md](../AGENTS.md). Las hipótesis no sustituyen contratos, decisiones o evidencia.
3. **Separar lo demostrado de lo propuesto.** Cada recorrido y pantalla conserva su estado: DEMO, PROTOTYPE, PLANNED, FUTURE u OPEN, con fuente y fecha.
4. **Mostrar autoridad humana con claridad.** Distinguir dato, cálculo, recomendación, decisión humana, aprobación y acción operativa.
5. **Conservar los contratos entre pasos.** La salida de una pantalla debe coincidir con la entrada que consume la siguiente; mantener identidad, versión, estado y procedencia.
6. **Mantener un único conjunto de datos sintéticos por caso.** No cambiar nombres, unidades, fechas, revisiones o decisiones de una pantalla a otra sin mostrar el cambio.
7. **Etiquetar lo sintético.** Los datos didácticos y las aprobaciones simuladas no deben parecer registros reales ni decisiones corporativas.
8. **Reutilizar referencias visuales sin copiar su dominio.** La apariencia puede inspirar composición, navegación, densidad y tratamiento de estados; la semántica funcional debe venir de CMMS.
9. **No presuponer plataforma ni implementación.** La secuencia puede representarse como storyboard, screenbook o prototipo navegable. Su formato no decide la tecnología del producto.

## 3. Entradas requeridas

Antes de modelar escenarios, reunir y enlazar:

- visión, alcance, usuarios y exclusiones del producto;
- bloques/capacidades funcionales y sus entradas/salidas;
- procesos, contratos, reglas de negocio y decisiones vigentes;
- mapa de navegación, catálogo de pantallas y componentes de referencia;
- demos, prototipos, capturas y fixtures existentes, con versión y estado;
- preguntas abiertas, responsables y evidencia pendiente;
- audiencia del dossier y decisión o conversación que debe facilitar.

Si falta una regla necesaria, registrarla como OPEN. No inventar una respuesta para completar el recorrido.

## 4. Secuencia del método y puntos de control

### Paso 0 — Fijar objetivo y alcance

Definir producto, versión de referencia, audiencia, propósito del dossier, decisión que se espera, alcance funcional incluido y exclusiones.

**Salida:** ficha de encargo y límite de cobertura.

**Gate 0:** se puede explicar qué producto se presenta, a quién y para qué.

### Paso 1 — Inventariar fuentes y madurez

Revisar contratos, decisiones, prototipos y evidencias. Registrar para cada fuente su versión, fecha, autoridad y límites. Clasificar las capacidades como demostradas, prototipadas, planificadas, futuras o abiertas.

**Salida:** índice de fuentes y tabla de madurez.

**Gate 1:** ninguna pantalla o afirmación se presentará como implementada solo porque exista un mockup o documento.

### Paso 2 — Definir el mapa de capacidades

Ordenar las capacidades por responsabilidad, entradas, decisiones, salidas y consumidores. Identificar qué capacidades comparten un flujo y cuáles son rutas alternativas.

**Salida:** mapa de bloques y dependencias funcionales.

**Gate 2:** los handoffs están identificados; no se confunden bloques, procesos y pantallas.

### Paso 3 — Crear el registro de escenarios

Inventariar los objetivos de negocio dentro del alcance. Un escenario completo incluye inicio, precondiciones, recorrido, decisiones, resultado y cierre. Identificar rutas alternativas, ciclos de revisión y excepciones.

**Salida:** Scenario Register, con un identificador estable por escenario.

**Gate 3:** cada capacidad dentro del alcance queda cubierta por un escenario, declarada transversal o marcada sin escenario por una razón explícita.

### Paso 4 — Elegir y normalizar los datos del caso

Seleccionar un caso representativo. Preparar su fixture canónica con identidades, contexto, fuentes, valores, fechas, unidades, revisiones, estados y eventos. Definir qué valores son sintéticos y qué reglas están pendientes.

**Salida:** Synthetic Case Pack y diccionario de datos.

**Gate 4:** los valores y estados permiten recorrer todos los pasos sin contradicciones. Las decisiones simuladas se distinguen de las aprobaciones reales.

### Paso 5 — Desarrollar las secuencias

Dibujar cada escenario con actores, capacidades, decisiones, estados y handoffs. Representar ramas solo cuando cambien el resultado, autoridad, datos o siguiente paso. Incluir el bucle de feedback cuando una salida pueda reabrir una decisión anterior.

**Salida:** secuencias funcionales de extremo a extremo.

**Gate 5:** cada secuencia termina en un resultado verificable y no salta decisiones ni capacidades.

### Paso 6 — Traducir cada secuencia a pantallas

Para cada paso, decidir si requiere una pantalla principal, secundaria, workspace, inspector, interacción interna o ninguna pantalla nueva. Mantener el mapa de navegación coherente y evitar crear un destino de menú por cada etapa.

**Salida:** storyboard y Screen-to-Scenario Map.

**Gate 6:** cada pantalla tiene una tarea, entrada, acción, salida y siguiente consumidor identificados.

### Paso 7 — Crear la secuencia visual

Diseñar los marcos con datos del Synthetic Case Pack. Reutilizar patrones visuales aprobados o referencias existentes. Etiquetar visiblemente DEMO, PROTOTYPE, PLANNED, FUTURE y OPEN según corresponda. Registrar la fuente de cada captura o referencia.

**Salida:** screenbook narrativo o prototipo de recorrido.

**Gate 7:** la audiencia puede seguir el caso sin explicación oral para comprender qué ocurre y por qué.

### Paso 8 — Redactar y ensamblar el dossier

Usar los escenarios como hilo narrativo. Introducir arquitectura y capacidades donde ayuden a explicar el recorrido; enviar detalle funcional, fichas de pantallas, diagramas y evidencias a anexos. Vincular cada afirmación importante a una fuente o evidencia.

**Salida:** cuerpo ejecutivo y anexos conectados a las fuentes.

### Paso 9 — Hacer revisión de consistencia

Revisar los contratos funcionales y la historia visual como un conjunto: datos, nombres, versiones, unidades, estados, decisiones, navegación, roles, etiquetas de madurez y pies de imagen. Comprobar ramas, retornos, errores, bloqueos y escenarios excluidos.

**Gate de cierre:** no hay salidas huérfanas, pantallas sin escenario, saltos injustificados, contradicciones de datos ni afirmaciones de madurez sin respaldo. Las cuestiones abiertas tienen dueño o quedan señaladas como tales.

## 5. Ficha de escenario

Usar una fila por escenario y ampliar en una ficha cuando sea necesario:

| Campo | Contenido |
|---|---|
| Scenario ID / nombre | Identificador estable y título orientado al objetivo |
| Objetivo | Resultado que necesita conseguir el usuario |
| Desencadenante | Evento, necesidad o decisión que inicia el recorrido |
| Actor principal / participantes | Quién actúa y quién decide o revisa |
| Alcance y precondiciones | Capacidades incluidas, datos y estados iniciales |
| Ruta principal | Secuencia de pasos y handoffs |
| Ramas / excepciones | Alternativas relevantes, bloqueos, devoluciones y motivo |
| Decisiones humanas | Qué decide la persona, con qué autoridad y evidencia |
| Respuesta del sistema | Qué valida, calcula, recomienda, presenta o registra |
| Salida verificable | Objeto, estado o decisión que cierra el escenario |
| Siguiente consumidor / ciclo | Capacidad que recibe la salida o revisión que se reabre |
| Madurez | DEMO / PROTOTYPE / PLANNED / FUTURE / OPEN |
| Fuentes / validación pendiente | Documentos, fixtures, evidencias y preguntas abiertas |

## 6. Ficha de pantalla dentro del escenario

| Campo | Contenido |
|---|---|
| Screen ID / tipo | ID y tipo: principal, secundaria, interna, inspector o futura |
| Scenario ID / paso | Escenario al que pertenece y posición |
| Usuario y tarea | Quién la usa y qué necesita resolver |
| Contexto de entrada | Identificadores, selección, versión y estado recibidos |
| Datos visibles / procedencia | Valores, fuente, revisión y etiqueta sintética |
| Acción principal | Qué hace el usuario |
| Decisión humana | Selección, validación, aprobación, rechazo u override |
| Respuesta del sistema | Resultado, recomendación, cálculo o cambio de estado |
| Salida y consumidor | Datos resultantes y pantalla/capacidad que los recibe |
| Estados y excepciones | Loading, empty, error, blocked, stale, unavailable o devolución |
| Evidencia y madurez | Artefacto real o concepto, versión y qué demuestra |
| Referencia visual | Fuente reutilizada, patrón aplicado y adaptación funcional |

## 7. Convención de datos y madurez

Para el método, usar una etiqueta visible y uniforme:

- **DEMO — FUNCIONAL / DIDÁCTICA:** recorrido observado en un artefacto identificable; no implica que sea el producto operativo.
- **PROTOTYPE — SIMULATED:** comportamiento o interacción explorados con datos/reglas simulados.
- **PLANNED — CONTRACTED:** capacidad contemplada en una fuente funcional, aún no probada en runtime.
- **FUTURE — CONCEPT:** propuesta sin compromiso funcional aprobado.
- **OPEN — DECISION / EVIDENCE REQUIRED:** falta decisión, fuente, responsable o validación.

La etiqueta debe describir el artefacto visible, no el grado de confianza del autor. Se puede añadir una nota sobre el dato sintético sin sustituir la etiqueta de madurez.

## 8. Uso de pantallas de otros productos

Cuando se reutilicen pantallas de AssetPlan u otro producto:

1. Identificar imagen y fuente exactas, versión, fecha y estado.
2. Determinar si es captura de runtime, prototipo o concepto antes de usarla como evidencia.
3. Extraer únicamente patrones visuales pertinentes: navegación, jerarquía, filtros, tarjetas, tablas, inspector, estados o tratamiento de procedencia.
4. Mapear cada patrón a la tarea de CMMS y rediseñar etiquetas, objetos, acciones y relaciones según los contratos de CMMS.
5. No transferir reglas, roles, datos, KPI ni semántica del dominio de origen.
6. Conservar el original y documentar toda adaptación o anotación.

Para la aplicación inicial, el repositorio de AssetPlan mantiene referencias visuales en [current-screens-dossier](https://github.com/rubensv74/app_preserv/tree/main/docs/roadmaps/assets/current-screens-dossier). Se usarán como referencia visual; no acreditan por sí solas comportamiento de CMMS.

## 9. Aplicación inicial a CMMS 2.0

El alcance de aplicación se limita al modelo documentado C00–C07 y al estado funcional vigente. La preparación del dossier CMMS ya contiene una base de pantallas conceptual y un plan de captura; este método ordena el siguiente paso: conectar escenarios, datos y pantallas.

### Registro inicial candidato

| ID | Escenario candidato | Ruta / resultado | Estado y límite |
|---|---|---|---|
| CMMS-E2E-01 | Ingeniería RCM a ejecución y aprendizaje | Contexto del activo → evidencia/AMEF cuando aplique → decisión RCM humana → plan revisado → demanda → preparación → ejecución → cierre técnico → revisión | P-101 es un caso sintético candidato. El ciclo completo no está validado como runtime integrado. |
| CMMS-E2E-02 | Adopción de estándar al plan del proyecto | Activo → consulta de fuente/version → decisión de aplicabilidad → aceptar/adaptar/excluir con motivo → revisión del plan → handoff al ciclo operacional | La ruta está definida funcionalmente; adopción y aprobación por proyecto conservan decisiones pendientes. Converge en el plan; no duplica el ciclo operacional. |
| CMMS-E2E-03 | Demanda preventiva por tiempo, contador o condición | Plan publicado → forecast/occurrence → ReleaseAt/DueAt → materialización explícita de la siguiente orden → Work Management | Son variantes del tramo de demanda, no tres ciclos independientes. No presentar una previsión como orden ni generar todo el trabajo futuro. |
| CMMS-E2E-04 | Hallazgo de ejecución con seguimiento correctivo | Ejecución → finding → decisión de seguimiento → vínculo a trabajo correctivo → ejecución y cierre | El contrato contempla el vínculo de hallazgo a orden correctiva; el intake/diagnóstico correctivo requiere discovery adicional. No mostrarlo como flujo cerrado. |
| CMMS-E2E-05 | Feedback y revisión de eficacia | Actuals/hallazgos aceptados → evaluación → solicitud de cambio → revisión/versionado gobernado | Bucle de aprendizaje del ciclo principal. Criterio local y autoridad deben validarse. |

Las rutas de ingeniería RCM y de adopción de estándares convergen en el plan, y desde allí comparten la demanda y el trabajo. El caso P-101 puede servir como fixture inicial, pero antes de usarlo en secuencias se deben reconciliar sus estados de ejemplo, especialmente los marcados como `to_validate` frente a aprobaciones simuladas. El dossier CMMS conserva el inventario de fuentes, el screenbook y los límites vigentes.

### Referencias CMMS

- [Dossier CMMS — punto de entrada](../09-dossiers/cmms/README.md)
- [Conjunto de pantallas y límites](../09-dossiers/cmms/screens/README.md)
- [Matriz de narrativa por pantalla](../09-dossiers/cmms/screens/narrative-matrix.md)
- [Functional Journey](../02-functional/process-model/functional-journey.md)
- [Matriz Persona vs Sistema](../02-functional/process-model/human-system-decisions.md)
- [Screen Map V1](../07-it-handoff/05-ui/screen-map.md)
- [Fixture P-101](../06-ui-ux/functional-lab/cases/P101/p101-case.v1.json)

## 10. Criterios para adaptar el método a otro desarrollo

En una nueva iniciativa, conservar el método y reemplazar los insumos:

- dominio, alcance, audiencia y decisión;
- taxonomía de capacidades y contratos;
- actores, reglas y autoridad;
- casos y conjunto sintético de datos;
- biblioteca de pantallas y evidencias disponibles;
- etiquetas de madurez, gates y criterios de aceptación.

No copiar el Scenario Register de CMMS ni su ciclo de mantenimiento. Reutilizar la estructura de fichas, las reglas de trazabilidad y los gates de consistencia.

## 11. Definición de terminado del paquete de escenarios

El paquete está listo para alimentar un dossier cuando:

- el alcance y la cobertura se pueden enumerar;
- cada escenario tiene inicio, fin, decisiones, excepciones y salidas verificables;
- cada handoff tiene productor y consumidor identificados;
- cada pantalla pertenece a uno o más escenarios o se justifica como navegación transversal;
- los datos sintéticos tienen una sola fuente canónica y son consistentes;
- se distingue lo demostrado, prototipado, planificado, futuro y abierto;
- las referencias visuales tienen procedencia y no importan semántica ajena;
- el storyboard permite seguir la historia pantalla a pantalla;
- las preguntas sin resolver aparecen como abiertas y no como decisiones implícitas.

La aprobación funcional del caso, las decisiones de negocio y cualquier validación de implementación permanecen en sus respectivos gates; este método documental no las sustituye.
