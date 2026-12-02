# Revisión documental de escenarios E2E — CMMS 2.0

**Versión:** 0.1 · 2 de diciembre de 2026  
**Estado:** comprobación interna de coherencia completada; revisión funcional formal pendiente.  
**Alcance:** escenarios E2E-01 a E2E-05, paquetes sintéticos, mapas de correspondencia, secuencias HTML y contratos/decisiones que los respaldan.  
**Límite:** esta revisión compara artefactos documentales. No valida interfaces mediante un recorrido funcional con usuarios ni confirma comportamiento en runtime.

## Resultado ejecutivo

Se contrastaron los inicios, salidas, identificadores principales, cantidad de pasos, procedencia de datos y límites de afirmación entre el registro, los paquetes de caso, los mapas y las secuencias. Durante la revisión se detectó una contradicción en el resumen de E2E-05 y faltaba en su paquete la lista canónica de pasos. Ambas se corrigieron y se versionó el paquete E2E-05 como 1.1.0.

Después de esos ajustes, no se detectaron otras discrepancias en las verificaciones realizadas de IDs, cantidad de pasos y carácter sintético. Esto no equivale a aprobación funcional ni a que todas las pantallas HTML se hayan revisado visualmente.

## Observaciones detectadas y resolución

| ID | Hallazgo | Evidencia | Resolución | Estado |
|---|---|---|---|---|
| REV-E2E-01 | El resumen del registro E2E-05 describía hallazgos aceptados, evaluación acordada y propuesta de cambio, aunque el paquete y la secuencia mostraban cero hallazgos, criterios ausentes, revisión OPEN y ningún cambio del plan. | Registro de escenarios, paquete de revisión E2E-05, mapa y secuencia visual. | Se sustituyó la fila del registro por la ruta representada: feedback sintético → comprobación de evidencia → brechas → solicitud de referencias y revisión OPEN, sin cambio del plan. | Corregido; confirmar en revisión funcional. |
| REV-E2E-02 | El paquete E2E-05 no enumeraba su secuencia, aunque el mapa y el HTML ya presentaban cuatro pasos. | Caso E2E-05 v1.0.0 frente al mapa y HTML E2E-05. | Se añadió `screenSequence` con los cuatro pasos concordantes y se actualizó `fixtureVersion` a 1.1.0. | Corregido; referencias cotejadas. |

## Resultado por escenario

| Escenario | Comprobación documental realizada | Salida que debe conservarse | Límites para la revisión funcional |
|---|---|---|---|
| E2E-01 · Ingeniería a ejecución y aprendizaje | El mapa y la secuencia presentan diez pasos; WO-2041, el activo P-101 y las fechas/lecturas se vinculan al paquete sintético. | Cierre técnico del caso didáctico y revisión DEMO-REVIEW-P101-001 en OPEN. | Decisión/publicación del plan es simulada; no hay criterio local de eficacia. La inspección visual documentada del HTML es parcial. |
| E2E-02 · Revisión y devolución de fuente | Caso, mapa y HTML presentan cuatro pasos coincidentes; la evidencia TouatGaz se separa de la evaluación y el destino sintéticos. | Devolución justificada; no crear adopción ni plan publicado. | La cifra de frecuencia asociada a la fuente no se valida; MSL-G03 permanece abierto. |
| E2E-03 · Demanda temporal sin duplicados | Caso, mapa y HTML presentan cinco pasos; la secuencia distingue forecast, release, ocurrencia, orden, reintento y evento DueAt. | Una ocurrencia y una orden en el caso sintético; el evento DueAt no genera otra orden. | El paquete explica TRG-G01; no acredita ejecución de flows ni valida METER/CONDITION locales. |
| E2E-04 · Hallazgo y seguimiento correctivo | Paquete, mapa y HTML presentan cinco pasos; la variante conserva separado el hallazgo de P-101 y el vínculo a una orden correctiva. | La reparación sigue una orden correctiva separada y mantiene trazabilidad hasta el cierre técnico sintético. | No están definidos localmente intake, diagnóstico, prioridad, autorización, roles ni workflow correctivo. El P-101 base de E2E-01 no se modifica. |
| E2E-05 · Revisión de eficacia | Paquete v1.1.0, mapa y HTML presentan cuatro pasos concordantes; los datos de ejecución corresponden al caso sintético E2E-01. | Revisión OPEN; solicitud ilustrativa de evidencia adicional; plan sin cambios y sin conclusión de eficacia. | No hay baseline, tendencia, perfil de riesgo validado, umbrales, criterio ni autoridad local. La interacción no es una decisión histórica. |

## Estado de la revisión visual

La comprobación de este documento no inspeccionó el render completo de E2E-01 a E2E-05. El repositorio registra inspecciones previas parciales de E2E-01 y una revisión de escritorio de E2E-04. Antes de usar las secuencias como material final, queda pendiente revisar visualmente en escritorio las secuencias restantes, comprobar impresión y cotejar cada pantalla con su mapa. La vista móvil/tablet no forma parte del alcance de esta revisión.

## Pendiente antes de declarar la revisión funcional cerrada

1. Revisar los escenarios con representantes funcionales de Ingeniería/Fiabilidad, Planificación, Mantenimiento y Operaciones; las personas y autoridades concretas están por confirmar.
2. Confirmar la cobertura C00–C07, las decisiones humanas, las salidas y los consumidores de cada escenario.
3. Resolver o aceptar expresamente las cuestiones locales citadas en cada fila de escenario.
4. Seleccionar capturas auténticas del Centro de experiencia y del Prototipo 04, con versión, fecha, vista y comportamiento observado; no reemplazarlas por marcos conceptuales.
5. Conservar observaciones, responsables y decisiones en el [registro de revisión funcional](propuesta-validacion-funcional-v0.2.md).

**Conclusión:** el chequeo interno de coherencia documental está completado con dos correcciones aplicadas. El gate de revisión funcional continúa pendiente, al igual que la inspección visual completa de las secuencias y la obtención de capturas auténticas.
