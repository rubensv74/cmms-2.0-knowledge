# Plan de preparación — Dossier visual CMMS para Gerencia

Este plan gobierna la nueva preparación. Sigue el ciclo de versiones de AssetPlan: fijar fuente y estado, trabajar sobre una candidata identificada, registrar decisiones y cambios, mantener juntas fuente editable y exportación, e inspeccionar el documento renderizado antes de avanzar de estado.

| Fase | Trabajo | Resultado verificable | Gate |
|---|---|---|---|
| 0. Fijar la base de fuentes | La v0.20 (25/11/2026) es la última especificación consolidada localizada: declara el alcance confirmado y el baseline funcional en borrador. Contrastar con Product Truth, Decision Register, Functional Journey, contratos vigentes y documentación modular del handoff. Registrar precedencia y estados sin convertir propuestas o detalles `to_validate` en decisiones. | Ficha de fuentes y alcance de trabajo, con confirmados, pendientes y exclusiones. | No se diseña hasta completar este inventario y resolver cualquier contradicción que afecte al recorrido. |
| 1. Matriz de cobertura | Leer el conjunto de fuentes completo; desglosar capacidades y decisiones en tareas visibles; señalar qué pantalla o recorrido puede explicarlas; registrar límites, dependencias, evidencia y vacíos. Incluir exclusiones para evitar que reaparezcan. | Matriz requisito/decisión → tarea → pantalla candidata → evidencia/estado → observación. | Revisión de cobertura funcional completa antes del storyboard. |
| 2. Caso sintético | Elegir un caso principal que permita seguir el hilo desde activo hasta revisión del resultado. Definir datos, decisiones y variantes coherentes; marcar todos los datos como sintéticos y evitar mezclar paquetes o hechos de casos distintos. | Ficha de caso y conjunto de datos sintéticos reutilizable. | Validación interna contra la fuente y el recorrido. |
| 3. Guion visual | Decidir la secuencia de lectura, la pregunta que responde cada pantalla, el cambio de estado comprensible para el lector, la intervención humana y la transición a la pantalla siguiente. Cubrir las rutas alternativas sin fingir que cada etapa exige una pantalla propia. | Storyboard con título para Gerencia, tarea, mensaje clave, datos visibles, acción/decisión, respuesta y salida de cada vista. | Gate de revisión del storyboard completo antes de diseñar pantallas. |
| 4. Diseño de pantallas conceptuales | Crear maquetas visuales coherentes, legibles y explicadas. Utilizar como guía los estándares visuales vigentes del repositorio; no reproducir controles o estructuras de una plataforma como si fueran implementación. | Pantallas completas, fichas explicativas y relación con el caso sintético. | Revisión visual y funcional; confirmar que no hay huecos ni pantallas engañosas. |
| 5. Ensamblado de narrativa | Construir el relato para Gerencia desde las pantallas: qué problema funcional aborda la propuesta, qué experiencia ofrece, cómo se conectan sus partes, qué decisiones conserva la persona y qué límites tiene el alcance. No volcar matrices, contratos ni códigos internos. | Candidata de dossier con fuente editable, pantallas y exportación. | Revisión de narrativa y coherencia de alcance. |
| 6. Revisión adversarial y no regresión | Contrastar afirmaciones, visuales, datos y estados con la fuente congelada. Comparar la candidata con el storyboard/matriz y con la versión candidata anterior; justificar cada cambio, traslado, fusión u omisión. Leerla como Gerencia, no como equipo de repositorio. | Registro de cambios actualizado y lista de hallazgos resueltos o pendientes. | No avanzar con pérdidas inexplicadas, inconsistencias críticas o falsas afirmaciones. |
| 7. Publicación de candidata | Generar Word y PDF sincronizados desde una única fuente editable. Revisar todas las páginas renderizadas, títulos, captions, enlaces, secuencia, legibilidad y marcadores disponibles. | Pareja de archivos con idéntica versión y estado «Candidata para revisión». | Rubén revisa y decide si se corrige, se aprueba o se descarta. |

## Estado de ejecución — 2 de diciembre de 2026

- **Fase 0 — Base de fuentes:** completada como base de trabajo. Se determinó que v0.20 es la última especificación consolidada localizada, con alcance confirmado y baseline aún en borrador; se contrastará con las fuentes canónicas del repositorio y no se presentará como release funcional aprobado.
- **Fase 1 — Matriz de cobertura:** borrador v0.1 creado y revisado de forma independiente. Cubre los requisitos NAPP-FR-001…026 y las capacidades C00…C07, e incorpora los límites de datos, estados abiertos y exclusiones.
- **Fase 2 — Caso sintético y storyboard:** completada como propuesta v0.1. Se usa P-204 ficticia con linaje propio; no se reutilizan datos P-101.
- **Fase 3 — Pantallas conceptuales:** primera secuencia completa creada en 12 pantallas; incorporada a un cuaderno editable y a su PDF. El primer render se corrigió para mantener cada explicación en la misma página que su pantalla.
- **Revisión funcional y visual:** se contrastó el recorrido con la matriz y el storyboard. Se añadió la cadena función–fallo funcional–modo de fallo y se deja el criterio de riesgo como pendiente; no se inventa una puntuación.
- **Gate actual:** candidata visual v0.1 preparada para revisión de Rubén. La revisión del render confirmó 15 páginas, índice interno con 12 enlaces y 14 marcadores de navegación. La candidata no está aprobada.
- **Fase 4 — Narrativa y dossier completo:** pendiente; se construirá después de incorporar las observaciones sobre el recorrido.

## Reglas de versionado

- La nueva línea comienza sin baseline aprobada. El dossier anterior rechazado no ocupa la versión 0.1 de esta línea ni se usa como referencia de no regresión.
- La primera candidata nueva llevará una versión propia y quedará identificada como **candidata**, no como aprobada.
- Una nueva edición se inicia desde la última fuente editable aprobada; si no existe, desde la candidata vigente con su estado claramente registrado.
- Cambios de alcance, pantalla, narrativa, estado, ejemplo o diseño se registran antes de regenerar la pareja de publicación.
- La aprobación solo cambia el estado cuando Rubén lo confirma expresamente.
- La pantalla conceptual puede versionarse independientemente si cambia antes del dossier, pero cada edición ensamblada debe fijar la versión exacta de sus visuales.

## Revisión de lector

Antes de presentar una candidata a Gerencia, una persona que no haya participado en la preparación debe poder explicar con el propio documento:

- qué hace la aplicación propuesta;
- cómo pasa el mantenimiento de la comprensión del activo a la ejecución y al aprendizaje;
- qué decide una persona y qué organiza o muestra el sistema;
- qué partes son solo conceptuales o usan datos sintéticos;
- qué límites tiene el alcance descrito.

Si no puede hacerlo, se revisará el recorrido visual o su explicación antes de pulir la maquetación.
