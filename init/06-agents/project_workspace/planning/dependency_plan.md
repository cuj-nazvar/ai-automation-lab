# Dependency Plan
## Connected Vehicle Telemetry Platform

**Last Updated:** 2026-09-09  
**Status:** Active  
**Owner:** Program Management, Nova Mobility Solutions

---

## 1. Purpose

This document tracks major cross-workstream dependencies affecting
production readiness of the Connected Vehicle Telemetry Platform.

The dependency plan focuses on relationships between activities where
delay or failure in one activity may block or materially affect another.

Detailed task scheduling is maintained in the Integrated Release Plan.

---

## 2. Production Readiness Dependency Model

The major production-readiness paths are:

### Vehicle Authentication

    Certificate Provisioning Integration
                ↓
    Production-Like Vehicle Provisioning
                ↓
      End-to-End Authentication Test
                ↓
       Resolve Authentication Findings
                ↓
       Authentication Sign-Off
                ↓
       Production-Readiness Review


### Performance Validation

    Production Traffic Profile
                ↓
       Load-Generation Capability
                ↓
         Performance Tuning
                ↓
    Sustained 50k msg/sec Validation
                ↓
      Performance Evidence Package
                ↓
       Production-Readiness Review


### Operational Readiness

      Application Metrics
                ↓
       Production Alert Rules
                ↓
       Alert Validation
                ↓
      Operations Walkthrough
                ↓
    Operational Documentation
                ↓
      Production-Readiness Review


All three paths must provide the required acceptance evidence before
production readiness can be approved.

---

## 3. DEP-001 — Manufacturing Certificate Provisioning

**Provider:** Manufacturing Integration / Atlas PKI  
**Consumer:** Platform Security  
**Required For:** End-to-end authentication validation  
**Required By:** 2026-09-12  
**Status:** AT RISK

### Dependency

Platform Security requires production-like certificates provisioned
through the Atlas manufacturing certificate process before the
end-to-end authentication test can begin.

Backend mTLS testing with manually provisioned certificates does not
satisfy this dependency.

### Current Status

Manufacturing provisioning integration remains incomplete.

A certificate response compatibility issue is being addressed.

Current integration completion forecast:

**September 12**

### Downstream Impact

Delay to DEP-001 directly affects:

- production-like vehicle provisioning
- end-to-end authentication testing
- authentication findings resolution
- security readiness sign-off
- production-readiness evidence

Reference:

- RISK-002
- ACTION-042

---

## 4. DEP-002 — Production Traffic Profile

**Provider:** Atlas Platform Engineering  
**Consumer:** Performance Engineering  
**Required For:** Representative performance testing  
**Required By:** 2026-08-18  
**Status:** COMPLETE

### Dependency

Performance Engineering requires representative production traffic
characteristics to create a valid production-scale test workload.

### Current Status

Atlas supplied the required traffic profile on August 18.

Performance Engineering confirmed receipt.

No further dependency action is required.

---

## 5. DEP-003 — Production-Scale Load Generation

**Provider:** Performance Engineering  
**Consumer:** Performance Validation  
**Required For:** REQ-PERF-001 acceptance evidence  
**Required By:** 2026-09-05  
**Status:** AT RISK

### Dependency

Final performance acceptance requires a test environment capable of
reliably generating the required production load.

The environment must support sustained testing at:

**50,000 messages per second**

under representative traffic conditions.

### Current Status

The September 5 test environment generated traffic at and above the
required production rate for short periods.

Performance Engineering does not currently consider the internal
environment sufficiently reliable for final production acceptance.

An approved external load-testing contingency exists under DEC-018.

Execution of the contingency has not been confirmed.

### Downstream Impact

Until reliable load generation is available:

- final production-scale validation cannot be completed
- REQ-PERF-001 acceptance evidence cannot be produced
- performance readiness cannot be confirmed
- the production-readiness review remains exposed

Reference:

- RISK-004
- ACTION-043
- DEC-018

---

## 6. DEP-004 — Application Monitoring Metrics

**Provider:** Application Engineering  
**Consumer:** Site Reliability Engineering  
**Required For:** Production alert configuration  
**Required By:** 2026-09-14  
**Status:** IN PROGRESS

### Dependency

SRE requires application-level metrics and structured failure events
before several production alerts can be configured and validated.

Remaining capabilities include:

- rejected vehicle connection metrics
- failed telemetry upload metrics
- selected telemetry processing failures
- failed downstream delivery signals

### Current Status

Implementation is in progress.

Kafka and infrastructure monitoring are already available.

### Downstream Impact

Delay affects:

- production alert configuration
- alert validation
- operations walkthrough
- operational-readiness evidence

Reference:

- RISK-003
- ACTION-041

---

## 7. DEP-005 — Production Alert Validation

**Provider:** Site Reliability Engineering  
**Consumer:** Atlas Operations  
**Required For:** Operations walkthrough and readiness approval  
**Required By:** 2026-09-18  
**Status:** PLANNED

### Dependency

Production alerts must be configured and validated before the operations
walkthrough.

Validation must demonstrate that expected failure conditions produce
actionable notifications.

### Current Status

Infrastructure and Kafka alerts have been validated internally.

Several application-level alerts remain incomplete.

Final Atlas notification delivery has not yet been validated.

### Downstream Impact

Delay affects:

- operations walkthrough
- alert documentation
- operational-readiness approval
- production-readiness review

---

## 8. DEP-006 — Atlas Production Support Roster

**Provider:** Atlas Operations  
**Consumer:** Program Management / SRE  
**Required For:** Escalation documentation  
**Required By:** 2026-09-18  
**Status:** IN PROGRESS

### Dependency

The final Atlas production support roster is required to complete
production escalation procedures.

### Current Status

Atlas Operations is confirming final support coverage and escalation
contacts.

No immediate technical blocker exists.

### Downstream Impact

Delay may affect completion of the production-readiness documentation
package.

Reference:

- ACTION-039

---

## 9. DEP-007 — Telemetry Latency Clarification

**Provider:** Atlas / Nova Architecture  
**Consumer:** Solution Architecture / Performance Engineering  
**Required For:** REQ-PERF-003 acceptance definition  
**Required By:** 2026-09-16  
**Status:** OPEN

### Dependency

A measurable definition of telemetry availability latency is required
before formal compliance with REQ-PERF-003 can be assessed.

Current unresolved topics include:

- applicable event types
- latency threshold
- measurement boundaries
- percentile or maximum criteria
- load conditions
- acceptance-test method

### Current Status

Engineering continues to use approximately 10 seconds as an internal
planning assumption.

Atlas Fleet Operations has expressed an expectation of approximately
2 seconds for some critical vehicle events.

No customer acceptance criterion has been agreed.

### Downstream Impact

Until clarified:

- REQ-PERF-003 compliance cannot be determined
- architecture impact cannot be fully assessed
- performance acceptance criteria remain incomplete
- potential scope and commercial impact remain unknown

Reference:

- ACTION-045
- CR-018
- DEC-015

---

## 10. Production-Readiness Review Dependencies

The production-readiness review requires evidence from multiple
workstreams.

| Evidence Area | Key Dependency | Current Status |
|---|---|---|
| Performance | Reliable production-scale load generation | AT RISK |
| Authentication | Manufacturing certificate provisioning | AT RISK |
| Monitoring | Application monitoring and alert validation | IN PROGRESS |
| Operations | Atlas support roster and walkthrough | IN PROGRESS |
| Requirements | Telemetry latency clarification | OPEN |
| Documentation | Completion of workstream evidence | IN PROGRESS |

The production-readiness review cannot provide final approval if
launch-critical acceptance evidence remains incomplete or unresolved.

---

## 11. Current Dependency Assessment

The most schedule-sensitive dependency chains are:

### Authentication

    DEP-001
    Certificate Provisioning
            ↓
    E2E Authentication
            ↓
    Findings Resolution
            ↓
    Security Sign-Off

There is limited schedule margin in this chain.

### Performance

    DEP-003
    Reliable Load Generation
            ↓
    Final 50k Validation
            ↓
    Performance Evidence

The final validation path remains unresolved.

### Monitoring

    DEP-004
    Application Metrics
            ↓
    DEP-005
    Alert Validation
            ↓
    Operations Walkthrough

This path is progressing against the current internal release plan.

No additional dependency escalation is currently recorded.