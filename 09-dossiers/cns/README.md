# Dossier CMMS 2.0 para CNS — espacio de preparación

**Estado:** preparación de contenidos; el dossier no está redactado ni ensamblado.  
**Uso:** reunir evidencia y materiales visuales antes de construir la narrativa.  
**Destinatario:** CNS; significado completo del acrónimo y decisión esperada pendientes de confirmar.

## Criterio editorial

Tomar como referencia el dossier de AssetPlan: un cuerpo principal que explique el caso y la decisión, seguido de anexos que permitan revisar bloques funcionales, diagramas y pantallas. Adaptar su profundidad a CMMS y evitar ampliar el alcance por acumulación de ideas.

No mezclar en una misma categoría:

- **Demo funcional existente:** capacidad que se puede recorrer en el entorno y versión identificados. Adjuntar captura o registro actual.
- **Prototipo:** HTML, wireframe, PaYaml o diseño que no se haya comprobado en el runtime correspondiente.
- **Planificado:** capacidad recogida en un contrato o decisión funcional, todavía no implementada o validada.
- **Concepto futuro:** mejora propuesta, con su valor, dependencia y criterio de validación.
- **Pendiente/abierto:** pregunta que requiere decisión, fuente o evidencia.

La existencia de un documento, mockup o prototipo no acredita por sí sola el comportamiento de una demo. Para cada afirmación de madurez, identificar el artefacto revisado, su versión, fecha y evidencia. No fijar ni sugerir plataforma de implementación sin una decisión confirmada.

## Paquete de contenidos

### Cuerpo principal

1. **Decisión para CNS:** qué se solicita, qué no se solicita y qué salida debe producir la revisión.
2. **Necesidad y oportunidad:** problema funcional, usuarios afectados y evidencia disponible; no atribuir ahorros o resultados sin datos.
3. **Propuesta de CMMS 2.0:** capacidad objetivo, alcance inicial, exclusiones y relación con las herramientas actuales.
4. **Recorrido de extremo a extremo:** desde el contexto del activo y la necesidad hasta la decisión, el trabajo, la ejecución y el aprendizaje.
5. **Arquitectura funcional por bloques:** responsabilidad, entradas, decisiones humanas, salidas y relación entre bloques.
6. **Caso representativo:** un ejemplo que recorra las decisiones principales sin presentar reglas locales pendientes como aprobadas.
7. **Valor esperado, dependencias y riesgos:** cada beneficio ligado a una capacidad y a la evidencia o validación que lo demostraría.
8. **Estado y próximos gates:** distinguir lo existente, lo contratado, lo planificado, lo futuro y lo abierto.

### Anexos

- **A. Bloques y funcionalidades:** catálogo compacto con capacidad, usuario, entradas, salida, madurez y fuente.
- **B. Diagramas:** contexto y límites del sistema; arquitectura funcional; secuencias de los recorridos decisivos.
- **C. Pantallas:** fichas visuales de la demo existente y del prototipo; sección separada para conceptos futuros.
- **D. Evidencia y trazabilidad:** afirmación → fuente/captura → estado → pantalla/capacidad → validación pendiente.
- **E. Decisiones abiertas, glosario y referencias.**

Mantener la arquitectura funcional separada de cualquier decisión de implementación. Incorporar arquitectura técnica solo si CNS debe decidirla y existe una propuesta respaldada.

## Diagramas que conviene preparar

Preparar un diagrama de bloques y tres secuencias, no una secuencia por pantalla o módulo:

1. **Ingeniería → Plan de Mantenimiento Aprobado:** ruta RCM y ruta de adopción de estándares/OEM/experiencia, con revisión y autoridad humana.
2. **Plan publicado → siguiente vencimiento → orden → ejecución → feedback:** diferenciar previsión, ocurrencia, vencimiento y Work Order.
3. **Observación o señal de condición → valoración → solicitud/trabajo correctivo → ejecución → aprendizaje:** separar señal, recomendación, decisión y orden.

Etiquetar los diagramas como modelo funcional cuando no representen integraciones implementadas.

## Inventario inicial de pantallas

### Demo funcional, prototipo y flujo didáctico para el GC

Preparar tres inventarios separados:

- **Demo funcional:** pantallas y recorridos que se pueden mostrar y ejecutar hoy; describir solo comportamientos observados.
- **Prototipo:** pantallas o interacciones exploratorias que ilustran una propuesta, sin atribuirles capacidades que no se hayan demostrado.
- **Flujo didáctico para el GC:** recorrido narrativo que explica el modelo y las decisiones humanas; indicar qué enseña y qué límites del producto hace visibles.

No asumir que los tres materiales pertenecen a la misma aplicación, tienen el mismo estado de madurez o representan la plataforma final. Asociar cada pantalla a su artefacto de origen y evidencia actual.

El dossier de Dirección del 30/11 contiene contratos candidatos APP-01–APP-11. Evaluarlos como fuente de requisitos y posibles vistas, pero no asumir que son pantallas existentes ni que las once deben aparecer en el dossier.

### Conceptos futuros acotados

Preparar inicialmente cuatro conceptos, vinculados al recorrido y sujetos a revisión:

- **FUT-01 · Plan de Mantenimiento del Proyecto:** consolida fuentes, aplicabilidad, excepciones, revisión humana y publicación versionada.
- **FUT-02 · Demanda y siguiente trabajo:** presenta el siguiente vencimiento y distingue forecast, occurrence, due y WO materializada.
- **FUT-03 · Paquete de ejecución:** reúne WO, actividad, Job Plan/procedimiento, documentos, recursos y restricciones; muestra readiness y el límite de permisos externos.
- **FUT-04 · Resultado y revisión de eficacia:** conecta actuals y hallazgos con el plan; permite proponer una revisión gobernada sin modificar automáticamente la versión publicada.

Cada ficha de pantalla debe explicar: usuario y tarea; propósito; información de entrada; acciones y decisiones humanas; respuesta del sistema; salida y siguiente paso; estado/evidencia; límites; valor esperado; dependencia y cómo validarla. Las futuras deben llevar la marca visible **CONCEPTO FUTURO — NO IMPLEMENTADO**.

## Conjunto visual para el dossier

Se ha preparado un conjunto de **13 láminas y 20 marcos representativos** para explicar la experiencia objetivo y sus límites: [índice de fuentes y cobertura](screens/README.md) · [matriz de narrativa por pantalla](screens/narrative-matrix.md) · [plan de capturas auténticas](screens/capture-plan.md) · [screenbook HTML](screens/cmms-screen-set-cns-v0.1.html).

El [índice del screenbook](screens/README.md) ahora distingue las fuentes existentes: Experience Center P-101 (demo funcional/pedagógica según su validación documentada), Prototype 04 AMEF–RCM y flujo didáctico del GC. La colección de capturas genuinas para el dossier sigue pendiente. Las 13 láminas nuevas son **conceptos de experiencia objetivo**, no capturas. Inventario se marca como futuro; el wizard AMEF no se presenta como compromiso. Labels de interfaz en inglés y ninguna plataforma presupuesta.

## Evidencia que falta reunir

- Inventario y capturas actuales de la demo funcional; anotar qué recorridos y acciones se pueden ejecutar.
- Inventario visual del prototipo, indicando qué representa cada pantalla y qué queda simulado o pendiente.
- Guion/flujo didáctico del GC y correspondencia entre sus pasos y las pantallas o materiales que los explican.
- Relación entre la demo, el prototipo, el flujo didáctico y los contratos candidatos APP-01–APP-11.
- Caso y datos que puedan presentarse; identificar cualquier dato sintético.
- Fuente para cada afirmación sobre proceso actual, necesidad, valor y estado técnico.
- Significado de CNS y decisión concreta que se espera del comité.

## Estructura prevista del espacio

Añadir los materiales cuando existan, conservando fuentes editables y exportaciones:

```
09-dossiers/cns/
├── README.md
├── evidence/
├── diagrams/
├── screens/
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

1. Cerrar inventario de evidencias y reconciliar nombres/estados de las demos.
2. Cerrar audiencia y decisión solicitada a CNS.
3. Preparar arquitectura funcional y diagramas de secuencia.
4. Cerrar inventario de pantallas actuales, prototipo y futuro; aprobar visualmente los conceptos que se incluirán.
5. Redactar y ensamblar el dossier, manteniendo DOCX y PDF sincronizados.
6. Revisar las afirmaciones y el PDF renderizado antes de distribuir.

El dossier se considera listo para revisión cuando cada afirmación de capacidad y madurez tiene fuente, cada concepto futuro está etiquetado, los diagramas coinciden con las decisiones vigentes y la decisión solicitada a CNS se entiende sin explicación adicional.
