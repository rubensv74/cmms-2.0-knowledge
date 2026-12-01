# Mapa escenario-pantalla E2E-02 — revisión de fuente antes de adoptar

**Versión:** 1.0 · 1 de diciembre de 2026  
**Estado:** secuencia conceptual preparada; basada en evidencia real normalizada y un destino didáctico sintético. Revisión funcional formal pendiente.  
**Propósito:** mostrar el control que evita transferir al plan de un proyecto una actividad con un dato de frecuencia todavía no extraído y validado.

## Fuentes de referencia

- [Registro de escenarios CMMS](../scenarios/SCENARIO_REGISTER_V1.md)
- [Caso de revisión sintético E2E-02](../scenarios/cases/E2E02_TOUATGAZ_303_SYNTHETIC_REVIEW_V1.json)
- [Secuencia visual E2E-02](scenario-screen-sequence-e2e-02.html)
- [Normalización MSL-G01 de fuentes TouatGaz](../../../02-functional/process-model/maintenance-standards-source-normalization-2026-10-08.md)
- [Contrato base MSL-G02](../../../02-functional/process-model/maintenance-standards-core-contract-v0.1.md)
- [Modelo funcional de biblioteca de estándares](../../../02-functional/process-model/maintenance-standards-library.md)
- [Catálogo visual CMMS](cmms-screen-set-v0.1.html)

## Hechos comprobados

- MSL-G01 está en PASS_WITH_RECORDED_AMBIGUITIES y documenta fuentes reales de las unidades 103, 300, 303 y 404/406.
- Para Unit 303 se normalizó el Job Plan 303-KJ-003A-MO-6, con el título *Compressor Functional Verification*, operaciones ordenadas, recursos, herramientas y duración planificada total de 24 h.
- Los libros PM contienen campos de frecuencia/intervalo. La cifra exacta de algunos libros .xls binarios no se debe adivinar y la auditoría la deja pendiente de extracción fiable.
- MSL-G02 define el límite lógico estándar/actividad/Job Plan y el principio de copia gobernada al proyecto.
- MSL-G03 (adopción por proyecto) sigue como trabajo posterior. No hay evidencia en el repositorio de una versión corporativa publicada para esta fuente ni de una adopción real.

## Recorrido visual

| Paso | Pantalla | Acción | Salida | Naturaleza |
|---|---|---|---|---|
| 1 | MSL-01 | Localizar el registro de origen por equipo, unidad y documento | Candidata identificada; no se llama estándar corporativo publicado | Pantalla conceptual; datos de fuente normalizados |
| 2 | MSL-02 / MSL-03 | Revisar procedencia, operaciones, recursos, herramientas y duración | Contenido técnico trazable; frecuencia queda sin validar | Hechos según auditoría MSL-G01 |
| 3 | PMP-02 | Evaluar la posible aplicación al proyecto | Se detecta la carencia de frecuencia/intervalo y de versión gobernada | Contexto de destino y revisión sintéticos |
| 4 | PMP-02 · resultado | Devolver la candidata con motivo | No se crea adopción, actividad de proyecto ni plan publicado | Decisión didáctica; interacción propuesta |

La secuencia termina con una devolución justificada. No representa el camino exitoso de adopción porque faltan la extracción/validación del dato fuente y el cierre de MSL-G03. El uso del Job Plan de origen no autoriza a interpretar el sufijo MO-6 ni a inferir su frecuencia.

## Lectura del usuario

La persona compara una fuente identificable con el contexto de destino. Comprueba qué contenido puede reutilizarse y qué dato impide planificarlo con seguridad. Devuelve la candidata con una razón concreta y trazable; el plan del proyecto no cambia.

## Límites de afirmación

- La secuencia HTML es un prototipo documental, no una captura ni una implementación funcional.
- Los registros del proyecto de destino, la interacción y la decisión de devolución son sintéticos.
- No se ha aprobado localmente la aplicabilidad del estándar ni se ha publicado una versión corporativa.
- No se fija la frecuencia, el calendario ni una política de disparo.
- Las pantallas no acreditan que MSL-G03 o el workflow de devolución estén implementados.

## Siguiente control

Para diseñar el camino exitoso de adopción se necesita completar la extracción fiable de frecuencia, registrar una versión de estándar gobernada y cerrar las reglas de snapshot, overrides, versionado y revisión del plan en MSL-G03. Después se podrá crear un caso de proyecto que termine en una adopción aprobada sin simular el gate pendiente.
