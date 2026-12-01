# Arquitectura funcional por bloques — CMMS 2.0

**Versión:** 0.1  
**Estado:** borrador documental para revisión funcional  
**Ámbito:** capacidades C00–C07 del baseline inicial del dossier. No representa cobertura total de un CMMS empresarial ni una arquitectura técnica aprobada.

## Lectura del mapa

El diagrama sitúa los bloques por responsabilidad. Las dos rutas de ingeniería convergen en el Plan de Mantenimiento del Proyecto; después, el disparador produce demanda de trabajo y Work Management organiza preparación, programación, ejecución e información de retorno.

```mermaid
flowchart TD
    C00["C00 · Contexto del activo"]
    RCM["C01 · Ingeniería RCM<br/>AMEF integrado en RCM"]
    MSL["C02 · Adopción de estándares<br/>Corporativo / OEM / experiencia"]
    PMP["C03 · Plan de Mantenimiento<br/>del Proyecto"]
    GOV["Revisión y publicación<br/>gate humano gobernado"]
    TRG["C04 · Disparadores y demanda<br/>previsión / ocurrencia / vencimiento"]
    WM["C05–C07 · Gestión del Trabajo<br/>preparación / programación / ejecución / cierre"]
    ACTUALS["Datos reales aceptados<br/>y hallazgos"]
    REVIEW["Revisión humana<br/>y propuesta de cambio"]

    C00 --> RCM
    C00 --> MSL
    RCM --> PMP
    MSL --> PMP
    PMP --> GOV
    GOV --> TRG
    TRG --> WM
    WM --> ACTUALS
    ACTUALS --> TRG
    ACTUALS --> REVIEW
    REVIEW -. "si se aprueba una revisión" .-> PMP
```

## Responsabilidades y contratos funcionales

| Bloque | Responsabilidad | Entrada principal | Salida / consumidor |
|---|---|---|---|
| C00 · Caso y contexto de activo | Delimitar el activo, su contexto operacional, jerarquía y evidencia disponible | Identidad, ubicación, contexto y fuentes existentes | Contexto consumido por ingeniería y por la adopción de estándares |
| C01 · Ingeniería RCM | Analizar funciones, fallos funcionales, modos, efectos y consecuencias; recorrer la lógica RCM y justificar una política | Activo, contexto, evidencia y perfil aplicable | Recomendación/decisión humana trazable y actividad candidata |
| C02 · Adopción de estándares | Localizar versiones y fuentes, permitir confirmar aplicabilidad y registrar adopciones, excepciones y adaptaciones | Tipo de equipo, contexto, versión y contenido de fuente | Actividades candidatas con baseline y provenance para el plan de proyecto |
| C03 · Plan de Mantenimiento del Proyecto | Reunir actividades, políticas, frecuencia, recursos, aplicabilidad, referencias y excepciones bajo una versión de proyecto | Salidas RCM y/o adopciones de estándares | Versión revisada y, tras el gate gobernado, versión publicada |
| C04 · Disparadores y demanda | Evaluar políticas de tiempo, contador o condición y distinguir previsión, liberación, vencimiento y ocurrencia | Elemento de plan publicado, política versionada y estado de recurrencia | Ocurrencia persistente y datos de origen que recibe Work Management |
| C05–C07 · Gestión del Trabajo | Materializar la orden que corresponde a una ocurrencia, preparar/programar, registrar ejecución y validar cierre técnico | Ocurrencia, activo, actividad, Job Plan efectivo, ReleaseAt/DueAt y referencias | Orden, asignación, datos reales, hallazgos y cierre técnico |
| Revisión y mejora | Comparar hipótesis con datos aceptados y proponer si mantener, ajustar o reabrir el análisis | Datos reales, hallazgos, baseline y evidencia de ejecución | Decisión humana; si procede, cambio gobernado y nueva versión |

## Fronteras relevantes

- **RCM y AMEF:** el AMEF forma parte del análisis RCM; no se dibuja como un proceso independiente anterior.
- **Ruta de estándares:** puede coexistir con RCM. La aplicabilidad de una fuente y la adopción al proyecto requieren decisión humana.
- **Plan vs. orden:** un plan publicado no equivale a una orden de trabajo. La ocurrencia y sus límites temporales conectan ambos dominios.
- **Job Plan y checklist:** el Job Plan es una plantilla reutilizable de ejecución; el procedimiento/checklist contiene detalle operativo. Los pasos de checklist no se convierten automáticamente en órdenes independientes.
- **Programación vs. vencimiento:** la ventana asignada no altera DueAt ni la revisión del plan de trabajo.
- **Cierre y finanzas:** el cierre técnico se mantiene separado del cierre financiero.
- **PTW/LOTO:** se mantiene como frontera externa en el baseline; no se presupone integración.
- **Mejora:** la información de retorno puede iniciar una revisión; no cambia automáticamente el plan publicado.

## Madurez y límites de lectura

El modelo funcional y los contratos citados describen capacidades objetivo y semánticas. No acreditan que todos los bloques estén desplegados o conectados en un entorno CMMS. La revisión de roles, autoridades locales, calendario, preparación operativa y algunas rutas de retorno sigue abierta.

### Fuentes

- [Recorrido funcional CMMS](../../../02-functional/process-model/functional-journey.md)
- [Matriz Persona vs Sistema](../../../02-functional/process-model/human-system-decisions.md)
- [Modelo funcional de Maintenance Standards Library](../../../02-functional/process-model/maintenance-standards-library.md)
- [Contrato de disparadores y supervisión por condición](../../../02-functional/process-model/triggering-condition-monitoring-contract-v0.1.md)
- [Contrato de información de retorno y calidad del dato](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md)
- [Registro de escenarios CMMS](../scenarios/SCENARIO_REGISTER_V1.md)
