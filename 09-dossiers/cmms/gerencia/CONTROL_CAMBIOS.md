# Control de cambios — Dossier visual CMMS para Gerencia

## Estado del control

- **Baseline aprobada de dossier:** ninguna.
- **Dossier previo:** rechazado por Rubén; conservar como antecedente, no distribuir, no usar como baseline y no trasladar contenido sin cotejo con la fuente funcional.
- **Nueva candidata:** cuaderno visual v0.1, preparado para revisión; no aprobado.
- **Fuente editable y PDF:** Word y PDF v0.1 generados como pareja sincronizada; las pantallas PNG se conservan en un ZIP del mismo paquete.
- **Responsable de aprobar una candidata:** Rubén.

## Reglas

1. Toda edición conserva el historial y añade una entrada; no se sobrescriben candidatas previas aprobadas.
2. Cada cambio registra motivo, fuente, efecto sobre alcance/lectura/visual, decisión y estado.
3. En una modificación estructural se compara la candidata con el storyboard, la matriz de cobertura y la candidata anterior: contenido, pantallas, narrativa, orden, fuentes, navegación, pies y maquetación.
4. Cada elemento que se conserve, revise, rediseñe, mueva o proponga retirar tendrá destino y justificación. No se borrarán requisitos del documento funcional por simplificar.
5. Las pantallas y datos sintéticos se enlazan internamente a la fuente funcional y al caso de demostración; el dossier de Gerencia no mostrará IDs ni rutas internas.
6. El Word es la fuente editable de la pareja de publicación salvo que, antes de ensamblar, se acuerde una fuente estructurada con compilación mantenida. El PDF se generará desde esa fuente y no se editará por separado.
7. La inspección visual se realizará sobre el PDF completo. Una candidata solo se marca «lista para revisión» cuando el cambio de contenido y el render han sido comprobados.
8. No se avanza a «aprobada» por entrega, nombre de archivo o revisión automática; requiere confirmación explícita de Rubén.

## Hallazgo de fuentes — 02/12/2026

La última especificación consolidada localizada es `CMMS_NEW_APPLICATION_FUNCTIONAL_SPEC_DRAFT_v0.20.md`, de 25/11/2026. Su encabezado confirma el alcance, pero define el baseline funcional como borrador. El repositorio plantea un paquete documental modular y contiene principios confirmados junto con contratos o detalles parciales y `to_validate`. No se ha encontrado una edición única que pueda declararse cerrada y aprobada. La base del dossier será la v0.20 contrastada con las fuentes canónicas vigentes; cada aspecto abierto se mantendrá como límite o estado pendiente. Los detalles Canvas de la v0.20 quedan fuera del encargo visual, según la instrucción del usuario.

## Registro inicial

| Fecha | Versión / elemento | Cambio | Motivo y fuente | Impacto | Estado |
|---|---|---|---|---|---|
| 02/12/2026 | Replanteamiento inicial | Se descarta el planteamiento y la narrativa del dossier previo; se crea una nueva línea de preparación centrada en pantallas conceptuales que cubran el alcance funcional. | Instrucción explícita de Rubén tras rechazar la candidata anterior. | El dossier anterior queda histórico y fuera de baseline. | Encargo registrado; sin candidata visual. |
| 02/12/2026 | Revisión de fuentes funcionales | Se comprueba que la última especificación consolidada localizada es v0.20, con alcance confirmado y baseline aún en borrador; el repositorio describe el handoff como paquete modular y conserva estados abiertos. | Library `/App CMMS` y fuentes canónicas de `cmms-2.0-knowledge`. | La matriz del dossier usa un conjunto de fuentes contrastado; no afirma que exista un documento único cerrado. El detalle Canvas de v0.20 queda fuera del encargo visual. | Hallazgo registrado. |
| 02/12/2026 | Matriz de cobertura funcional v0.1 | Se asignan los 26 requisitos a tareas y superficies visuales candidatas; se incorporan límites abiertos y exclusiones. La revisión independiente identifica y confirma precauciones sobre jerarquía física/funcional, fuente estándar sintética, MTBF/MTTR, eficacia y datos P-101. | v0.20 §§ 6–15; Product Truth PT-01…PT-15; Decision Register; Functional Journey; contratos y discovery vigentes. | La matriz es trazabilidad interna; no se incluirá como tabla técnica en el dossier de Gerencia. | Revisada; preparada para storyboard. |
| 02/12/2026 | Cuaderno visual v0.1 | Se crea la secuencia completa de 12 pantallas conceptuales en español, con un caso ficticio P-204, explicación de la acción/respuesta/resultado y transiciones. Se añaden portada, mapa del recorrido y cierre. Se corrige el render para que cada pantalla y su explicación permanezcan juntas. En el análisis se muestran función, fallo funcional y modo de fallo; el criterio de riesgo queda pendiente, sin puntuación inventada. | Storyboard v0.1, matriz de cobertura v0.1 y fuentes funcionales contrastadas en la fase de preparación. | Las 12 pantallas cubren el recorrido C00–C07 y se entregan como Word editable, PDF apaisado y ZIP con PNG. El PDF se inspeccionó completo: 15 páginas, 12 enlaces desde el índice y 14 marcadores. Las pantallas son ficticias, estáticas y no implementadas. | Candidata visual v0.1 lista para revisión de Rubén; sin aprobación. |
| 02/12/2026 | Matriz de cobertura v0.2 y estado del storyboard | Se añade el mapa de las tareas C00–C07 a las 12 pantallas realizadas, con sus límites y las funciones que no se simulan. Se elimina la condición obsoleta de que aún faltaba componer las pantallas. | Cuaderno visual v0.1 revisado y storyboard v0.1. | La matriz interna ahora describe el material existente y conserva separados los límites de la propuesta. El storyboard se identifica como base usada y pendiente de revisión. | Actualización documental; candidata visual aún sin aprobación. |

| 02/12/2026 | Storyboard maestro y derivación de producto v0.1 | Se prepara una historia didáctica de diez escenas con dos salidas enlazadas: explicación para Gerencia y derivación a pantallas/requisitos funcionales y técnicos. Se añade paquete canónico de datos ficticios P-204, hoja de derivación y evaluación de componentes con madurez de origen separada de ajuste CMMS. | Product Truth, Decision Register, journey funcional, registro E2E, contratos de handoff y catálogos CMMS/IAP/AssetPlan revisados en esta fase. La copia de la especificación v0.20 no se pudo releer en esta sesión; su cobertura queda pendiente de cotejo. | No sustituye el cuaderno visual v0.1 ni el dossier candidato v1.0; añade una base narrativa con trazabilidad interna. P-204 no define umbrales, frecuencias, puntuaciones ni decisiones operativas. No se declaran pantallas/componentes validados en CMMS. | Borrador de preparación; requiere revisión funcional de Rubén y cotejo completo antes de dibujar láminas. |

### Dossier para revisión de Gerencia v1.0 — 02/12/2026

- Se crea una candidata narrativa completa para que Gerencia contraste si la propuesta refleja las decisiones conceptuales trabajadas durante 2026 y determine si se continúa, se corrige o se replantea parte del modelo.
- El cuerpo integra el ciclo funcional, una cronología de reuniones con estado explícito, 12 pantallas con su acción/respuesta/resultado y preguntas de revisión, límites actuales y asuntos pendientes.
- Se incorporan como principios visibles: análisis basado en función/fallo/consecuencia/riesgo; AMEF integrado en RCM; autoridad humana; rutas RCM y fuentes de mantenimiento; plan de proyecto versionado; siguiente ocurrencia progresiva; separación entre previsión, vencimiento y orden; trabajo correctivo separado para hallazgos; ejecución, cierre técnico y revisión.
- Jerarquía configurable, intercambio de datos, agrupación, calendarios/capacidad, roles y catálogo de eficacia/indicadores se mantienen como asuntos por confirmar o definir, no como decisiones cerradas.
- Se generan Word editable, PDF apaisado y ZIP con las 12 pantallas. El PDF se inspecciona completo: 20 páginas, una página por pantalla. Las pantallas llevan caso ficticio, datos sintéticos y estado no implementado.
- El documento se etiqueta «Candidata v1.0 para revisión de Gerencia»; no se afirma aprobación del modelo funcional ni de su implantación.
- Se añade un mapa interno de fidelidad y fuentes para registrar qué criterio se muestra en cada bloque sin trasladar referencias internas a la versión gerencial.
- Siguiente gate: contraste de Gerencia, registro de observaciones, corrección acordada y revisión posterior a Navidad.

### Infografía del recorrido completo v1.0 — 02/12/2026

- Se crea una infografía A3 apaisada de una página, en PDF y PNG, para mostrar las 12 pantallas de principio a fin.
- El diagrama representa la bifurcación entre análisis RCM y revisión de una fuente de mantenimiento alternativa o complementaria, su convergencia en el plan del proyecto y la secuencia de previsión, preparación, programación, ejecución, cierre y aprendizaje.
- Se añade un retorno discontinuo hacia una posible revisión versionada, con la aclaración de que el plan publicado no cambia automáticamente.
- La infografía se incorpora como complemento visual del dossier; no sustituye las explicaciones por pantalla ni modifica el alcance funcional.
- Inspección realizada sobre el PDF de una página y el PNG exportado.

## Plantilla de entrada futura

| Fecha | Versión / elemento | Disposición (conservar/revisar/rediseñar/mover/proponer retirar) | Cambio realizado | Motivo | Fuente/evidencia | Aprobación requerida/estado | Impacto en texto, cobertura o diseño |
|---|---|---|---|---|---|---|---|
