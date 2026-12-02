# Guion editorial del dossier CMMS 2.0

**Versión:** 0.2 · 2 de diciembre de 2026  
**Estado:** storyboard provisional para preparar la narrativa; audiencia y decisión formal pendientes.  
**Hipótesis de lectura:** Dirección y representantes funcionales. No es un dossier de venta externa ni una especificación técnica para IT.

## Qué debe resolver antes de redactar el cuerpo final

La documentación actual permite explicar alcance, modelo funcional, escenarios, fuentes de evidencia, pantallas y límites. No permite fijar todavía qué decisión debe tomar el destinatario. Por eso este guion organiza la historia y deja ese punto marcado como abierto.

**Decisión candidata para contrastar, no aprobada:** acordar el alcance funcional que se someterá a revisión y los siguientes puntos de validación del dossier. No presentarla como solicitud de autorización de desarrollo, presupuesto, tecnología o despliegue.

## Hilo narrativo

> CMMS 2.0 se plantea como una capacidad funcional para conectar contexto del activo, ingeniería de mantenimiento, plan de mantenimiento del proyecto y gestión del trabajo. El dossier debe mostrar qué parte está respaldada por una demo o un prototipo, qué parte está definida en contratos y qué parte sigue siendo propuesta o cuestión abierta.

Esta formulación es un hilo de trabajo, no una afirmación de que exista un CMMS integrado en producción.

## Storyboard del cuerpo principal

| Orden | Sección y pregunta del lector | Mensaje clave | Evidencia o visual | Estado y control editorial |
|---:|---|---|---|---|
| 1 | **Portada — ¿qué estoy leyendo?** | Dossier funcional de CMMS 2.0 y el alcance que explica. | Título sobrio; mapa de bloques pequeño si se conserva legible. | Propuesta editorial. No añadir patrocinador, logotipo o autoría corporativa sin autorización. |
| 2 | **Propósito — ¿qué se espera de mí?** | Explicar la propuesta y aclarar el punto de decisión una vez acordado. | Recuadro con propósito, audiencia y decisión solicitada. | Audiencia y decisión están abiertas; no simular aprobación ni patrocinio. |
| 3 | **Contexto — ¿qué necesidad se quiere abordar?** | El dossier parte de la necesidad funcional documentada, sin atribuir impactos cuantitativos no medidos. | Evidencia de reuniones, proceso actual o problemas observados, cuando se recopile. | Falta asociar fuentes verificables a la necesidad. No completar con supuestos de ahorro o criticidad. |
| 4 | **Alcance — ¿qué cubre esta primera propuesta?** | El baseline del dossier recorre C00–C07: activo, ingeniería, plan del proyecto, demanda, preparación, ejecución y retorno. | Arquitectura funcional por bloques y tabla breve de incluido/excluido. | Modelo documental; validar límites con representantes funcionales. No presentarlo como cobertura completa de un EAM/CMMS empresarial. |
| 5 | **Recorrido — ¿cómo se conectan las capacidades?** | P-101 permite seguir un recorrido sintético de ingeniería a ejecución (E2E-01); E2E-02 muestra la devolución de una fuente incompleta, E2E-03 la demanda temporal idempotente, E2E-04 una variante correctiva con límites abiertos y E2E-05 la preparación de una revisión humana de eficacia sin conclusión por falta de baseline y criterio local. | E2E-01 como recorrido base en diez pasos, acompañado por los mapas y las secuencias E2E-02 a E2E-05 como rutas de revisión y ramas relacionadas. | Caso sintético; las publicaciones/aprobaciones del ejemplo no son reales. Mantener el paso de eficacia como abierto. |
| 6 | **Qué existe — ¿qué se puede ver hoy?** | El Centro de experiencia aporta una demo didáctica; Prototipo 04 explora la interacción AMEF–RCM. Son artefactos independientes. | Selección breve de capturas auténticas de ambos artefactos y del flujo para el GC. | Las capturas siguen pendientes. Hasta tenerlas, usar referencias documentales y no sustituirlas por mockups. |
| 7 | **Experiencia objetivo — ¿qué podría ver el usuario?** | Las 13 láminas y 20 marcos muestran una propuesta coherente, conectada al recorrido y a las tareas. | Catálogo de pantallas y fichas narrativas; marcar conceptos y futuros. | Conceptual, no implementado. Existe inspección de escritorio parcial de portada y pasos 4, 7 y 10; responsive/impresión pendientes. |
| 8 | **Gobierno y límites — ¿qué decisiones siguen abiertas?** | El sistema puede organizar, calcular y recomendar; las decisiones de ingeniería, aplicabilidad, aprobación y seguimiento conservan autoridad humana. | Secuencias funcionales y tabla de dependencias/decisiones. | Roles y autoridades locales, adopción MSL, calendario/preparación, intake correctivo y eficacia requieren revisión. |
| 9 | **Valor y validación — ¿cómo sabremos si aporta valor?** | Cada beneficio esperado debe asociarse a una capacidad y a un criterio de validación observable. | Tabla capacidad → beneficio esperado → indicador/evidencia que haría falta. | No hay base actual para ROI ni cifras de ahorro; los indicadores y baseline deben acordarse antes de cuantificar. |
| 10 | **Cierre — ¿qué paso sigue?** | El siguiente paso debe ser concreto y proporcional al estado de la evidencia: revisión funcional, cierre de decisiones y validación posterior. | Lista ordenada de gates con responsable por asignar y evidencia de salida. | No fijar calendario ni compromiso de implementación sin autorización y datos. |

## Anexos

| Anexo | Contenido | Fuente de trabajo |
|---|---|---|
| A · Bloques y funcionalidades | Responsabilidad, entradas, decisiones humanas, salidas, madurez y fuente. | [Arquitectura funcional por bloques](../diagrams/arquitectura-funcional-cmms-v0.1.md) y registro C00–C07. |
| B · Diagramas de proceso | Ingeniería → plan; plan → ejecución; hallazgo → seguimiento; actuals → revisión de eficacia. | [Índice de diagramas funcionales](../diagrams/README.md). |
| C · Pantallas | Demo, prototipo, flujo didáctico para el GC y experiencia objetivo en secciones diferenciadas; cada lámina se explica con una ficha de tarea, entradas, revisión, resultado y evidencia. | [Índice y límites del catálogo](../screens/README.md), [matriz narrativa](../screens/narrative-matrix.md), [fichas de las 13 láminas](../screens/fichas-pantalla-v0.1.md) y [plan de capturas](../screens/capture-plan.md). |
| D · Afirmaciones y evidencias | Fuente, madurez, alcance de lo que respalda y evidencia/decisión pendiente. | [Matriz de afirmaciones y evidencias](../evidence/matriz-afirmaciones-y-evidencias-v0.2.md). |
| E · Decisiones y glosario | Términos, roles/autoridades pendientes, límites y decisiones por cerrar. | Registro de escenarios, contratos y decisiones del proyecto. |

## Borrador narrativo

El [borrador narrativo del dossier CMMS 2.0](dossier-cmms-2.0-borrador-v0.3.md) convierte este guion en un primer texto continuo. Conserva abiertas la audiencia y la decisión ejecutiva, e identifica las afirmaciones que requieren evidencia adicional.

## Secuencia de trabajo para pasar del storyboard al dossier

1. Confirmar destinatarios y decisión esperada.
2. Revisar funcionalmente alcance, mapa y secuencias; no asumir que el storyboard equivale a aprobación.
3. Reunir capturas auténticas con metadatos de fuente, versión, fecha, vista y comportamiento observado.
4. Vincular cada afirmación del cuerpo a una fila de la matriz de evidencia.
5. Completar la sección de necesidad con fuentes internas comprobables y definir qué valor puede validarse.
6. Redactar el cuerpo principal y anexos; conservar la diferencia entre demo, prototipo, planificado, futuro y abierto.
7. Seguir la [propuesta de validación funcional](../evidence/propuesta-validacion-funcional-v0.2.md) antes de ensamblar; separar revisión documental de un eventual piloto operativo.
8. Renderizar y revisar Word/PDF finales, enlaces y legibilidad antes de distribuir.

**Condición para cerrar el storyboard:** la audiencia y la decisión están definidas, las fuentes de necesidad y valor están identificadas, y cada visual tiene propósito, fuente, estado y límite. Hasta entonces, este archivo guía la preparación; no es la narrativa final.
