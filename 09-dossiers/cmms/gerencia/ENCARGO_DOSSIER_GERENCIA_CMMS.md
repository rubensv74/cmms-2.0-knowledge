# Encargo — Dossier visual de CMMS para Gerencia

**Versión del encargo:** 1.0  
**Estado:** encargo registrado a partir de la instrucción explícita de Rubén el 2 de diciembre de 2026; la edición funcional de referencia aún debe congelarse.  
**Propósito:** iniciar una preparación nueva del dossier después de rechazar el borrador anterior.

## 1. Objetivo

Preparar un dossier que permita a Gerencia **ver y comprender qué experiencia funcional propone CMMS**, mediante un conjunto coherente de pantallas conceptuales que cubra el alcance del documento funcional.

La lectura debe permitir entender, sin recurrir a documentación técnica, cómo una persona pasa de conocer el activo a justificar el mantenimiento, gobernar el plan, generar y gestionar el trabajo, registrar su resultado y revisar lo aprendido.

El dossier no será una transcripción del documento funcional. Traducirá sus capacidades y reglas a una historia visual y a explicaciones breves de cada pantalla.

## 2. Audiencia y tono

- **Audiencia principal:** Gerencia.
- **Audiencia de apoyo:** responsables funcionales que revisen el alcance.
- **Tono:** claro, directo, profesional y comprensible para personas que no conocen la preparación interna del proyecto.
- **Idioma:** español de España para el dossier, las pantallas conceptuales, los títulos, las leyendas y los materiales de revisión.

El dossier no atribuirá patrocinio, aprobación, resultados ni decisiones a personas o áreas sin evidencia.

## 3. Estrategia de preparación

La preparación se realizará en esta secuencia:

1. Fijar la base de fuentes: la v0.20 es la última especificación consolidada localizada, pero su baseline se declara en borrador. Contrastar su alcance con Product Truth, Decision Register, journey y contratos funcionales vigentes; usar la precedencia documental del repositorio y registrar los asuntos abiertos.
2. Traducir su alcance completo a una matriz interna de cobertura, sin trasladar sus identificadores ni jerga al dossier.
3. Definir uno o más recorridos sintéticos que expliquen el ciclo de mantenimiento y sus rutas alternativas.
4. Diseñar una secuencia de pantallas que cubra esas tareas y decisiones. El número de pantallas se decidirá por la experiencia necesaria, no por el número de requisitos.
5. Revisar cada pantalla contra el requisito funcional, el caso sintético, el comportamiento que se pretende explicar y los límites de la propuesta.
6. Redactar la narrativa para Gerencia a partir del recorrido visual aprobado.
7. Ensamblar, renderizar y revisar el dossier completo antes de presentarlo como candidata.

Se aplicará de forma continua la guía B2B del proyecto, incluido su control de baseline, inventario/cambios, trazabilidad de afirmaciones, revisión editorial y comprobación de no regresión.

## 4. Alcance funcional que debe poder verse

La matriz interna tendrá que comprobar que la secuencia representa todo el alcance de la edición funcional vigente, incluyendo, cuando corresponda:

- selección del proyecto y comprensión del activo, su ubicación, contexto y datos disponibles;
- análisis de ingeniería de mantenimiento con AMEF integrado en el razonamiento RCM;
- ruta alternativa para revisar y adoptar estándares, fuentes OEM o conocimiento existente, y posible combinación de rutas;
- construcción, revisión, aprobación y publicación versionada del Plan de Mantenimiento del Proyecto;
- previsión de mantenimiento y explicación de cómo una necesidad llega a convertirse en trabajo, sin confundir previsión, vencimiento y orden;
- preparación del paquete de trabajo, comprobación de restricciones y programación;
- ejecución, registro de resultados reales y hallazgos, validación y cierre técnico;
- revisión de resultados y propuesta de cambios gobernados, sin modificar silenciosamente una versión publicada;
- decisiones que corresponden a una persona, respuesta del sistema, bloqueos y asuntos que quedan pendientes.

La secuencia deberá cubrir el alcance confirmado por las fuentes vigentes o identificar explícitamente, en la matriz interna, cualquier detalle abierto, límite o elemento que no pueda representarse y la razón. No se añadirá alcance por intuición. La copia v0.20 incluye preparación específica para Canvas; esa parte de implementación no gobierna este encargo y no aparecerá como una decisión del dossier.

## 5. Límites obligatorios

- Las pantallas son **ficticias y conceptuales**. No se construirá nada en Canvas ni en otra plataforma durante este encargo.
- Cada pantalla y el conjunto llevarán una identificación visible equivalente a: **«Concepto visual · datos sintéticos · no implementado»**.
- Los ejemplos podrán ser inventados para explicar el recorrido, pero sus datos, decisiones y resultados se marcarán como sintéticos. No se presentarán como configuración, aprobación o resultado corporativo.
- No se afirmará que el diseño está implementado, integrado, validado en producción ni conectado a sistemas reales.
- No se inventarán funcionalidades, automatismos, métricas, ahorros, disponibilidad, productividad, ROI, aprobaciones ni reglas locales.
- Se preservarán las exclusiones de la fuente funcional vigente. La edición v0.20 consultada deja fuera de esta aplicación los turnos, la bitácora, los permisos, el inventario y los costes; se volverán a cotejar con la edición congelada antes de iniciar el diseño.
- No se decidirá tecnología de implementación en este dossier. No se diseñará una vista móvil/tablet salvo que la edición funcional vigente lo exija expresamente.
- No se incluirán en el cuerpo dirigido a Gerencia códigos de bloque, IDs internos de pantalla/escenario, rutas del repositorio, nombres de contratos, estados técnicos, matrices de QA ni explicaciones sobre el proceso interno de preparación.
- No se conservará contenido del dossier rechazado por inercia. Si un elemento se reutiliza, deberá contrastarse con la fuente funcional y registrarse en el control interno.

## 6. Contenido de cada pantalla

Cada pantalla conceptual deberá dejar claro, en lenguaje de usuario:

1. **Qué tarea intenta resolver la persona.**
2. **Quién la utiliza** dentro del recorrido.
3. **Qué información ve** y qué dato del ejemplo es sintético.
4. **Qué puede hacer o decidir** la persona.
5. **Qué respuesta ofrece la experiencia** y qué permanece bajo criterio humano.
6. **Qué resultado deja** y cuál es el siguiente paso.
7. **Qué límite o condición es importante** para no interpretar la maqueta como una capacidad real aprobada.

Las fichas internas asociarán estos elementos con las cláusulas del documento funcional. Esa trazabilidad no se reproducirá como códigos en el dossier de Gerencia.

## 7. Entregables del proceso

- Matriz interna de cobertura funcional → tareas → pantallas → explicación/resultado.
- Caso y datos sintéticos coherentes, reutilizados a lo largo de las pantallas.
- Guion/storyboard del recorrido antes del diseño visual.
- Conjunto de pantallas conceptuales con su explicación individual y límites.
- Dossier de Gerencia con narrativa centrada en la experiencia que muestran las pantallas.
- Fuente editable y PDF de la misma edición, una vez se confirme el formato editorial.
- Registro de cambios, fuentes y evidencias para cada candidata.

Los entregables de control y trazabilidad son para preparación interna; no se anexarán automáticamente al dossier de Gerencia.

## 8. Criterio de aceptación

Una candidata estará preparada para revisión de Gerencia solo si:

- representa, o explica por qué no representa, cada parte del alcance funcional vigente;
- el recorrido se entiende de principio a fin y las rutas alternativas convergen de forma coherente;
- cada pantalla tiene propósito, acciones, decisión humana, resultado y continuidad comprensibles;
- las pantallas muestran una experiencia concreta, no cajas vacías ni listas abstractas de requisitos;
- datos sintéticos, conceptos y límites están señalados con claridad;
- no contiene referencias internas que obliguen al lector a conocer el repositorio;
- no presenta como real lo que solo es una propuesta;
- narrativa, pantallas y fuente funcional no se contradicen;
- el Word y el PDF corresponden a la misma versión y el PDF renderizado se ha inspeccionado completo;
- los cambios respecto a una candidata anterior están registrados y no hay pérdidas sin destino o justificación.

## 9. Estado y siguiente paso

Este encargo no autoriza a saltar directamente al diseño de pantallas. La revisión de fuentes ya identificó que la v0.20 es la última especificación consolidada localizada, no una baseline aprobada; el paquete canónico del repositorio es modular y contiene aspectos aún abiertos. La siguiente etapa es registrar esa base de fuentes y producir la matriz de cobertura, diferenciando lo confirmado de lo pendiente. El storyboard será el siguiente gate antes de la composición visual.
