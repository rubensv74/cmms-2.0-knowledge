# Secuencia funcional — datos reales y revisión de eficacia

**Versión:** 0.1  
**Estado:** propuesta funcional; criterio local y autoridad de eficacia pendientes  
**Escenario relacionado:** CMMS-E2E-05.

## Propósito

Explicar cómo los datos aceptados de ejecución pueden alimentar una revisión humana sin asumir un cálculo universal de eficacia ni cambiar automáticamente el plan publicado.

```mermaid
sequenceDiagram
    participant Ejecucion as Ejecución cerrada
    participant Calidad as Validación de datos
    actor Revisor as Revisor funcional
    participant Revision as Revisión de eficacia
    participant Plan as Plan del proyecto

    Ejecucion->>Calidad: Entrega actuals, resultados, lecturas y hallazgos
    Calidad->>Calidad: Comprueba completitud, secuencia temporal y reglas aplicables
    Calidad-->>Revisor: Presenta evidencia aceptada y advertencias
    Revisor->>Revision: Decide si inicia revisión y define pregunta de análisis
    Revision->>Revision: Contrasta datos con baseline disponible
    Revision-->>Revisor: Muestra incertidumbres y opciones de revisión
    alt Mantener
        Revisor->>Revision: Registra decisión de mantener y motivo
    else Proponer cambio
        Revisor->>Plan: Presenta propuesta de cambio con trazabilidad
        Plan-->>Revisor: Requiere revisión y aprobación según autoridad configurada
        Revisor->>Plan: Si se aprueba, publica nueva versión gobernada
    end
    Note over Revision,Plan: No existe criterio local de eficacia aprobado; no hay modificación automática
```

## Interpretación

- La fuente para horas, fechas, resultados, mediciones y hallazgos es el registro de ejecución validado.
- `ActualFinishAt`, `FeedbackCapturedAt` y `TechnicalClosedAt` son marcas temporales distintas.
- El resultado aceptado puede alimentar la recurrencia; la fecha usada depende de la política configurada.
- La comparación plan vs. real requiere un baseline y definiciones de medida acordados.
- La revisión puede mantener, ajustar o reabrir el análisis, pero necesita responsables y criterios locales.
- Una propuesta de cambio no modifica la versión publicada. La versión vigente se conserva hasta que una nueva versión supere su gobierno.
- Eficacia, MTBF/MTTR y ahorro no deben afirmarse sin semántica, datos y validación específicos.

### Fuentes

- [Recorrido funcional CMMS](../../../02-functional/process-model/functional-journey.md)
- [Contrato de información de retorno y calidad del dato](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md)
- [Registro maestro de escenarios](../scenarios/SCENARIO_REGISTER_V1.md)
