# Program Action Items
## Connected Vehicle Telemetry Platform

**Last Updated:** 2026-09-09  
**Owner:** Program Management, Nova Mobility Solutions  
**Review Cadence:** Weekly

---

## Purpose

This document tracks material cross-functional actions requiring
follow-up through program governance.

Technical teams may maintain additional workstream-level tasks in their
own delivery systems.

---

## ACTION-037 — Provide Production Traffic Profile

**Created:** 2026-08-10  
**Owner:** Atlas Platform Engineering  
**Due Date:** 2026-08-18  
**Status:** COMPLETE  
**Priority:** HIGH

### Action

Provide representative production traffic characteristics for
performance validation.

### Latest Update

Production traffic profile received on August 18 and confirmed by
Performance Engineering.

**Completed:** 2026-08-18

---

## ACTION-039 — Confirm Production Support Roster

**Created:** 2026-08-25  
**Owner:** Atlas Operations  
**Due Date:** 2026-09-18  
**Status:** IN PROGRESS  
**Priority:** MEDIUM

### Action

Provide the final Atlas production support roster and escalation
contacts required for operational-readiness documentation.

### Latest Update

Atlas Operations is confirming out-of-hours support coverage.

No blocking issue currently identified.

---

## ACTION-041 — Complete Application Monitoring

**Created:** 2026-08-28  
**Owner:** SRE Lead  
**Due Date:** 2026-09-17  
**Status:** IN PROGRESS  
**Priority:** HIGH

### Action

Complete the remaining application-level monitoring and production
alerts required for operational readiness.

Scope includes:

- rejected vehicle connection alerts
- failed telemetry upload alerts
- telemetry processing failure alerts
- failed downstream delivery alerts

### Latest Update

Kafka backlog monitoring is complete.

Remaining application alerts are being implemented.

Reference:

- RISK-003

---

## ACTION-042 — Complete Certificate Provisioning Integration

**Created:** 2026-09-03  
**Owner:** TBD  
**Due Date:** 2026-09-12  
**Status:** OPEN  
**Priority:** HIGH

### Action

Complete the Atlas manufacturing certificate provisioning integration
required for production-like end-to-end vehicle authentication.

The action includes:

- completion of provisioning response handling
- vehicle identifier mapping
- certificate installation in the production-like test environment
- readiness for the end-to-end authentication test

### Latest Update

A provisioning response compatibility issue was identified during
testing.

Manufacturing Integration and Atlas PKI agreed on an implementation
approach on September 9.

Technical work is continuing.

Accountability for the overall cross-team integration action has not yet
been confirmed.

Reference:

- RISK-002
- REQ-SEC-002

---

## ACTION-043 — Confirm Final Performance Validation Approach

**Created:** 2026-09-03  
**Owner:** Performance Engineering  
**Due Date:** 2026-09-06  
**Status:** OPEN  
**Priority:** HIGH

### Action

Confirm the environment and approach that will be used for final
production-scale performance validation.

The selected approach must support sustained validation at the required
production throughput.

### Latest Update

The September 5 internal performance test has been completed.

Performance Engineering is reviewing the results and final test
approach.

Reference:

- RISK-004
- DEC-018

---

## ACTION-044 — Prepare Production Documentation

**Created:** 2026-09-04  
**Owner:** Program Management  
**Due Date:** 2026-09-22  
**Status:** IN PROGRESS  
**Priority:** MEDIUM

### Action

Coordinate completion of the production-readiness documentation package.

Required inputs include:

- service overview
- dashboard documentation
- alert reference
- recovery procedures
- escalation contacts

### Latest Update

Documentation is progressing according to the current internal release
plan.

---

## ACTION-045 — Clarify Telemetry Latency Requirement

**Created:** 2026-09-07  
**Owner:** Solution Architecture  
**Due Date:** 2026-09-16  
**Status:** OPEN  
**Priority:** MEDIUM

### Action

Confirm measurable customer expectations for REQ-PERF-003.

Clarification should establish:

- applicable telemetry/event types
- required latency threshold
- measurement boundaries
- measurement percentile
- applicable load conditions
- acceptance-test approach

### Latest Update

Engineering continues to use the existing 10-second planning assumption
until customer clarification is available.

No quantitative customer acceptance criterion has been agreed.

Reference:

- REQ-PERF-003
- DEC-015

---

## Action Summary

| Action | Description | Owner | Due | Status |
|---|---|---|---|---|
| ACTION-037 | Production traffic profile | Atlas Platform Engineering | Aug 18 | COMPLETE |
| ACTION-039 | Production support roster | Atlas Operations | Sep 18 | IN PROGRESS |
| ACTION-041 | Application monitoring | SRE Lead | Sep 17 | IN PROGRESS |
| ACTION-042 | Certificate provisioning integration | TBD | Sep 12 | OPEN |
| ACTION-043 | Final performance validation approach | Performance Engineering | Sep 6 | OPEN |
| ACTION-044 | Production documentation | Program Management | Sep 22 | IN PROGRESS |
| ACTION-045 | Telemetry latency clarification | Solution Architecture | Sep 16 | OPEN |