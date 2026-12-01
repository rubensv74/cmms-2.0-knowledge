# Mapa escenario-pantalla E2E-01 — CMMS 2.0

**Versión:** 0.3 · 1 de diciembre de 2026  
**Estado:** coherencia documental contrastada con el registro y P-101; renderizado de escritorio revisado. Pendientes: revisión funcional formal, adaptación responsive/impresión y capturas auténticas.  
**Propósito:** comprobar que el recorrido CMMS-E2E-01 puede explicarse con el catálogo visual existente y un único paquete sintético P-101.

## Fuentes de referencia

- [Registro de escenarios CMMS](../scenarios/SCENARIO_REGISTER_V1.md)
- [Paquete sintético P-101](../scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json)
- [Catálogo visual de pantallas](cmms-screen-set-v0.1.html)
- [Matriz de narrativa por pantalla](narrative-matrix.md)
- [Plan de capturas auténticas](capture-plan.md)
- [Secuencia visual E2E-01 · P-101](scenario-screen-sequence-e2e-01.html)

## Resultado de la revisión

Las láminas del recorrido principal se han ajustado al paquete P-101 y se han ordenado en una secuencia visual de diez pasos. El artefacto reutiliza 14 marcos del catálogo actual y añade las acciones, salidas y datos sintéticos del escenario. El paso 10 es deliberadamente un punto de revisión sin pantalla propia: la eficacia queda abierta y no se presenta como función aprobada. La secuencia sigue siendo conceptual, no sustituye capturas auténticas y no acredita un entorno de ejecución.

Este mapa separa:

- **Pantalla de la secuencia:** marco conceptual que ilustra la tarea.
- **Evidencia existente:** captura auténtica del Centro de experiencia o del Prototipo 04, pendiente de recoger según el plan.
- **Dato sintético:** valor del paquete P-101; no es un dato real ni una configuración aprobada.
- **Identificador canónico:** código que se conserva literalmente; su etiqueta visible se explica en español.

## Relación de pasos y pantallas

| Paso | Tarea del escenario | Pantalla / lámina | Qué se debe mostrar | Salida o límite |
|---|---|---|---|---|
| 1 | Situar el caso y su carácter didáctico | OPS-01 · lámina 01 | Entrada al espacio de trabajo y acceso al contexto del caso | OPS-01 es un resumen operativo; no incluye un selector de casos demostrado. No narrar una selección de P-101 como función existente. |
| 2 | Localizar el activo y revisar su contexto | AS-01 → AS-02 · lámina 02 | Identidad, servicio, ubicación, activo de reserva y referencias | El paquete define el activo P-101 y la reserva P-102; las etiquetas visibles se han alineado. |
| 3 | Revisar el análisis de fiabilidad y la recomendación | REL-01 · lámina 04, con capturas de apoyo | Función, modo de fallo FM-03, evidencia, ramas RCM y decisión humana | Combinar la lámina conceptual con capturas auténticas del Centro de experiencia y, si aporta valor, del Prototipo 04. No atribuir puntuación ni aprobación corporativa. |
| 4 | Revisar la actividad y el plan del proyecto | PMP-01 / PMP-02 · láminas 06 y 07 | Actividad basada en condición, revisión, recursos, plan de trabajo y estado de aprobación | El estado de publicación del paquete es simulado. No representar una aprobación real ni afirmar que la autoridad local está definida. |
| 5 | Entender cuándo vence y qué se prevé | PMP-T01 · lámina 07 | Diferencia entre previsión, ocurrencia, liberación y vencimiento | Ver la previsión no genera una orden. Mantener separados los campos ReleaseAt y DueAt. |
| 6 | Encontrar la orden y comprobar su origen | WO-01 → WO-02 · láminas 08 y 09 | Orden preventiva, activo, actividad, plan de origen y estados | El paquete identifica DEMO-WO-P101-2041; las pantallas muestran WO-2041 como alias visible y explican esa correspondencia. |
| 7 | Comprobar preparación y asignar una ventana | SCH-01 / SCH-T01 · lámina 10 | Recursos, ventana, restricciones y asignación | READY el 16/10 → RELEASED_TO_EXECUTION el 18/10; la asignación es independiente del estado; reprogramar no cambia DueAt ni la revisión del plan de trabajo. |
| 8 | Ejecutar el trabajo y registrar resultados | WO-03 / WO-T01 · lámina 11 | Lecturas, horas reales, respuesta y hallazgos | IN_PROGRESS → EXECUTION_COMPLETE; se muestran 4,8 mm/s y 58 °C, junto con horas y fechas del paquete, sin umbral de aceptación. PTW/LOTO sigue siendo una frontera externa. |
| 9 | Revisar y cerrar técnicamente | WO-04 · lámina 12 | Integridad de los datos, completitud, resultado y hallazgos | El cierre técnico del ejemplo está simulado y se mantiene separado del cierre financiero. |
| 10 | Dejar evidencia para una revisión posterior | REL-01 / PMP-02 · láminas 04 y 07, solo como destino conceptual | Paquete de evidencia y estado de revisión OPEN | No existe una pantalla específica de eficacia en el conjunto. No afirmar que se calcula eficacia ni que se modifica el plan publicado. |

## Láminas fuera del recorrido principal

| Lámina | Pantallas | Uso correcto |
|---|---|---|
| 03 | AS-03 / AS-04 | Contexto opcional de estructura e historial; no es un paso imprescindible del caso P-101 tal como está descrito. |
| 05 | MSL-01 / MSL-02 / MSL-03 | Ruta E2E-02 de adopción de estándares. No introducirla en E2E-01, cuyo origen es RCM. |
| 13 | INV-01 / INV-02 | Concepto futuro de inventario; fuera del alcance del recorrido y sin contrato aprobado. |

## Controles pendientes antes de ensamblar el dossier

- **Revisión visual:** inspeccionados en navegador de escritorio la portada y los pasos 4, 7 y 10. Se detectó y corrigió el pie final, cuyos enlaces quedaban apretados. La lectura en móvil/tablet y la salida impresa siguen pendientes.
- **Coherencia documental:** contrastados orden, alias, fechas, estados, vencimiento, lecturas y límites con el registro E2E-01 y el paquete sintético. La publicación y el cierre siguen simulados; la aprobación local está OPEN y la revisión de eficacia no tiene criterio aprobado.
- **Capturas auténticas:** las capturas del Centro de experiencia y del Prototipo 04 siguen pendientes. Este mapa no las sustituye; deben recogerse según el [plan de capturas](capture-plan.md).
- **Revisión de eficacia:** mantener DEMO-REVIEW-P101-001 en estado OPEN. El paquete contiene evidencia sintética para revisión humana, pero no define criterio local, cálculo de eficacia ni modificación del plan publicado.

## Siguiente punto de control

1. Revisar funcionalmente el recorrido con la persona responsable, manteniendo explícito que la aprobación del plan y la revisión de eficacia no están cerradas.
2. Comprobar la secuencia en móvil/tablet y en la salida impresa del dossier.
3. Recoger por separado las capturas auténticas del Centro de experiencia P-101 y del Prototipo 04.
4. Mantener el paso 10 como revisión humana abierta hasta acordar baseline, criterio y autoridad de eficacia.

**Criterio de salida:** un lector puede recorrer los diez pasos, distinguir el material demostrado de las pantallas objetivo y seguir el mismo caso sin cambios inexplicados de activo, orden, fecha o valor.
