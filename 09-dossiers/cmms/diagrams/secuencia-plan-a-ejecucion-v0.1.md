# Secuencia funcional — del plan publicado a la ejecución

**Versión:** 0.1  
**Estado:** borrador para revisión funcional  
**Escenarios relacionados:** CMMS-E2E-01 y CMMS-E2E-03.

## Propósito

Separar el cálculo de previsión, el registro de ocurrencia, la orden de trabajo, la programación y la ejecución. Los estados y datos del ejemplo P-101 son sintéticos.

```mermaid
sequenceDiagram
    participant Plan as Plan publicado
    participant Triggering as Disparadores
    actor Planificador
    participant OT as Orden de trabajo
    actor Ejecutor

    Plan->>Triggering: Expone elemento, política y versión
    Triggering->>Triggering: Calcula previsión derivada
    Planificador->>Triggering: Consulta horizonte de previsión
    Triggering-->>Planificador: Devuelve ForecastAt, ReleaseAt y DueAt
    Note over Triggering,Planificador: Consultar la previsión no crea una orden
    Triggering->>Triggering: Al alcanzar ReleaseAt, crea ocurrencia idempotente
    Triggering->>OT: Entrega ocurrencia, activo, actividad, revisión de Job Plan y fechas
    OT->>OT: Crea orden en PLANNING con origen trazable
    opt Si llega DueAt mientras la ocurrencia sigue pendiente
        Triggering->>Triggering: Registra MaintenanceDueEvent como evidencia de auditoría
    end
    Planificador->>OT: Completa preparación y asigna ventana cuando corresponda
    OT-->>Planificador: READY; conserva DueAt y revisión de Job Plan
    Planificador->>OT: Libera para ejecución tras superar gates aplicables
    OT-->>Ejecutor: Presenta paquete de ejecución y orden liberada
    Ejecutor->>OT: Inicia trabajo y registra datos reales y hallazgos
    OT-->>Planificador: Presenta resultado para validación
    Planificador->>OT: Valida integridad y cierra técnicamente
    OT->>Triggering: Informa cierre aceptado y ActualFinishAt
    Triggering->>Triggering: Actualiza estado de recurrencia según política
```

## Contrato de cada transición

1. **Previsión:** valor derivado de política publicada y estado de recurrencia; se puede regenerar.
2. **Liberación:** cuando se alcanza la frontera de liberación, Triggering crea una ocurrencia persistente; no espera a DueAt si la política permite liberar antes.
3. **Vencimiento:** DueAt mantiene el compromiso temporal. La orden puede existir antes de DueAt; al cruzar el límite, MaintenanceDueEvent aporta evidencia de auditoría y no es el objeto primario de Work Management.
4. **Orden:** Work Management recibe el identificador de ocurrencia, plan item, activo, actividad, Job Plan efectivo, ReleaseAt, DueAt y origen/versiones.
5. **Programación:** la asignación de ventana tiene un ciclo propio; reprogramar no cambia el vencimiento ni la revisión de Job Plan.
6. **Ejecución:** las horas y lecturas deben representar hechos reales; el ejemplo visual de P-101 usa valores sintéticos sin umbral de alarma aprobado.
7. **Cierre técnico:** el planificador/supervisor valida integridad, resultados, respuestas requeridas y seguimiento. El cierre financiero es otro proceso.
8. **Feedback:** solo una finalización aceptada alimenta el estado de recurrencia; no se usa el momento de entrada tardía como fecha de finalización física.

## Estado ilustrado en P-101

El escenario documental muestra, de forma sintética, una secuencia desde `PLANNING` hasta `READY`, `RELEASED_TO_EXECUTION`, `IN_PROGRESS`, `EXECUTION_COMPLETE` y `TECHNICALLY_CLOSED`. La ocurrencia vinculada termina como `FULFILLED`. Esta secuencia no demuestra una ejecución productiva.

### Fuentes

- [Contrato de disparadores y supervisión por condición](../../../02-functional/process-model/triggering-condition-monitoring-contract-v0.1.md)
- [Contrato de información de retorno y calidad del dato](../../../02-functional/process-model/work-management-execution-feedback-contract-v1.0.md)
- [Discovery funcional de Gestión del Trabajo](../../../02-functional/process-model/work-management-discovery.md)
- [Registro maestro de escenarios](../scenarios/SCENARIO_REGISTER_V1.md)
- [Mapa escenario-pantalla E2E-01](../screens/scenario-screen-map-e2e-01.md)
