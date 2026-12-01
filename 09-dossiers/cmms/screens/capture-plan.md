# Plan de capturas auténticas — dossier CMMS

**Estado:** pendiente de ejecutar la captura visual. Este plan indica qué evidencia recoger de los artefactos interactivos existentes. No contiene capturas ni sustituye su inspección.

## Capturas recomendadas del recorrido guiado P-101

Fuente: [AMEF–RCM Centro de experiencia v3.0](../../../06-ui-ux/html-prototypes/amef-rcm-experience-center/index.html). Seleccionar una imagen por bloque metodológico y una de inicio/cierre para explicar el hilo completo sin volcar las 28 etapas.

| ID | Estado a capturar | Qué debe demostrar | Pie recomendado |
|---|---|---|---|
| DEM-01 | Inicio y contexto P-101 | Caso, límites y propósito del recorrido | “La demo sitúa el análisis en un activo y un contexto operacional concretos.” |
| DEM-02 | Función y fallo funcional | Diferencia entre función requerida y fallo funcional | “El análisis comienza por la función y el incumplimiento, antes de proponer tareas.” |
| DEM-03 | Efecto y evaluación de riesgo | Efecto, consecuencias, criterios y explicación del riesgo | “La demo hace visible qué evidencia alimenta la evaluación; las escalas del ejemplo no son un estándar corporativo.” |
| DEM-04 | Decisión RCM | Pregunta/árbol, respuesta, evidencia y decisión resultante | “La recomendación se entiende a partir de respuestas y evidencia; la decisión de ingeniería requiere revisión.” |
| DEM-05 | Tarea, frecuencia y recursos | Cómo se transforma una decisión técnica en una propuesta ejecutable | “La tarea del ejemplo es una salida de diseño; no constituye un plan aprobado.” |
| DEM-06 | Punto de control, versión y mejora continua | Revisión, copia versionada/trazabilidad y siguiente revisión | “El recorrido explica gobierno y mejora; el caso no es una aprobación corporativa.” |

## Capturas recomendadas del Prototipo 04

Fuente: [Prototipo 04 — AMEF + RCM](../../../06-ui-ux/html-prototypes/prototype-04-amef-rcm/index.html). Las vistas se agrupan para evitar repetir el mismo concepto ya explicado por la demo.

| ID | Vista/estado | Qué debe demostrar | Pie recomendado |
|---|---|---|---|
| P04-01 | pantalla de inicio / caso P-101 | Entrada al prototipo y alcance del análisis | “Prototipo independiente para explorar la experiencia AMEF–RCM.” |
| P04-02 | Árbol AMEF ampliado | Jerarquía de función a efectos y relaciones | “Vista del modelo AMEF dentro del prototipo; datos simulados.” |
| P04-03 | Árbol RCM y evidencia | Preguntas, explicación de la recomendación y evidencia | “Interacción de análisis RCM; no implica un motor de decisión productivo.” |
| P04-04 | Aplicabilidad | Diferencia entre sugerencia, perfil, activo y decisión humana | “La aplicabilidad se presenta como recomendación revisable, con valores del prototipo.” |
| P04-05 | Revisión y trazabilidad | Completitud, etapas, copia versionada y linaje de versiones | “Exploración del gobierno de una revisión; aprobadores y copias versionadas son simulados.” |

## Capturas para las láminas conceptuales

El [catálogo de pantallas CMMS](cmms-screen-set-v0.1.html) no requiere captura del producto: es la propia representación conceptual. Mantener en cada exportación la etiqueta **CONCEPTO · NO IMPLEMENTADO** y conservar el ID de pantalla en la imagen y en el pie.

## Metadatos obligatorios por imagen

Guardar una ficha junto a cada captura con:

- ID de captura, fecha y persona que la tomó;
- artefacto fuente, versión/publicación y ruta;
- etapa, vista y escenario/estado seleccionado;
- interacción observable que la imagen respalda;
- campos o datos simulados que podrían parecer reales;
- anonimización/autorización requerida, si procede;
- pie definitivo del dossier y limitaciones de lo que puede concluirse.

## Preparación y control de calidad

1. Abrir la fuente interactiva en su forma prevista; comprobar versión y estado inicial documentados.
2. Recorrer el escenario, seleccionar la vista acordada y retirar overlays o mensajes de depuración que no deban aparecer.
3. Capturar sin editar los datos. Si se recorta o anota la imagen para el dossier, conservar también el original y registrar el cambio.
4. Comprobar legibilidad al tamaño final de página, contraste, etiquetas visibles y ausencia de información personal o confidencial.
5. Revisar que el pie no atribuya comportamiento que la captura no prueba y que la etiqueta de madurez sea visible.
6. Insertar las capturas de demo/prototipo antes de las láminas de experiencia objetivo. Mantener las familias separadas en narrativa y diseño.

**Limitación actual:** las fuentes existen en el repositorio y su documentación describe capacidades y validación, pero todavía no se ha generado ni inspeccionado aquí una colección visual de capturas genuinas.