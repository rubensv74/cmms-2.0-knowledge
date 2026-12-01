# Mapa escenario-pantalla E2E-01 — CMMS 2.0

**Versión:** 0.1 · 1 de diciembre de 2026  
**Estado:** revisión de coherencia documental; pendiente de corregir las discrepancias de datos señaladas abajo.  
**Propósito:** comprobar que el recorrido CMMS-E2E-01 puede explicarse con el catálogo visual existente y un único paquete sintético P-101.

## Fuentes de referencia

- [Registro de escenarios CMMS](../scenarios/SCENARIO_REGISTER_V1.md)
- [Paquete sintético P-101](../scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json)
- [Catálogo visual de pantallas](cmms-screen-set-v0.1.html)
- [Matriz de narrativa por pantalla](narrative-matrix.md)
- [Plan de capturas auténticas](capture-plan.md)

## Resultado de la revisión

Las 13 láminas cubren los bloques principales del recorrido, pero el catálogo todavía **no está listo para convertirse directamente en una secuencia visual coherente de E2E-01**. La causa principal es que las pantallas usan ejemplos e identificadores que no coinciden de forma demostrable con el paquete sintético P-101. Además, el paso de revisión de eficacia no tiene una vista propia y debe seguir presentándose como revisión pendiente, no como una función ya aprobada.

Este mapa separa:

- **Pantalla de la secuencia:** marco conceptual que ilustra la tarea.
- **Evidencia existente:** captura auténtica del Centro de experiencia o del Prototipo 04, pendiente de recoger según el plan.
- **Dato sintético:** valor del paquete P-101; no es un dato real ni una configuración aprobada.
- **Identificador canónico:** código que se conserva literalmente; su etiqueta visible se explica en español.

## Relación de pasos y pantallas

| Paso | Tarea del escenario | Pantalla / lámina | Qué se debe mostrar | Salida o límite |
|---|---|---|---|---|
| 1 | Situar el caso y su carácter didáctico | OPS-01 · lámina 01 | Entrada al espacio de trabajo y acceso al contexto del caso | OPS-01 es un resumen operativo; no incluye un selector de casos demostrado. No narrar una selección de P-101 como función existente. |
| 2 | Localizar el activo y revisar su contexto | AS-01 → AS-02 · lámina 02 | Identidad, servicio, ubicación, activo de reserva y referencias | El paquete define el activo P-101 y la reserva P-102. Los marcos actuales muestran etiquetas de activo distintas; deben alinearse. |
| 3 | Revisar el análisis de fiabilidad y la recomendación | REL-01 · lámina 04, con capturas de apoyo | Función, modo de fallo FM-03, evidencia, ramas RCM y decisión humana | Combinar la lámina conceptual con capturas auténticas del Centro de experiencia y, si aporta valor, del Prototipo 04. No atribuir puntuación ni aprobación corporativa. |
| 4 | Revisar la actividad y el plan del proyecto | PMP-01 / PMP-02 · láminas 06 y 07 | Actividad basada en condición, revisión, recursos, plan de trabajo y estado de aprobación | El estado de publicación del paquete es simulado. No representar una aprobación real ni afirmar que la autoridad local está definida. |
| 5 | Entender cuándo vence y qué se prevé | PMP-T01 · lámina 07 | Diferencia entre previsión, ocurrencia, liberación y vencimiento | Ver la previsión no genera una orden. Mantener separados los campos ReleaseAt y DueAt. |
| 6 | Encontrar la orden y comprobar su origen | WO-01 → WO-02 · láminas 08 y 09 | Orden preventiva, activo, actividad, plan de origen y estados | El paquete identifica una orden sintética completa. La etiqueta breve de pantalla WO-2041 debe vincularse explícitamente con DEMO-WO-P101-2041. |
| 7 | Comprobar preparación y asignar una ventana | SCH-01 / SCH-T01 · lámina 10 | Recursos, ventana, restricciones y asignación | La asignación de programación es independiente del estado de la orden; reprogramar no cambia DueAt ni la revisión del plan de trabajo. |
| 8 | Ejecutar el trabajo y registrar resultados | WO-03 / WO-T01 · lámina 11 | Lecturas, horas reales, respuesta y hallazgos | Usar los valores sintéticos del paquete; no inventar umbrales de aceptación. PTW/LOTO sigue siendo una frontera externa. |
| 9 | Revisar y cerrar técnicamente | WO-04 · lámina 12 | Integridad de los datos, completitud, resultado y hallazgos | El cierre técnico del ejemplo está simulado y se mantiene separado del cierre financiero. |
| 10 | Dejar evidencia para una revisión posterior | REL-01 / PMP-02 · láminas 04 y 07, solo como destino conceptual | Paquete de evidencia y estado de revisión OPEN | No existe una pantalla específica de eficacia en el conjunto. No afirmar que se calcula eficacia ni que se modifica el plan publicado. |

## Láminas fuera del recorrido principal

| Lámina | Pantallas | Uso correcto |
|---|---|---|
| 03 | AS-03 / AS-04 | Contexto opcional de estructura e historial; no es un paso imprescindible del caso P-101 tal como está descrito. |
| 05 | MSL-01 / MSL-02 / MSL-03 | Ruta E2E-02 de adopción de estándares. No introducirla en E2E-01, cuyo origen es RCM. |
| 13 | INV-01 / INV-02 | Concepto futuro de inventario; fuera del alcance del recorrido y sin contrato aprobado. |

## Discrepancias que hay que resolver antes de preparar las imágenes finales

1. **Proyecto frente a activo:** el paquete sintético indica que el proyecto es «Unidad de demostración A» y el activo es P-101. El catálogo utiliza «Proyecto P-101», además de etiquetas P-101-P-201 y P-101-P-202. Así, P-101 puede leerse como proyecto o como activo. Adoptar el paquete como fuente del caso: proyecto «Unidad de demostración A», activo P-101 y activo de reserva P-102; después, ajustar los marcos que estén dentro de esta secuencia.
2. **Identificadores de órdenes:** el catálogo utiliza WO-2041, WO-2048 y WO-2050 en algunos marcos. El paquete E2E-01 contiene la orden DEMO-WO-P101-2041. Para las pantallas de este recorrido, conservar WO-2041 solo como alias visible y documentar su correspondencia con el identificador sintético completo. No asociar las otras órdenes al caso P-101 sin incorporarlas al paquete o marcarlas como contexto ilustrativo ajeno al recorrido.
3. **Datos del activo y lecturas:** revisar que servicio, reserva, actividad, puntos de medición, unidades, fechas y valores de ejecución visibles coincidan con el paquete. No completar huecos con cifras nuevas.
4. **Revisión de eficacia:** mantener el resultado como evidencia pendiente de revisión humana. Si se quiere una pantalla futura específica, tratarla como una ampliación propuesta, con su propia marca de madurez y sin atribuirle reglas locales todavía.
5. **Capturas auténticas:** las capturas del Centro de experiencia y del Prototipo 04 no están reunidas en el dossier. Este mapa no las sustituye; se deben recoger y etiquetar conforme al [plan de capturas](capture-plan.md).

## Orden recomendado para cerrar el mapa

1. Normalizar proyecto, activo y alias de orden frente al paquete P-101.
2. Revisar las láminas 01, 02, 07–12 que forman la secuencia principal y corregir los marcos con datos incompatibles.
3. Confirmar que el paso 10 se limita a preparar evidencia para revisión, sin mostrar una decisión de eficacia no definida.
4. Asociar a cada paso las capturas auténticas disponibles y conservar la marca «concepto» en los marcos propuestos.
5. Actualizar la matriz narrativa y el plan de capturas solo después de cerrar esas correspondencias.

**Criterio de salida:** un lector puede recorrer los diez pasos, distinguir el material demostrado de las pantallas objetivo y seguir el mismo caso sin cambios inexplicados de activo, orden, fecha o valor.
