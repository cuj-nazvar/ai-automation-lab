# Decision Log
## Connected Vehicle Telemetry Platform

**Last Updated:** 2026-09-08  
**Owner:** Program Management, Nova Mobility Solutions

---

## Purpose

This document records material program and technical decisions made
during delivery of the Connected Vehicle Telemetry Platform.

Only decisions marked **APPROVED** represent agreed program direction.

Implementation of an approved decision may require separate actions
tracked through the program action register.

---

## DEC-011 — Messaging Technology

**Date:** 2026-06-05  
**Status:** APPROVED  
**Decision Owner:** Architecture Review Board

### Decision

Apache Kafka will be used as the durable messaging layer between
telemetry ingestion and downstream stream-processing services.

### Rationale

Kafka provides the required scalability, message durability, consumer
group model, and operational capabilities for the expected telemetry
volume.

### Follow-up

Architecture updated.

**Implementation Status:** COMPLETE

---

## DEC-013 — Production Vehicle Authentication

**Date:** 2026-06-18  
**Status:** APPROVED  
**Decision Owner:** Security Architecture

### Decision

Production vehicles will authenticate using mutual TLS with certificates
provisioned through the Atlas manufacturing certificate process.

### Rationale

The approach satisfies the agreed vehicle identity and authentication
requirements and aligns with existing Atlas PKI infrastructure.

### Follow-up

Backend mTLS implementation and manufacturing certificate integration
required.

**Implementation Status:** IN PROGRESS

---

## DEC-015 — Telemetry Latency Planning Target

**Date:** 2026-06-24  
**Status:** APPROVED FOR INTERNAL PLANNING  
**Decision Owner:** Solution Architecture

### Decision

Engineering will use **10 seconds end-to-end telemetry availability**
as the working target for architecture sizing and implementation.

### Rationale

REQ-PERF-003 does not define a quantitative latency threshold.

A working engineering assumption is required to allow implementation
and capacity planning to continue.

### Important Constraint

The 10-second target is an internal engineering assumption.

It is **not an approved customer acceptance criterion** and does not
replace or clarify REQ-PERF-003.

### Follow-up

Quantitative latency expectations should be confirmed with Atlas during
requirements clarification.

**Implementation Status:** ACTIVE ASSUMPTION

---

## DEC-016 — Performance Validation Strategy

**Date:** 2026-07-20  
**Status:** APPROVED  
**Decision Owner:** Performance Engineering Lead

### Decision

Production performance acceptance will require a sustained test using
representative traffic at the required production peak of
**50,000 messages per second**.

Short-duration throughput spikes will not constitute successful
performance validation.

### Acceptance Considerations

The test shall evaluate:

- sustained throughput
- message loss
- Kafka consumer lag
- processing stability
- downstream delivery behavior

### Follow-up

Performance Engineering to prepare production-scale validation.

**Implementation Status:** IN PROGRESS

---

## DEC-018 — External Load-Testing Contingency

**Date:** 2026-08-27  
**Status:** APPROVED  
**Decision Owner:** Program Steering Committee

### Context

Performance Engineering identified a risk that the internal
load-generation environment may not reliably generate the required
50,000 messages per second under representative traffic conditions.

Waiting until final performance validation to resolve this limitation
would create unacceptable schedule exposure.

### Decision

The program will continue attempting to use the internal load-generation
environment.

However:

> If the internal environment has not demonstrated reliable generation
> of the required production load by **September 5**, Performance
> Engineering shall initiate the approved external load-testing
> contingency.

The external option may proceed provided that estimated external service
cost remains below **EUR 20,000**.

Costs above EUR 20,000 require additional Steering Committee approval.

### Rationale

Maintaining an alternative test path reduces schedule exposure if the
internal environment cannot support production-scale validation.

### Follow-up

Performance Engineering shall:

1. Assess internal load-generation capability by September 5.
2. Initiate the external provider if the trigger condition is reached.
3. Notify Program Management when the contingency is activated.
4. Update the performance-validation schedule accordingly.

**Implementation Status:** NOT YET CONFIRMED

---

## DEC-019 — September Delivery Planning

**Date:** 2026-09-02  
**Status:** APPROVED FOR INTERNAL PLANNING  
**Decision Owner:** Program Director, Nova Mobility Solutions

### Decision

Delivery teams shall use **September 30** as the internal
production-readiness forecast for resource planning and workstream
coordination.

### Important Constraint

This decision does not change the contractual September 15
production-readiness commitment.

Customer approval of a revised contractual milestone must be obtained
through formal change control.

### Rationale

Remaining certificate integration, performance validation, monitoring,
and documentation activities no longer support the original internal
execution sequence.

### Follow-up

Program Management to maintain the revised integrated release plan and
progress the corresponding customer change discussion.

**Implementation Status:** ACTIVE

---

## DEC-020 — Monitoring Prioritization

**Date:** 2026-09-04  
**Status:** APPROVED  
**Decision Owner:** Production Readiness Lead

### Decision

The remaining monitoring implementation shall prioritize failure
conditions with direct production impact.

Priority monitoring areas are:

1. Kafka processing backlog
2. rejected vehicle connections
3. telemetry processing failures
4. failed downstream deliveries

Lower-priority dashboard improvements may be completed after production
readiness if they are not required for acceptance.

### Follow-up

SRE and Application Engineering to update the monitoring implementation
plan.

**Implementation Status:** IN PROGRESS

---

## Decision Summary

| Decision | Topic                                 | Status            | Implementation    |
|----------|---------------------------------------|-------------------|-------------------|
| DEC-011  | Kafka messaging                       | APPROVED          | COMPLETE          |
| DEC-013  | mTLS authentication                   | APPROVED          | IN PROGRESS       |
| DEC-015  | 10-second latency planning assumption | INTERNAL PLANNING | ACTIVE ASSUMPTION |
| DEC-016  | Performance validation strategy       | APPROVED          | IN PROGRESS       |
| DEC-018  | External load-test contingency        | APPROVED          | NOT YET CONFIRMED |
| DEC-019  | September 30 internal forecast        | INTERNAL PLANNING | ACTIVE            |
| DEC-020  | Monitoring prioritization             | APPROVED          | IN PROGRESS       |