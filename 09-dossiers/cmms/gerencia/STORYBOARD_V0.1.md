# Storyboard v0.1 — Recorrido visual del CMMS para Gerencia

**Estado:** storyboard v0.1 utilizado como base de la candidata visual v0.1; pendiente de revisión de Rubén.  
**Base:** matriz de cobertura funcional v0.1 y fuentes funcionales localizadas a 2 de diciembre de 2026; trazabilidad de pantallas actualizada en la matriz v0.2.  
**Uso:** referencia interna de la secuencia, los datos sintéticos y los límites incorporados en las maquetas.  
**Idioma previsto para las pantallas y el dossier:** español de España.

## 1. Idea narrativa

El lector acompaña un único caso inventado desde el activo hasta la revisión de lo ocurrido. Ve dos caminos posibles para definir el mantenimiento —análisis de fiabilidad y consulta de una práctica de mantenimiento de ejemplo— y entiende cómo las decisiones humanas alimentan el plan, el trabajo y el aprendizaje.

La secuencia propone **12 pantallas de referencia**, no una regla de arquitectura. Si una revisión demuestra que dos tareas se pueden combinar sin perder comprensión, podrán agruparse. No se recortará capacidad funcional para reducir el número de pantallas.

## 2. Caso de demostración propuesto

Todo el caso y los datos descritos aquí son inventados para la maqueta. No representan una instalación, estándar, política o registro corporativo.

- **Proyecto:** Planta de demostración Norte.
- **Activo:** bomba de circulación P-204.
- **Servicio:** transferir agua de refrigeración al intercambiador E-204.
- **Contexto funcional:** la bomba contribuye a mantener el caudal de refrigeración del intercambiador.
- **Análisis:** modo de fallo ilustrativo de degradación de rodamientos; aumento de vibración/temperatura y posible reducción de la capacidad de refrigeración.
- **Ruta de ingeniería:** el especialista revisa evidencia sintética y recibe una recomendación explicable de seguimiento basado en condición; la decisión final sigue siendo humana.
- **Ruta alternativa/complementaria:** una guía de bombas creada expresamente para la demostración aporta actividades de ejemplo. La persona revisa su contenido, determina aplicabilidad y justifica cualquier adaptación. La guía no se presenta como estándar corporativo ni OEM real.
- **Plan del proyecto:** reúne actividades del ejemplo procedentes de una o ambas rutas; la revisión y publicación mostradas son simuladas.
- **Demanda preventiva:** frecuencia y fechas demostrativas se etiquetan como regla y datos sintéticos. No se extrapolan a una política aprobada.
- **Ejecución:** lecturas y observaciones inventadas; sin umbrales de aceptación aprobados. Una lectura no se convierte automáticamente en diagnóstico o alarma.
- **Eficacia:** el ejemplo termina «No evaluable» si no hay referencia inicial o criterio suficiente. La pantalla muestra qué evidencia falta y permite proponer una revisión, sin cambiar el plan publicado.

**Control de datos:** no se reutilizarán valores de las datos candidatos P-101 hasta reconciliar sus inconsistencias. Los datos del caso P-204 tendrán una ficha propia, todos los campos numéricos llevarán etiqueta sintética y cada regla numérica tendrá un pie que aclare que no es una política aprobada.

## 3. Recorrido de pantallas

### Pantalla 1 — Elegir el caso de demostración

**Pregunta del lector:** ¿qué caso voy a recorrer y qué significa esta experiencia?  
**Mensaje:** CMMS organiza un ciclo de mantenimiento; esta maqueta permite observar el flujo con datos ficticios.  
**Visual:** pantalla inicial sobria con una tarjeta de caso, alcance del recorrido y un indicador visible «Concepto visual · datos sintéticos · no implementado». No incluir KPIs.  
**Acción de la persona:** abrir o reiniciar el caso.  
**Respuesta y resultado:** se carga el proyecto y se ofrece el primer activo sin conexión a fuentes externas. El lector entiende que el ejemplo no es una aplicación operativa.  
**Continuidad:** ficha de activo y contexto.

### Pantalla 2 — Comprender el activo y su contexto

**Pregunta:** ¿qué equipo analizamos, dónde está y qué sabemos de él?  
**Mensaje:** una decisión de mantenimiento necesita identidad, función, contexto y procedencia de la información.  
**Visual:** identidad del activo, ruta funcional, estructura física cuando exista, servicio, datos técnicos del caso y procedencia/ausencias claramente separadas.  
**Acción:** seleccionar el activo y revisar los datos.  
**Respuesta y resultado:** el contexto seleccionado acompaña las dos rutas de análisis. Los campos ausentes permanecen como «no disponible en este ejemplo».  
**Continuidad:** analizar el modo de fallo o revisar una fuente de mantenimiento.  
**Cautela:** distinguir ubicación funcional de relación física; no inferir jerarquías ni criticidad que el caso no aporte.

### Pantalla 3 — Analizar qué puede fallar

**Pregunta:** ¿qué función debe cumplir el activo y qué ocurre si se degrada?  
**Mensaje:** AMEF ayuda a ordenar modos, efectos y consecuencias dentro del razonamiento RCM.  
**Visual:** función, fallo funcional, modo de fallo, efectos locales y operativos, evidencia sintética y datos que aporta la persona. El criterio de riesgo del proyecto queda pendiente y no se calcula un nivel. Evitar una matriz de riesgo ornamental.  
**Acción:** el especialista revisa el modo y confirma qué evidencia del ejemplo considera relevante.  
**Respuesta y resultado:** el análisis deja explícita la cadena entre función, fallo y consecuencia. No se calcula una puntuación universal.  
**Continuidad:** evaluar las preguntas de decisión RCM.

### Pantalla 4 — Entender la recomendación de mantenimiento

**Pregunta:** ¿por qué se propone esta actividad y quién toma la decisión?  
**Mensaje:** la recomendación se puede explicar paso a paso; el especialista mantiene la autoridad técnica.  
**Visual:** árbol lógico con las respuestas del ejemplo, evidencia asociada, recomendación y alternativas consideradas. La recomendación se distingue visualmente de la decisión humana.  
**Acción:** revisar la recomendación y registrar una decisión simulada o dejarla pendiente de revisión.  
**Respuesta y resultado:** actividad candidata de seguimiento de condición con motivo explícito; no se publica todavía en el plan.  
**Continuidad:** comparar con una práctica de mantenimiento de ejemplo o pasar al plan.  
**Cautela:** sin scoring acumulado, automatismo de aprobación ni valor de umbral no validado.

### Pantalla 5 — Revisar una práctica de mantenimiento

**Pregunta:** ¿hay una fuente de mantenimiento que pueda reutilizarse para este equipo?  
**Mensaje:** una práctica existente puede complementar o servir de alternativa al análisis RCM, pero la persona debe comprobar su aplicabilidad.  
**Visual:** «Guía de bombas — material sintético de demostración», versión de ejemplo, procedencia ficticia, actividad, periodicidad ilustrativa y comparación con el contexto de P-204.  
**Acción:** aceptar, adaptar o excluir la actividad dentro del proyecto, dejando un motivo de demostración.  
**Respuesta y resultado:** una candidata queda vinculada a su fuente de ejemplo; el maestro no se modifica.  
**Continuidad:** reunir la salida de esta ruta con la recomendación RCM en el plan.  
**Cautela:** no usar marcas, procedimientos, frecuencias ni fuentes OEM reales sin autorización y evidencia.

### Pantalla 6 — Revisar el Plan de Mantenimiento del Proyecto

**Pregunta:** ¿qué actividades se proponen, de dónde vienen y quién debe revisarlas?  
**Mensaje:** las rutas de ingeniería y de estándares convergen en un plan del proyecto con aplicabilidad y justificación visibles.  
**Visual:** tabla legible de actividades con origen, aplicabilidad, frecuencia/trigger de ejemplo, recursos, documentos, excepciones y estado de revisión.  
**Acción:** revisar alcance, motivo y comentarios; simular el envío a revisión.  
**Respuesta y resultado:** borrador/versión demostrativa lista para revisión; el lector ve qué cambia respecto al material de origen.  
**Continuidad:** consultar el siguiente trabajo preventivo.  
**Cautela:** no mostrar una aprobación corporativa; versión publicada simulada e inmutable para explicar el concepto.

### Pantalla 7 — Ver el siguiente trabajo previsto

**Pregunta:** ¿cuándo podría tocar el siguiente mantenimiento y qué significa esa fecha?  
**Mensaje:** una previsión no es todavía una orden de trabajo.  
**Visual:** línea temporal sencilla con «previsto», «se libera», «vence» y «orden preparada», cada hito separado; panel «por qué aparece».  
**Acción:** consultar la regla temporal sintética y abrir la explicación.  
**Respuesta y resultado:** se muestra la siguiente ocurrencia del caso; solo la condición de ejemplo acordada permite materializar una orden sintética.  
**Continuidad:** preparar el paquete de trabajo.  
**Cautela:** no generar órdenes masivas futuras ni convertir la agrupación anual pendiente en regla universal.

### Pantalla 8 — Preparar el trabajo

**Pregunta:** ¿está claro qué hay que hacer y qué falta para poder organizarlo?  
**Mensaje:** preparación significa reunir información de ejecución y explicar restricciones, no dar por hecho que todo está listo.  
**Visual:** actividad, instrucciones de ejemplo, documentos sintéticos, recursos/requisitos y lista de restricciones con estado y motivo; readiness redactado en lenguaje claro.  
**Acción:** el planificador revisa bloqueos, confirma los elementos del ejemplo o los devuelve para completar.  
**Respuesta y resultado:** preparado, preparado con avisos o bloqueado en el escenario, con causa visible.  
**Continuidad:** proponer una ventana de programación.  
**Cautela:** permisos, inventario y turnos no se gestionan ni se simulan; si se mencionan, se identifican como dependencias externas.

### Pantalla 9 — Programar el trabajo

**Pregunta:** ¿cuándo se propone ejecutar y qué cambia al reprogramar?  
**Mensaje:** la fecha programada organiza el trabajo; no cambia el vencimiento definido por el plan.  
**Visual:** calendario corto con una orden sintética, ventana/recurso de ejemplo, conflicto o disponibilidad ilustrativa y la fecha de vencimiento original resaltada por separado.  
**Acción:** asignar o proponer una ventana; justificar el cambio si procede.  
**Respuesta y resultado:** asignación de ejemplo trazable; la fecha de vencimiento permanece intacta.  
**Continuidad:** registrar la ejecución.  
**Cautela:** calendario/capacidad/roles del ejemplo no equivalen a reglas locales ni a optimización automática.

### Pantalla 10 — Registrar la ejecución y un hallazgo

**Pregunta:** ¿qué se hizo realmente y qué se observó?  
**Mensaje:** los datos reales del trabajo se distinguen de lo que estaba planificado; un hallazgo correctivo no amplía silenciosamente la preventiva.  
**Visual:** operación/instrucción, medición sintética con unidad, fecha/horas reales de ejemplo, resultado informado y panel de hallazgo opcional enlazado a una referencia correctiva separada.  
**Acción:** el ejecutor registra la lectura y describe el hallazgo; la decisión de seguimiento queda atribuida a una persona.  
**Respuesta y resultado:** feedback vinculado al trabajo; si se plantea una reparación, aparece como seguimiento separado y aún sujeto al proceso correspondiente.  
**Continuidad:** revisión de completitud y cierre técnico.  
**Cautela:** sin diagnóstico automático, umbral no aprobado ni simulación de operación de campo.

### Pantalla 11 — Revisar y cerrar técnicamente

**Pregunta:** ¿la ejecución quedó documentada de forma suficiente para cerrar técnicamente la orden?  
**Mensaje:** ejecutar, completar el trabajo y validar su cierre son pasos distintos.  
**Visual:** datos planificados frente a reales, respuestas requeridas, adjuntos/hallazgos y lista de comprobación de cierre.  
**Acción:** revisor de ejemplo acepta, devuelve o pide completar; cierre marcado como simulación.  
**Respuesta y resultado:** orden sintética cerrada técnicamente o devuelta con motivo. No hay cierre financiero.  
**Continuidad:** revisar lo aprendido frente al plan.  
**Cautela:** autoridad y obligatoriedad local de campos aún no validadas; la pantalla muestra una regla propia del caso sintético.

### Pantalla 12 — Revisar lo aprendido

**Pregunta:** ¿qué nos permite concluir esta ejecución y qué debería revisarse?  
**Mensaje:** el resultado alimenta una revisión humana; sin referencia inicial y criterio suficiente, la conclusión correcta puede ser «no evaluable».  
**Visual:** resumen del plan frente a los resultados, evidencia disponible/faltante y una propuesta de siguiente acción (mantener, investigar, proponer revisión).  
**Acción:** responsable revisa suficiencia y decide si abrir una revisión versionada.  
**Respuesta y resultado:** propuesta trazable; no se modifica el plan publicado ni se calcula un índice de eficacia inventado.  
**Continuidad:** fin del recorrido o regreso al borrador de una nueva revisión.  
**Cautela:** cualquier valor analítico se omite si carece de fuente, denominador y regla aprobada.

## 4. Ritmo y composición editorial

- Abrir con una página que diga qué se va a ver; pasar rápidamente al recorrido, sin páginas de códigos o arquitectura interna.
- Cada pantalla ocupa una página apaisada del dossier, con la maqueta como elemento principal y una explicación breve: propósito, acción/decisión, respuesta y resultado.
- Añadir entre grupos un separador breve o una línea de progreso, no una pantalla de producto adicional.
- Mantener la navegación global y la jerarquía visual comunes; el encabezado identifica la tarea y el contexto del caso.
- Presentar los dos caminos de ingeniería como rutas que convergen, sin convertir cada etapa RCM en una pantalla independiente.
- Usar las mismas referencias y nombres del caso en todas las páginas; datos y reglas sintéticas siempre visibles como tales.
- No usar tableros KPI, medidores de rendimiento, ROI, porcentajes o contadores ornamentales.
- No incluir en el dossier de Gerencia IDs de requisitos, rutas del repositorio, nombres de contratos, estados de QA o notas sobre cómo se construyó el dossier.

## 5. Validación del storyboard antes de maquetar

La secuencia se considera lista para componer cuando una lectura completa permite:

1. explicar el propósito del CMMS y distinguir dato, recomendación y decisión humana;
2. seguir las dos rutas de mantenimiento y su convergencia;
3. comprender el paso del plan al trabajo preventivo sin confundir previsión y orden;
4. distinguir preparación, programación, ejecución y cierre;
5. entender qué pasa con un hallazgo y qué se puede aprender del feedback;
6. reconocer qué es sintético, conceptual, pendiente y excluido;
7. identificar que no se muestra el CMMS productivo ni una implementación real.

La composición visual se apoyará en la jerarquía CMMS vigente (navegación → identidad de página → contexto → resumen/gate opcional → área funcional). La geometría concreta será una decisión de maqueta, no una declaración de medidas validadas en Power Apps.
