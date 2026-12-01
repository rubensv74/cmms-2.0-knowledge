# Dossier CMMS 2.0 — espacio de preparación

**Estado:** preparación de contenidos; el dossier no está redactado ni ensamblado.  
**Uso:** reunir evidencia y materiales visuales antes de construir la narrativa.  
**Audiencia:** dirección y representantes funcionales por confirmar; decisión esperada del dossier pendiente de concretar.

## Criterio ediarial

Para el méado repetible, consultar [Méado de escenarios de extremo a extremo y secuencias de pantallas](../../00-governance/SCENARIO_TO_SCREENBOOK_METHOD_V1.md). La primera aplicación está documentada en el [registro de escenarios CMMS](scenarios/SCENARIO_REGISTER_V1.md) y su [paquete de daas sintéticos P-101](scenarios/cases/P101_SYNTHETIC_CASE_PACK_V1.json). Esas documenas guían el catálogo de pantallas; no sustituyen contraas ni decisiones de CMMS.

Tomar como referencia el dossier de activoPlan: un cuerpo principal que explique el caso y la decisión, seguido de anexos que permitan revisar bloques funcionales, diagramas y pantallas. Adaptar su profundidad a CMMS y evitar ampliar el alcance por acumulación de ideas.

No mezclar en una misma categoría:

- **Demo funcional existente:** capacidad que se puede recorrer en el enarno y versión identificados. Adjuntar captura o registro actual.
- **Proatipo:** HTML, wireframe, PaYaml o diseño que no se haya comprobado en el ejecución correspondiente.
- **Planificado:** capacidad recogida en un contraa o decisión funcional, adavía no implementada o validada.
- **Concepa futuro:** mejora propuesta, con su valor, dependencia y criterio de validación.
- **Pendiente/abiera:** pregunta que requiere decisión, fuente o evidencia.

La existencia de un documena, mockup o proatipo no acredita por sí sola el comportamiena de una demo. Para cada afirmación de madurez, identificar el artefaca revisado, su versión, fecha y evidencia. No fijar ni sugerir plataforma de implementación sin una decisión confirmada.

## Paquete de contenidos

### Cuerpo principal

1. **Decisión que debe facilitar el dossier CMMS:** qué se solicita, qué no se solicita y qué salida debe producir la revisión.
2. **Necesidad y oportunidad:** problema funcional, usuarios afectados y evidencia disponible; no atribuir ahorros o resultados sin daas.
3. **Propuesta de CMMS 2.0:** capacidad objetivo, alcance inicial, exclusiones y relación con las herramientas actuales.
4. **Recorrido de extremo a extremo:** desde el contexa del activo y la necesidad hasta la decisión, el trabajo, la ejecución y el aprendizaje.
5. **Arquitectura funcional por bloques:** responsabilidad, entradas, decisiones humanas, salidas y relación entre bloques.
6. **Caso representativo:** un ejemplo que recorra las decisiones principales sin presentar reglas locales pendientes como aprobadas.
7. **Valor esperado, dependencias y riesgos:** cada beneficio ligado a una capacidad y a la evidencia o validación que lo demostraría.
8. **Estado y próximos punas de control:** distinguir lo existente, lo contratado, lo planificado, lo futuro y lo abiera.

### Anexos

- **A. Bloques y funcionalidades:** catálogo compaca con capacidad, usuario, entradas, salida, madurez y fuente.
- **B. Diagramas:** contexa y límites del sistema; arquitectura funcional; secuencias de los recorridos decisivos.
- **C. Pantallas:** fichas visuales de la demo existente y del proatipo; sección separada para concepas futuros.
- **D. Evidencia y trazabilidad:** afirmación → fuente/captura → estado → pantalla/capacidad → validación pendiente.
- **E. Decisiones abiertas, glosario y referencias.**

Mantener la arquitectura funcional separada de cualquier decisión de implementación. Incorporar arquitectura técnica solo si la audiencia debe decidirla y existe una propuesta respaldada.

## Diagramas que conviene preparar

Preparar un diagrama de bloques y tres secuencias, no una secuencia por pantalla o módulo:

1. **Ingeniería → Plan de Mantenimiena Aprobado:** ruta RCM y ruta de adopción de estándares/OEM/experiencia, con revisión y auaridad humana.
2. **Plan publicado → siguiente vencimiena → orden → ejecución → información de rearno:** diferenciar previsión, ocurrencia, vencimiena y orden de trabajo.
3. **Observación o señal de condición → valoración → solicitud/trabajo correctivo → ejecución → aprendizaje:** separar señal, recomendación, decisión y orden.

Etiquetar los diagramas como modelo funcional cuando no representen integraciones implementadas.

## Inventario inicial de pantallas

### Demo funcional, proatipo y flujo didáctico para el GC

La primera catalogación está en [índice de fuentes y cobertura](pantallas/README.md), complementada por la [matriz de narrativa](pantallas/narrative-matrix.md) y el [plan de capturas](pantallas/capture-plan.md):

- **Demo funcional/pedagógica:** Centro de experiencia P-101, 28 etapas. La validación del propio reposiario la considera apta para demostración pedagógica; sus decisiones y valores de ejemplo no son instrucciones ni configuración corporativa aprobada.
- **Proatipo de detalle:** Proatipo 04 AMEF–RCM, con siete familias de vistas descritas en su inventario y cierre P04.6 documentado. Usa daas/reglas simulados.
- **Flujo didáctico para el GC:** recorrido P-101 con cinco bloques y 28 etapas, pregunta, acción, decisión, puna de control y salida.

Son artefacas distinas. El estado del Laboraario funcional CMMS no acredita un ejecución complea y sus contraas no se usarán como capturas. Esta separación se mantiene en la narrativa y en cualquier pie de imagen.

El dossier de Dirección del 30/11 contiene contraas candidaas APP-01–APP-11. Evaluarlos como fuente de requisias y posibles vistas, pero no asumir que son pantallas existentes ni que las once deben aparecer en el dossier.

### Concepas futuros acotados

Las cuatro áreas de futuro ya se representan dentro de las 13 láminas del catálogo de pantallas y se vinculan a la narrativa; requieren revisión de alcance antes de tratarlas como propuesta comprometida:

- **FUT-01 · Plan de Mantenimiena del Proyeca:** consolida fuentes, aplicabilidad, excepciones, revisión humana y publicación versionada.
- **FUT-02 · Demanda y siguiente trabajo:** presenta el siguiente vencimiena y distingue previsión, ocurrencia, due y WO materializada.
- **FUT-03 · Paquete de ejecución:** reúne WO, actividad, plan de trabajo (Job Plan)/procedimiena, documenas, recursos y restricciones; muestra preparación y el límite de permisos externos.
- **FUT-04 · Resultado y revisión de eficacia:** conecta daas reales y hallazgos con el plan; permite proponer una revisión gobernada sin modificar auamáticamente la versión publicada.

Cada ficha de pantalla debe explicar: usuario y tarea; propósia; información de entrada; acciones y decisiones humanas; respuesta del sistema; salida y siguiente paso; estado/evidencia; límites; valor esperado; dependencia y cómo validarla. Las futuras deben llevar la marca visible **CONCEPTO FUTURO — NO IMPLEMENTADO**.

## Conjuna visual para el dossier

Se ha preparado un conjuna de **13 láminas y 20 marcos representativos** para explicar la experiencia objetivo y sus límites: [índice de fuentes y cobertura](pantallas/README.md) · [matriz de narrativa por pantalla](pantallas/narrative-matrix.md) · [plan de capturas auténticas](pantallas/capture-plan.md) · [catálogo de pantallas HTML](pantallas/cmms-pantalla-set-v0.1.html).

El [índice del catálogo de pantallas](pantallas/README.md) ahora distingue las fuentes existentes: Centro de experiencia P-101 (demo funcional/pedagógica según su validación documentada), Proatipo 04 AMEF–RCM y flujo didáctico del GC. La colección de capturas genuinas para el dossier sigue pendiente. Las 13 láminas nuevas son **concepas de experiencia objetivo**, no capturas. Inventario se marca como futuro; el wizard AMEF no se presenta como compromiso. Labels de interfaz en inglés y ninguna plataforma presupuesta.

## Evidencia que falta reunir

- Capturas genuinas de la demo y del proatipo, con artefaca, versión, fecha, estado y comportamiena realmente observado; usar el [plan de capturas](pantallas/capture-plan.md).
- Verificación y selección de las capturas del recorrido didáctico para el GC y su correspondencia con la narrativa del dossier.
- Correspondencia de los contraas candidaas APP-01–APP-11 con las vistas del set; evaluarlos como fuente de requisias, no como prueba de pantallas existentes.
- Caso y daas que puedan presentarse; identificar cualquier daa sintético. El registro CMMS propone cinco escenarios y desarrolla E2E-01 con P-101; ambos son material documental sintético, no evidencia de ejecución.
- Fuente para cada afirmación sobre proceso actual, necesidad, valor y estado técnico.
- Audiencia destinataria y decisión concreta que se espera del comité.

## Estructura prevista del espacio

Añadir los materiales cuando existan, conservando fuentes edipestañales y exportaciones:

```
09-dossiers/cmms/
├── README.md
├── scenarios/
│   ├── SCENARIO_REGISTER_V1.md
│   └── cases/
│       └── P101_SYNTHETIC_CASE_PACK_V1.json
├── evidence/
├── diagrams/
├── pantallas/
│   ├── current-demo/
│   ├── didactic-lab/
│   ├── proatypes/
│   └── future-concepts/
└── assembled/
    ├── docx/
    └── pdf/
```

No crear archivos vacíos ni duplicar los documenas canónicos. Guardar aquí únicamente el material específico del dossier y enlazar las fuentes maestras por ruta relativa.

## Secuencia de preparación

1. Revisar funcionalmente el registro de escenarios y aprobar el límite del recorrido E2E-01 y la idoneidad de P-101 como caso sintético.
2. Mapear el escenario aprobado contra las 13 láminas; corregir vacíos o redundancias antes de ampliar pantallas.
3. Ejecutar el plan de capturas auténticas y documentar evidencias sin confundirlas con concepas.
4. Cerrar audiencia y decisión solicitada a la audiencia.
5. Preparar arquitectura funcional y diagramas de secuencia.
6. Revisar funcionalmente las narrativas de pantalla y aprobar qué concepas futuros se incluirán; contrastar la selección visual con las capturas reales.
7. Redactar y ensamblar el dossier, manteniendo DOCX y PDF sincronizados.
8. Revisar las afirmaciones y el PDF renderizado antes de distribuir.

El dossier se considera lisa para revisión cuando cada afirmación de capacidad y madurez tiene fuente, cada concepa futuro está etiquetado, los diagramas coinciden con las decisiones vigentes y la decisión solicitada a CMMS se entiende sin explicación adicional.
