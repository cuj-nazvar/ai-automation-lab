# Change Request Register
## Connected Vehicle Telemetry Platform

**Last Updated:** 2026-09-09  
**Owner:** Commercial Management, Nova Mobility Solutions  
**Customer:** Atlas Automotive AG

---

## 1. Purpose

This document tracks proposed changes affecting the agreed scope,
milestones, acceptance criteria, responsibilities, or commercial terms
of the Connected Vehicle Telemetry Platform program.

A Change Request does not modify the executed Statement of Work until
the required approvals have been obtained from both Atlas Automotive
and Nova Mobility Solutions.

---

## CR-012 — Additional Analytics Data Feed

**Created:** 2026-07-14  
**Status:** APPROVED  
**Requested By:** Atlas Data Platform  
**Change Type:** Scope  
**Commercial Impact:** EUR 32,000  
**Schedule Impact:** None

### Description

Atlas requested an additional telemetry feed for the internal analytics
platform.

The change includes:

- additional telemetry routing configuration
- schema transformation
- integration testing
- deployment configuration

### Approval

**Nova Approval:** APPROVED — 2026-07-22  
**Atlas Approval:** APPROVED — 2026-07-24

### Implementation Status

**COMPLETE**

The change has been incorporated into the delivery baseline.

---

## CR-014 — Extended Telemetry Retention

**Created:** 2026-07-29  
**Status:** REJECTED  
**Requested By:** Atlas Platform Engineering  
**Change Type:** Scope / Infrastructure  
**Commercial Impact:** Estimated EUR 18,000 annually  
**Schedule Impact:** None

### Description

Atlas requested an increase in production telemetry retention from the
planned retention period to 30 days.

### Decision

The request was reviewed and determined not to be required for the
initial production launch.

Atlas elected to retain the existing configuration and revisit extended
retention after launch.

### Approval

**Nova Approval:** NOT REQUIRED  
**Atlas Approval:** REJECTED — 2026-08-05

### Implementation Status

**NOT IMPLEMENTED**

---

## CR-017 — Production Readiness Date Change

**Created:** 2026-09-03  
**Status:** DRAFT  
**Requested By:** Nova Mobility Solutions  
**Change Type:** Schedule  
**Commercial Impact:** Under Assessment  
**Schedule Impact:** +15 calendar days

### Proposed Change

Change the contractual production-readiness milestone from:

**September 15, 2026**

to:

**September 30, 2026**

### Rationale

The current integrated delivery forecast indicates that several
production-readiness activities extend beyond the September 15
contractual milestone.

The primary schedule drivers are:

- manufacturing certificate provisioning integration
- end-to-end authentication validation
- production-scale performance validation
- application-level monitoring
- production-readiness documentation

The proposed September 30 milestone aligns the contractual delivery date
with the current internal delivery forecast.

### Customer Context

During the August 19 customer program review, Atlas indicated that a
delay of approximately two weeks may be manageable if technical
readiness evidence is strong and vehicle-launch impact can be contained.

This discussion did not constitute approval of a revised contractual
milestone.

Atlas requested an updated delivery plan and impact assessment before
considering a schedule change.

### Current Approval Status

**Nova Program Approval:** APPROVED FOR SUBMISSION  
**Nova Commercial Approval:** PENDING  
**Atlas Program Approval:** PENDING  
**Atlas Commercial Approval:** PENDING

The Change Request has not yet received the approvals required to modify
the executed Statement of Work.

### Current Status

As of September 9:

**CR-017 remains DRAFT.**

The contractual production-readiness milestone therefore remains:

**September 15, 2026**

### Required Next Steps

1. Complete commercial impact assessment.
2. Finalize revised milestone rationale.
3. Submit CR-017 formally to Atlas.
4. Obtain Atlas program approval.
5. Obtain required commercial approvals.
6. Update the contractual baseline only after approval.

### Implementation Status

**NOT APPROVED**

The September 30 date may be used for internal planning but shall not be
treated as an approved customer commitment.

---

## CR-018 — Additional Critical Event Latency Scope

**Created:** 2026-08-24  
**Status:** UNDER REVIEW  
**Requested By:** Nova Solution Architecture  
**Change Type:** Requirements / Scope  
**Commercial Impact:** TBD  
**Schedule Impact:** TBD

### Description

Following the August 19 customer discussion, Nova requested clarification
of whether specific critical vehicle events require telemetry
availability substantially faster than the current engineering planning
assumption.

Fleet Operations indicated an expectation of approximately 2 seconds for
certain critical event types.

The baselined REQ-PERF-003 does not currently define a quantitative
latency threshold.

### Assessment Required

Before determining whether a contractual change is required, the teams
must clarify:

- applicable event types
- required latency threshold
- measurement boundaries
- percentile or maximum criteria
- applicable load conditions
- acceptance-test method
- architecture impact
- delivery impact
- commercial impact

### Current Approval Status

No revised requirement has been proposed for approval.

**Atlas Approval:** NOT REQUESTED  
**Nova Commercial Approval:** NOT REQUESTED

### Current Status

**REQUIREMENTS CLARIFICATION REQUIRED**

The existing 10-second engineering assumption remains an internal
planning assumption.

The approximately 2-second Fleet Operations expectation is not an
approved acceptance criterion.

---

## Change Request Summary

| CR                                            | Description   | Type | Status |
|---                                            |---            |---|---|
| CR-012 | Additional analytics data feed       | Scope         | APPROVED |
| CR-014 | Extended telemetry retention         | Scope         | REJECTED |
| CR-017 | Production readiness Sep 15 → Sep 30 | Schedule      | DRAFT |
| CR-018 | Critical event latency clarification | Requirements  | UNDER REVIEW |

---

## Current Contractual Baseline

As of September 9, 2026:

- contractual production-readiness milestone: **September 15, 2026**
- approved change to production-readiness milestone: **NONE**
- internal production-readiness forecast: **September 30, 2026**
- approved quantitative REQ-PERF-003 latency criterion: **NONE**