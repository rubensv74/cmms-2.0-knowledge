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

La existencia de un documento, mockup, PaYaml o código no demuestra por sí sola que una pantalla funcione en Power Apps Studio. En cada afirmación de madurez, citar evidencia y fecha.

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

La arquitectura técnica (Power Apps, Power Automate, SQL e integraciones) debe ir separada de la arquitectura funcional. Incluirla solo al nivel que ayude a la decisión de CNS y marcar como pendiente cualquier definición aún abierta.

## Diagramas que conviene preparar

Preparar un diagrama de bloques y tres secuencias, no una secuencia por pantalla o módulo:

1. **Ingeniería → Plan de Mantenimiento Aprobado:** ruta RCM y ruta de adopción de estándares/OEM/experiencia, con revisión y autoridad humana.
2. **Plan publicado → siguiente vencimiento → orden → ejecución → feedback:** diferenciar previsión, ocurrencia, vencimiento y Work Order.
3. **Observación o señal de condición → valoración → solicitud/trabajo correctivo → ejecución → aprendizaje:** separar señal, recomendación, decisión y orden.

Etiquetar los diagramas como modelo funcional cuando no representen integraciones implementadas.

## Inventario inicial de pantallas

### Superficies de la demo didáctica

El plan de PlantWise CMMS Lab identifica cuatro superficies: `scr_LabHome`, `scr_LabJourney`, `scr_LabDecisions` y `scr_LabGlossary`. Incorporarlas como pantallas del laboratorio didáctico solo después de asociarles capturas actuales, fecha y entorno. No presentarlas como pantallas operativas del CMMS.

### Demo funcional y prototipos existentes

Incluir la demo funcional que confirma el responsable del producto en una lista de pantallas separada, pero registrar su nombre exacto, versión, entorno, recorrido disponible y captura vigente antes de describirla como validada. El repositorio documental disponible no contiene todavía un inventario de evidencia que permita conciliar esa demo con el laboratorio didáctico y con el dossier de Dirección del 30/11.

El dossier de Dirección incluye contratos candidatos APP-01–APP-11. Tratarlos como material funcional/prototipo hasta acreditar para cada pantalla su implementación y estado real. No asumir que las once son parte de la demo actual.

### Conceptos futuros acotados

Preparar inicialmente cuatro conceptos, vinculados al recorrido y sujetos a revisión:

- **FUT-01 · Plan de Mantenimiento del Proyecto:** consolida fuentes, aplicabilidad, excepciones, revisión humana y publicación versionada.
- **FUT-02 · Demanda y siguiente trabajo:** presenta el siguiente vencimiento y distingue forecast, occurrence, due y WO materializada.
- **FUT-03 · Paquete de ejecución:** reúne WO, actividad, Job Plan/procedimiento, documentos, recursos y restricciones; muestra readiness y el límite de permisos externos.
- **FUT-04 · Resultado y revisión de eficacia:** conecta actuals y hallazgos con el plan; permite proponer una revisión gobernada sin modificar automáticamente la versión publicada.

Cada ficha de pantalla debe explicar: usuario y tarea; propósito; información de entrada; acciones y decisiones humanas; respuesta del sistema; salida y siguiente paso; estado/evidencia; límites; valor esperado; dependencia y cómo validarla. Las futuras deben llevar la marca visible **CONCEPTO FUTURO — NO IMPLEMENTADO**.

## Evidencia que falta reunir

- Capturas actuales de la demo funcional y lista exacta de pantallas que contiene.
- Capturas de las cuatro superficies del laboratorio didáctico, indicando qué está ejecutable y en qué entorno.
- Relación entre la demo funcional, PlantWise CMMS Lab y los prototipos APP-01–APP-11; son artefactos distintos hasta demostrar lo contrario.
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
