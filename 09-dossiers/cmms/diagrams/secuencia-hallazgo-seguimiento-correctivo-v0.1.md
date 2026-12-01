# Secuencia funcional — hallazgo y seguimiento correctivo

**Versión:** 0.1  
**Estado:** parcial / abierto; no describir como proceso cerrado  
**Escenario relacionado:** CMMS-E2E-04.

## Propósito

Mostrar cómo un hallazgo encontrado durante la ejecución puede conservarse y enlazarse a trabajo correctivo sin ampliar silenciosamente el alcance de la orden preventiva.

```mermaid
sequenceDiagram
    actor Ejecutor
    participant Ejecucion as Ejecución de la orden
    actor Responsable as Responsable de revisión
    participant Seguimiento as Gestión del seguimiento
    participant Correctiva as Orden correctiva

    Ejecutor->>Ejecucion: Registra observación, evidencia y necesidad aparente
    Ejecucion->>Ejecucion: Conserva hallazgo vinculado al activo y a la orden origen
    Ejecucion-->>Responsable: Entrega hallazgo para valoración
    Responsable->>Seguimiento: Decide si requiere seguimiento y documenta motivo
    alt No requiere orden nueva
        Seguimiento-->>Ejecucion: Registra decisión o acción alternativa
    else Requiere trabajo correctivo
        Seguimiento->>Correctiva: Solicita creación de orden correctiva
        Correctiva-->>Seguimiento: Devuelve referencia de la orden
        Seguimiento->>Correctiva: Vincula hallazgo y orden de origen
        Correctiva-->>Ejecutor: Presenta trabajo para evaluación y ejecución
    end
    Note over Responsable,Correctiva: La recepción, diagnóstico, prioridad y autorización están abiertos
```

## Reglas respaldadas y límites

- El hallazgo conserva referencia a la orden y al activo de origen.
- Un hallazgo que requiere reparación se enlaza a una orden de trabajo de tipo correctivo.
- La orden preventiva no se amplía silenciosamente para absorber una reparación nueva.
- Una agrupación explícita de varios hallazgos en una orden correctiva debe conservar todos los vínculos.
- La persona responsable decide el seguimiento; el sistema no convierte automáticamente toda observación en una orden.
- El flujo de entrada, diagnóstico, prioridad y autorización del trabajo correctivo sigue pendiente de análisis funcional.
- Esta secuencia no representa una integración con PTW/LOTO ni un proceso de gestión de averías completo.

### Fuentes

- [Contrato de información de retorno y calidad del dato](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md)
- [Registro maestro de escenarios](../scenarios/SCENARIO_REGISTER_V1.md)
