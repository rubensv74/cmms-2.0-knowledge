# Propuesta de validación funcional para el dossier CMMS 2.0

**Versión:** 0.2 · 2 de diciembre de 2026  
**Estado:** propuesta de trabajo; pendiente de revisión y aceptación funcional.  
**Propósito:** definir qué revisar y qué evidencia reunir para que el dossier explique CMMS con precisión, sin presentar conceptos o contratos como un producto integrado.

## 1. Enfoque recomendado

El dossier de AssetPlan incluye una propuesta de piloto. En CMMS, las fuentes actuales no identifican un emplazamiento, usuarios, datos autorizados, autoridad funcional ni un alcance operativo aprobados para un piloto. Por tanto, trasladar esa recomendación literalmente sería prematuro.

La propuesta inmediata es validar el **modelo funcional y la evidencia del dossier** mediante recorridos guiados y revisiones documentales. Esta validación no equivale a una prueba de aceptación de software, despliegue o piloto en planta. Un piloto operativo podrá proponerse después de cerrar sitio, participantes, datos, autoridad, alcance y criterios de salida.

## 2. Qué se debe validar

| Frente | Alcance de revisión | Evidencia esperada | Límite |
|---|---|---|---|
| Escenarios | Prioridad y coherencia de E2E-01 a E2E-05, incluida la frontera de eficacia abierta | Registro de escenarios revisado y comentarios/resoluciones trazables | No demuestra operación de CMMS en producción |
| Modelo funcional | Límites C00–C07, handoffs, decisiones humanas y contratos | Diagramas revisados con observaciones resueltas o pendientes explícitos | No valida arquitectura técnica ni integraciones |
| Datos y fuentes | Continuidad del P-101 original, separación de la variante E2E-04 y reutilización controlada en E2E-05; separación entre fuente normalizada TouatGaz y decisiones sintéticas de E2E-02 | Trazabilidad de identificadores, procedencia, supuestos y datos sintéticos | La fuente real no valida por sí sola adopción o frecuencia |
| Artefactos actuales | Centro de experiencia, Prototipo 04 y flujo didáctico para el GC, cada uno en su versión y propósito | Capturas auténticas con metadatos y descripción de la interacción observada | No convierte los artefactos en aplicación CMMS productiva |
| Experiencia objetivo | Las 13 láminas/20 marcos, sus fichas y transiciones principales | Revisión de tareas, entradas, resultados, etiquetas y consistencia con contratos | Las láminas siguen siendo conceptos; inventario es futuro |
| Afirmaciones del dossier | Texto ejecutivo, valor, estado de madurez y límites | Cada afirmación enlazada a fuente; vacíos marcados | No autoriza cuantificar ROI, ahorros, disponibilidad o productividad |

## 3. Recorridos de validación propuestos

### V-01 — Ingeniería RCM hasta ejecución (E2E-01)

Usar el paquete sintético P-101 para revisar la continuidad del relato y las pantallas:

1. Contexto del activo y procedencia del dato.
2. Análisis AMEF–RCM y separación entre recomendación y decisión humana.
3. Traspaso al Plan de Mantenimiento del Proyecto y estado de publicación.
4. Distinción entre previsión, ReleaseAt, DueAt, MaintenanceOccurrence y orden de trabajo.
5. Preparación/programación sin modificar DueAt ni el Job Plan.
6. Ejecución, datos reales, hallazgos y cierre técnico.
7. Revisión humana posterior, dejando eficacia como abierta si faltan criterios.

**Control clave:** el caso sintético puede ilustrar una secuencia; no es una configuración corporativa aprobada ni evidencia de que todos los módulos estén integrados.

### V-02 — Fuente de mantenimiento a devolución justificada (E2E-02)

Usar la fuente normalizada de TouatGaz para comprobar que el dossier distingue:

- evidencia de origen observada (equipo, Job Plan, operaciones, recursos y herramientas);
- información que no está identificada o validada (revisión y frecuencia/intervalo);
- decisiones de destino creadas solo para la secuencia didáctica sintética;
- resultado correcto de la historia: devolución para completar evidencia, sin adopción, versión corporativa ni plan publicado.

**Control clave:** no atribuir al Job Plan TouatGaz frecuencia validada ni estado de estándar corporativo. No mezclarlo con el caso P-101.

### V-03 — Materialización temporal idempotente (E2E-03)

Usar la secuencia TIME sintética para verificar la diferencia entre ForecastOccurrence y MaintenanceOccurrence; que la liberación a ReleaseAt conserva una única ocurrencia; que un reintento devuelve los mismos registros sin duplicar la WorkOrder; y que MaintenanceDueEvent se registra en DueAt sin crear otra orden.

**Control clave:** son datos y estados sintéticos. Esta revisión documental no acredita ejecución de flows ni cubre METER/CONDITION.

### V-04 — Hallazgo y seguimiento correctivo (E2E-04)

Usar la variante narrativa de P-101 para revisar que la observación queda vinculada a la preventiva; que la decisión de seguimiento es humana y explícita; que la correctiva conserva un alcance separado; y que el cierre técnico mantiene el vínculo al hallazgo. Confirmar que el P-101 original de E2E-01 permanece sin hallazgos.

**Control clave:** el diagnóstico, la prioridad, la autorización, los estados de entrada y la autoridad local siguen abiertos. La secuencia no debe convertirse en una descripción de workflow aprobado.

### V-05 — Preparación de la revisión de eficacia (E2E-05)

Usar el paquete de revisión derivado de P-101 para comprobar que la secuencia:

- reutiliza los identificadores y datos de feedback de E2E-01 sin modificar su paquete;
- distingue ActualStartAt/ActualFinishAt, esfuerzo de mano de obra y FeedbackCapturedAt;
- etiqueta las dos lecturas como sintéticas y sin umbral gobernado;
- identifica la falta de baseline, tendencia, perfil de riesgo validado y criterios locales;
- mantiene la revisión OPEN, no afirma eficacia y no muta el plan;
- identifica la solicitud de evidencia como interacción ilustrativa, no como decisión histórica.

**Control clave:** validar la coherencia narrativa y de datos, no la eficacia de la estrategia. WM-G05/DEC-014 no sustituyen los criterios ni la autoridad locales.

### V-06 — Lectura de demo y prototipo

Recorrer las vistas indicadas en el [plan de capturas](../screens/capture-plan.md) y registrar lo que realmente puede observarse. Capturar el Centro de experiencia y el Prototipo 04 como fuentes separadas, identificando versión, etapa, acción y salida observada. Para el flujo didáctico del GC, comprobar la correspondencia de pregunta, acción, decisión, punto de control y salida con la narrativa.

**Control clave:** no usar una lámina conceptual como sustituto de una captura auténtica.

### V-07 — Revisión del conjunto objetivo

Revisar las 13 fichas de pantalla frente a escenario, arquitectura por bloques y contratos. Comprobar especialmente:

- registro del activo y referencias estables;
- RCM como árbol explicable, sin puntuación acumulada;
- revisión/publicación humana del plan;
- previsión de solo lectura y materialización de una orden según política;
- estado de la orden separado de programación y ejecución;
- feedback aceptado antes de su uso para recurrencia;
- límites del flujo correctivo, eficacia y futuro de inventario.

Registrar cada diferencia como corregida, decisión pendiente o propuesta descartada. No subir una capacidad de categoría por aparecer en la maqueta.

## 4. Fases y puntos de control

| Gate | Trabajo | Condición de salida | Situación |
|---|---|---|---|
| G0 · Preparar revisión | Confirmar participantes funcionales y alcance de la revisión | Perfiles convocados y artefactos/versión que se revisarán identificados | Perfiles y coordinación pendientes |
| G1 · Coherencia del escenario | Contrastar E2E-01 a E2E-05 con sus paquetes, secuencias y contratos | Identificadores, orden de eventos, separación de variantes, fuente real/sintética e invariantes coherentes; dudas registradas | Por ejecutar |
| G2 · Revisión funcional | Revisar arquitectura, secuencias y fichas con perfiles de ingeniería, planificación y ejecución | Observaciones incorporadas o registradas con estado y autoridad pendiente | Por ejecutar |
| G3 · Evidencia visual | Obtener capturas genuinas de demo/prototipo y revisar exportación conceptual | Capturas trazables; pies, etiquetas, legibilidad y datos sensibles comprobados | Pendiente |
| G4 · Preparar dossier | Redactar con trazabilidad de afirmaciones y revisión editorial | Cada afirmación tiene fuente/estado/límite; audiencia y decisión ejecutiva definidos; formato revisado | Bloqueado por decisiones y evidencia pendientes |

Los perfiles que deben participar se deducen de las tareas descritas (fiabilidad/ingeniería, planificación, ejecución y representantes de gestión). **No son una asignación de personas ni una matriz de autoridad aprobada.** La selección de participantes, revisores y responsables queda abierta.

## 5. Registro de revisión

Por cada observación, registrar:

| Campo | Qué anotar |
|---|---|
| ID | Identificador único de observación |
| Gate y escenario | Punto de control y E2E relacionado |
| Fuente | Documento, contrato, captura o paquete revisado, con versión |
| Pantalla/paso | ID de pantalla y paso del escenario |
| Esperado / observado | Comportamiento o contenido que se quería verificar y lo que se observó |
| Clasificación | Confirmado, discrepancia, decisión pendiente, evidencia ausente o propuesta futura |
| Impacto narrativo | Afirmación o página del dossier que afecta |
| Resolución | Cambio realizado o cuestión que permanece abierta |
| Revisor y fecha | Se completan al realizar la revisión; no se presuponen ahora |

## 6. Criterios para permitir el ensamblado

Se podrá preparar una versión ensamblada para revisión cuando:

- el alcance y las exclusiones no contradigan las fuentes funcionales;
- E2E-01 a E2E-05 estén revisados como historias documentales con sus límites;
- las imágenes de demo/prototipo sean auténticas y tengan trazabilidad, o se indique claramente que siguen pendientes;
- las 13 láminas tengan tarea, entradas, decisión/acción, respuesta, salida, madurez y límite;
- los conceptos futuros y estados abiertos estén identificados en página y pie;
- cada afirmación ejecutiva tenga una fuente y no prometa resultados no medidos;
- se hayan acordado audiencia y decisión que debe facilitar el documento.

La condición de ensamblado **no** significa aprobación funcional del producto, aceptación de una arquitectura técnica, autorización de desarrollo o aprobación de un piloto.

## 7. Decisiones que debe conservar abiertas

- Audiencia concreta y decisión ejecutiva solicitada.
- Participantes y autoridad de revisión/publicación del plan.
- Adopción por proyecto y reglas locales de programación/preparación.
- Entrada y autorización del trabajo correctivo.
- Criterio y autoridad de eficacia.
- Sitio, usuarios, datos y alcance si se decide proponer un piloto operativo.
- Baseline e indicadores si se quiere cuantificar valor.

## Fuentes

- [Registro de escenarios CMMS](../scenarios/SCENARIO_REGISTER_V1.md)
- [Caso sintético P-101](../scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json)
- [Revisión sintética con evidencia de origen TouatGaz](../scenarios/cases/E2E02_TOUATGAZ_303_SYNTHETIC_REVIEW_V1.json)
- [Variante sintética P-101 con hallazgo (E2E-04)](../scenarios/cases/E2E04_P101_SYNTHETIC_FINDING_V1.json)
- [Mapa escenario-pantalla E2E-04](../screens/scenario-screen-map-e2e-04.md)\n- [Caso y mapa de revisión E2E-05](../scenarios/cases/E2E05_P101_SYNTHETIC_EFFECTIVENESS_REVIEW_V1.json) · [mapa de pantallas](../screens/scenario-screen-map-e2e-05.md)
- [Índice de diagramas funcionales](../diagrams/README.md)
- [Fichas de las pantallas](../screens/fichas-pantalla-v0.1.md)
- [Plan de capturas auténticas](../screens/capture-plan.md)
- [Matriz de afirmaciones y evidencias](matriz-afirmaciones-y-evidencias-v0.1.md)
