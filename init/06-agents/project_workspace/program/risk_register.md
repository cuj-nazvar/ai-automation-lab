# Risk Register
## Connected Vehicle Telemetry Platform

**Last Updated:** 2026-09-08  
**Owner:** Program Management, Nova Mobility Solutions  
**Review Cadence:** Weekly

---

## Risk Scoring

Probability and impact are rated as:

- LOW
- MEDIUM
- HIGH

Overall severity is determined by Program Management based on probability,
impact, schedule exposure, customer impact, and available mitigation.

---

## RISK-001 — Production Traffic Profile Availability

**Category:** Customer Dependency  
**Probability:** LOW  
**Impact:** MEDIUM  
**Severity:** LOW  
**Status:** CLOSED  
**Owner:** Atlas Platform Engineering

### Description

Performance validation depends on representative production traffic
characteristics being supplied by Atlas Automotive.

Late availability could prevent the performance team from creating a
representative production-scale test.

### Mitigation

Atlas supplied the production traffic profile on August 18.

Performance Engineering confirmed receipt.

### Current Assessment

Required information has been received.

**Closed:** 2026-08-19

---

## RISK-002 — Manufacturing Certificate Provisioning

**Category:** Integration / Customer Dependency  
**Probability:** MEDIUM  
**Impact:** HIGH  
**Severity:** MEDIUM  
**Status:** OPEN  
**Owner:** Manufacturing Integration

### Description

Integration with the Atlas manufacturing certificate provisioning
process is incomplete.

Without the provisioning integration, production-like vehicle
certificates cannot be generated and end-to-end mTLS authentication
cannot be validated.

### Schedule Exposure

Current integration completion forecast:

**September 12**

End-to-end authentication testing is planned immediately afterward.

### Mitigation

- Daily technical synchronization with Atlas PKI team
- Prioritize remaining provisioning API integration
- Prepare authentication test environment in parallel
- Escalate unresolved interface issues immediately

### Current Assessment

Integration work is progressing.

September 12 remains achievable but with limited schedule margin.

---

## RISK-003 — Production Monitoring Readiness

**Category:** Operational Readiness  
**Probability:** MEDIUM  
**Impact:** MEDIUM  
**Severity:** MEDIUM  
**Status:** MITIGATING  
**Owner:** SRE Lead

### Description

Application-level production monitoring and alerting are not yet
complete.

Infrastructure and Kafka monitoring are available, but several
application-level failure conditions still require production alerts.

### Schedule Exposure

Monitoring must be complete before the production-readiness review.

Current completion forecast:

**September 21**

### Mitigation

- Application Engineering completing missing metrics
- SRE configuring alerts in parallel
- Atlas Operations walkthrough planned after alert validation

### Current Assessment

Work is progressing according to the revised internal release plan.

No additional management action currently requested.

---

## RISK-004 — Production-Scale Load Test Capability

**Category:** Performance / Infrastructure  
**Probability:** HIGH  
**Impact:** HIGH  
**Severity:** HIGH  
**Status:** OPEN  
**Owner:** Performance Engineering

### Description

The current internal load-test environment cannot reliably generate
the full production target of 50,000 messages per second under
representative traffic conditions.

This may prevent completion of the required production-scale
performance validation.

### Schedule Exposure

Final performance validation is currently planned for September 16.

Failure to establish sufficient load-generation capability before that
date will delay performance acceptance.

Estimated schedule impact if unresolved:

**10–12 days**

### Mitigation

Two options are under evaluation:

1. Expand the internal load-generation environment.
2. Use an external cloud-based load-testing provider.

A recommendation is expected from Performance Engineering.

### Current Assessment

No final test approach has been confirmed.

Management attention may be required if the test approach is not
resolved immediately.

---

## RISK-005 — Downstream Analytics Interface Stability

**Category:** Customer Dependency  
**Probability:** MEDIUM  
**Impact:** LOW  
**Severity:** LOW  
**Status:** OPEN  
**Owner:** Atlas Data Platform

### Description

Atlas is making minor schema changes to one downstream analytics
interface.

Additional changes could require updates to telemetry transformation
configuration.

### Mitigation

- Interface changes reviewed twice weekly
- Schema validation automated
- Transformation configuration isolated from core ingestion services

### Current Assessment

Latest schema changes have been incorporated.

No current impact to production-readiness activities is expected.

---

## RISK-006 — Production Support Staffing

**Category:** Operations  
**Probability:** LOW  
**Impact:** MEDIUM  
**Severity:** LOW  
**Status:** OPEN  
**Owner:** Atlas Operations

### Description

Final confirmation of Atlas production support contacts and escalation
coverage has not yet been completed.

Operational escalation contacts are required for the production-readiness
documentation.

### Mitigation

Atlas Operations is expected to provide the final support roster before
the operations walkthrough.

### Current Assessment

Expected to close before September 21.

No schedule impact currently forecast.

---

## Summary

| Risk      | Description                   | Severity | Status     |
|---        |---                            |---       |---         |
| RISK-001  | Production traffic profile    | LOW      | CLOSED     |
| RISK-002  | Certificate provisioning      | MEDIUM   | OPEN       |
| RISK-003  | Monitoring readiness          | MEDIUM   | MITIGATING |
| RISK-004  | Load-test capability          | HIGH     | OPEN       |
| RISK-005  | Analytics interface stability | LOW      | OPEN       |
| RISK-006  | Production support staffing   | LOW      | OPEN       |

### Current Program Risk Assessment

The primary open delivery risk is **RISK-004 — Production-Scale Load
Test Capability**.

RISK-002 and RISK-003 remain actively managed within their respective
workstreams.

No additional program-level risks currently require escalation.