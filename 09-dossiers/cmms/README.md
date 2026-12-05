# Dossier CMMS 2.0 — espacio de preparación

> **Estado vigente — 2 de diciembre de 2026.** El dossier narrativo previo fue rechazado y no es baseline. La preparación nueva se ha reservado en [`gerencia/`](gerencia/README.md) y parte del documento funcional hacia un recorrido de pantallas conceptuales con datos sintéticos. No se desarrollará en Canvas. El material que sigue describe trabajo previo y solo podrá reutilizarse tras cotejarlo con la fuente funcional; sus pantallas no están aprobadas como dossier para Gerencia.


**Estado anterior (superado):** el borrador narrativo y el enfoque visual de esta etapa fueron rechazados; se conservan como material histórico, no como baseline.  
**Uso:** reunir evidencia y materiales visuales antes de construir la narrativa.  
**Audiencia:** dirección y representantes funcionales por confirmar; decisión esperada del dossier pendiente de concretar.

## Criterio editorial

Para el método repetible, consultar [Método de escenarios de extremo a extremo y secuencias de pantallas](../../00-governance/SCENARIO_TO_SCREENBOOK_METHOD_V1.md). Las aplicaciones iniciales están documentadas en el [registro de escenarios CMMS](scenarios/SCENARIO_REGISTER_V1.md): E2E-01 usa el [paquete sintético P-101](scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json), y E2E-02 dispone de un [paquete de revisión de fuente](scenarios/cases/E2E02_TOUATGAZ_303_SYNTHETIC_REVIEW_V1.json) que separa evidencia TouatGaz normalizada de decisiones sintéticas. Sus [secuencias visuales](screens/README.md) guían el catálogo; E2E-03 ilustra la demanda temporal idempotente y queda conectado a su [caso sintético](scenarios/cases/E2E03_TIME_SYNTHETIC_CASE_PACK_V1.json). E2E-04 se apoya en una variante P-101 con hallazgo sintético, disponible en su [paquete de caso](scenarios/cases/E2E04_P101_SYNTHETIC_FINDING_V1.json); E2E-05 prepara una revisión de eficacia con el [paquete sintético de evidencia](scenarios/cases/E2E05_P101_SYNTHETIC_EFFECTIVENESS_REVIEW_V1.json). No sustituyen contratos ni decisiones de CMMS.

Tomar como referencia el dossier de AssetPlan: un cuerpo principal que explique el caso y la decisión, seguido de anexos que permitan revisar bloques funcionales, diagramas y pantallas. Adaptar su profundidad a CMMS y evitar ampliar el alcance por acumulación de ideas.

No mezclar en una misma categoría:

- **Demo funcional existente:** capacidad que se puede recorrer en el entorno y versión identificados. Adjuntar captura o registro actual.
- **Prototipo:** HTML, wireframe, PaYaml o diseño que no se haya comprobado en el entorno de ejecución correspondiente.
- **Planificado:** capacidad recogida en un contrato o decisión funcional, todavía no implementada o validada.
- **Concepto futuro:** mejora propuesta, con su valor, dependencia y criterio de validación.
- **Pendiente/abierto:** pregunta que requiere decisión, fuente o evidencia.

La existencia de un documento, mockup o prototipo no acredita por sí sola el comportamiento de una demo. Para cada afirmación de madurez, identificar el artefacto revisado, su versión, fecha y evidencia. No fijar ni sugerir plataforma de implementación sin una decisión confirmada.

## Nueva base narrativa — storyboard maestro v0.1

Se ha preparado una candidata de diez escenas que enlaza el relato para Gerencia con la derivación de pantallas y requisitos de producto. Incluye una hoja de derivación interna y un paquete único de datos ficticios P-204. Los archivos están en revisión en la rama `docs/cmms-master-storyboard-v0-1`; no sustituyen el cuaderno visual v0.1 ni el dossier candidato v1.0, y no deben tratarse como aprobados:

- [Storyboard maestro](narrative/storyboard-maestro-v0.1.md)
- [Derivación a pantallas y producto](narrative/derivacion-storyboard-a-producto-v0.1.md)
- [Caso didáctico sintético P-204](scenarios/cases/CMMS_DIDACTIC_P204_V0.1.json)

La especificación v0.20 citada en documentación previa no pudo releerse en esta sesión; la cobertura requisito a escena queda pendiente de verificación contra esa fuente.

## Paquete de contenidos

El [guion editorial provisional](narrative/storyboard-v0.2.md) organiza la historia para los recorridos E2E-01 a E2E-05 y deja pendientes la audiencia y la decisión formal. Ya está redactado el [borrador narrativo del dossier CMMS 2.0](narrative/dossier-cmms-2.0-borrador-v0.3.md), aún sujeto a revisión funcional y editorial.

### Cuerpo principal

1. **Decisión que debe facilitar el dossier CMMS:** qué se solicita, qué no se solicita y qué salida debe producir la revisión.
2. **Necesidad y oportunidad:** problema funcional, usuarios afectados y evidencia disponible; no atribuir ahorros o resultados sin datos.
3. **Propuesta de CMMS 2.0:** capacidad objetivo, alcance inicial, exclusiones y relación con las herramientas actuales.
4. **Recorrido de extremo a extremo:** desde el contexto del activo y la necesidad hasta la decisión, el trabajo, la ejecución y el aprendizaje.
5. **Arquitectura funcional por bloques:** responsabilidad, entradas, decisiones humanas, salidas y relación entre bloques.
6. **Caso representativo:** un ejemplo que recorra las decisiones principales sin presentar reglas locales pendientes como aprobadas.
7. **Valor esperado, dependencias y riesgos:** cada beneficio ligado a una capacidad y a la evidencia o validación que lo demostraría.
8. **Estado y próximos puntos de control:** distinguir lo existente, lo contratado, lo planificado, lo futuro y lo abierto.

### Anexos

- **A. Bloques y funcionalidades:** catálogo compacto con capacidad, usuario, entradas, salida, madurez y fuente.
- **B. Diagramas:** contexto y límites del sistema; arquitectura funcional; secuencias de los recorridos decisivos.
- **C. Pantallas:** fichas visuales de la demo existente y del prototipo; sección separada para conceptos futuros.
- **D. Evidencia y trazabilidad:** afirmación → fuente/captura → estado → pantalla/capacidad → validación pendiente. La [matriz de afirmaciones y evidencias](evidence/matriz-afirmaciones-y-evidencias-v0.2.md) fija qué puede sostenerse y con qué límite. La [propuesta de validación funcional](evidence/propuesta-validacion-funcional-v0.2.md) define recorridos y gates documentales antes del ensamblado. La [revisión documental de escenarios E2E](evidence/revision-documental-escenarios-v0.1.md) registra el cotejo interno y sus límites; no sustituye la revisión funcional formal.
- **E. Decisiones abiertas, glosario y referencias.**

Mantener la arquitectura funcional separada de cualquier decisión de implementación. Incorporar arquitectura técnica solo si la audiencia debe decidirla y existe una propuesta respaldada.

## Diagramas funcionales preparados

Se han creado cinco diagramas funcionales —un mapa de bloques y cuatro secuencias— en el [índice de diagramas funcionales](diagrams/README.md). Se etiquetan como modelos funcionales: no describen una arquitectura técnica aprobada ni acreditan integraciones desplegadas.

La secuencia prevista de hallazgo correctivo y la revisión de eficacia se han separado en dos diagramas. Sus contratos tienen distinta madurez: el enlace del hallazgo es parcial y abierto; el criterio y la autoridad locales de eficacia siguen pendientes. Mantenerlos separados evita narrar como cerrado un proceso que aún no está definido.

El mapa de escenarios y la secuencia visual E2E-01 son material documental sintético. La secuencia reutiliza marcos conceptuales del catálogo. Se inspeccionó en navegador de escritorio la portada y los pasos 4, 7 y 10, y se corrigió el pie final; siguen pendientes la revisión funcional formal, la comprobación responsive/impresión y las capturas auténticas de la demo y del prototipo.

## Inventario de pantallas y recorridos

### Demo funcional, prototipo y flujo didáctico para el GC

La catalogación está en [índice de fuentes y cobertura](screens/README.md), complementada por las [fichas de pantalla](screens/fichas-pantalla-v0.1.md), los mapas y secuencias visuales E2E-01 a E2E-05 y el [plan de capturas](screens/capture-plan.md):

- **Demo funcional/pedagógica:** Centro de experiencia P-101, 28 etapas. La validación del propio repositorio la considera apta para demostración pedagógica; sus decisiones y valores de ejemplo no son instrucciones ni configuración corporativa aprobada.
- **Prototipo de detalle:** Prototipo 04 AMEF–RCM, con siete familias de vistas descritas en su inventario y cierre P04.6 documentado. Usa datos/reglas simulados.
- **Flujo didáctico para el GC:** recorrido P-101 con cinco bloques y 28 etapas, pregunta, acción, decisión, punto de control y salida.

Son artefactos distintos. El estado del Laboratorio funcional CMMS no acredita un entorno de ejecución completo y sus contratos no se usarán como capturas. Esta separación se mantiene en la narrativa y en cualquier pie de imagen.

El dossier de Dirección del 30/11 contiene contratos candidatos APP-01–APP-11. Evaluarlos como fuente de requisitos y posibles vistas, pero no asumir que son pantallas existentes ni que las once deben aparecer en el dossier.

### Conceptos futuros acotados

Las cuatro áreas de futuro ya se representan dentro de las 13 láminas del catálogo de pantallas y se vinculan a la narrativa; requieren revisión de alcance antes de tratarlas como propuesta comprometida:

- **FUT-01 · Plan de Mantenimiento del Proyecto:** consolida fuentes, aplicabilidad, excepciones, revisión humana y publicación versionada.
- **FUT-02 · Demanda y siguiente trabajo:** presenta el siguiente vencimiento y distingue previsión, ocurrencia, due y WO materializada.
- **FUT-03 · Paquete de ejecución:** reúne WO, actividad, plan de trabajo (Job Plan)/procedimiento, documentos, recursos y restricciones; muestra preparación y el límite de permisos externos.
- **FUT-04 · Resultado y revisión de eficacia:** conecta datos reales y hallazgos con el plan; permite proponer una revisión gobernada sin modificar automáticamente la versión publicada.

Cada ficha de pantalla debe explicar: usuario y tarea; propósito; información de entrada; acciones y decisiones humanas; respuesta del sistema; salida y siguiente paso; estado/evidencia; límites; valor esperado; dependencia y cómo validarla. Las futuras deben llevar la marca visible **CONCEPTO FUTURO — NO IMPLEMENTADO**.

## Conjunto visual para el dossier

Las [fichas detalladas de las 13 láminas](screens/fichas-pantalla-v0.1.md) explican tarea, entradas, revisión/acciones, resultado, evidencia y límites. Se ha preparado un conjunto de **13 láminas y 20 marcos representativos** para explicar la experiencia objetivo y sus límites: [índice de fuentes y cobertura](screens/README.md) · [matriz de narrativa por pantalla](screens/narrative-matrix.md) · [mapa escenario-pantalla E2E-01](screens/scenario-screen-map-e2e-01.md) · [plan de capturas auténticas](screens/capture-plan.md) · [catálogo de pantallas HTML](screens/cmms-screen-set-v0.1.html).

El [índice del catálogo de pantallas](screens/README.md) ahora distingue las fuentes existentes: Centro de experiencia P-101 (demo funcional/pedagógica según su validación documentada), Prototipo 04 AMEF–RCM y flujo didáctico del GC. La colección de capturas genuinas para el dossier sigue pendiente. Los marcos del recorrido E2E-01 ya están alineados con el paquete sintético P-101. El [mapa escenario-pantalla](screens/scenario-screen-map-e2e-01.md) documenta la correspondencia y la [secuencia visual E2E-01](screens/scenario-screen-sequence-e2e-01.html) presenta sus diez pasos con las acciones, salidas y límites. Las 13 láminas nuevas son **conceptos de experiencia objetivo**, no capturas. El inventario se marca como futuro; el asistente AMEF no se presenta como compromiso. Textos de interfaz y contenido del dossier en español de España; se conservan identificadores, estados canónicos y nombres de artefactos cuando son necesarios para la trazabilidad. No se presupone ninguna plataforma.

## Evidencia que falta reunir

- Capturas genuinas de la demo y del prototipo, con artefacto, versión, fecha, estado y comportamiento realmente observado; usar el [plan de capturas](screens/capture-plan.md).
- Verificación y selección de las capturas del recorrido didáctico para el GC y su correspondencia con la narrativa del dossier.
- Correspondencia de los contratos candidatos APP-01–APP-11 con las vistas del set; evaluarlos como fuente de requisitos, no como prueba de pantallas existentes.
- Caso y datos que puedan presentarse; identificar cualquier dato sintético. El registro CMMS define cinco escenarios con diferentes niveles de respaldo; E2E-01 y sus variantes P-101 son material documental sintético, no evidencia de ejecución.
- Fuente para cada afirmación sobre proceso actual, necesidad, valor y estado técnico.
- Audiencia destinataria y decisión concreta que se espera del comité.

## Estructura prevista del espacio

Añadir los materiales cuando existan, conservando fuentes editables y exportaciones:

```
09-dossiers/cmms/
├── README.md
├── scenarios/
│   ├── SCENARIO_REGISTER_V1.md
│   └── cases/
│       └── P101_SYNTHETIC_CASE_PACK_V1.json
├── evidence/
├── diagrams/
├── screens/
│   ├── scenario-screen-sequence-e2e-01.html
│   ├── current-demo/
│   ├── didactic-lab/
│   ├── prototypes/
│   └── future-concepts/
└── assembled/
    ├── docx/
    └── pdf/
```

No crear archivos vacíos ni duplicar los documentos canónicos. Guardar aquí únicamente el material específico del dossier y enlazar las fuentes maestras por ruta relativa.

## Secuencia de preparación

1. Revisar funcionalmente el registro completo E2E-01 a E2E-05, confirmar el límite C00–C07 y mantener diferenciados el caso base, la fuente normalizada y las variantes sintéticas.
2. Revisar los mapas y secuencias visuales E2E-01 a E2E-05, comprobar los enlaces entre escenarios, los datos de origen y los límites de cada recorrido.
3. Ejecutar el plan de capturas auténticas y documentar evidencias sin confundirlas con conceptos.
4. Cerrar audiencia y decisión que debe facilitar el dossier.
5. Revisar funcionalmente los borradores de arquitectura y secuencias del [índice de diagramas](diagrams/README.md); corregirlos antes de tratarlos como baseline.
6. Revisar funcionalmente las narrativas de pantalla y aprobar qué conceptos futuros se incluirán; contrastar la selección visual con las capturas reales.
7. Redactar y ensamblar el dossier, manteniendo DOCX y PDF sincronizados.
8. Revisar las afirmaciones y el PDF renderizado antes de distribuir.

El dossier se considera listo para revisión cuando cada afirmación de capacidad y madurez tiene fuente, cada concepto futuro está etiquetado, los diagramas coinciden con las decisiones vigentes y la decisión que se solicita a la audiencia se entiende sin explicación adicional.
